#!/usr/bin/env python3
"""작성log.xlsx와 판 머리 칸(frontmatter)을 실제 토큰 기록에서 세어 채운다(Ji 2026-12-26, quality-cost-tracking 스킬)."""
import argparse, ctypes, hashlib, importlib.util, io, json, os, re, shutil, subprocess, sys, tempfile, traceback, zipfile
from collections import Counter
from contextlib import contextmanager
from copy import copy
from dataclasses import dataclass
from datetime import datetime, time, timedelta, timezone
from functools import lru_cache
from pathlib import Path
from time import sleep
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[2]
SAMPLES = ROOT / ".claude/skills/quality-cost-tracking/시험자료.json"
SHEET = REAL_SHEET = ROOT / "02_product/02_course_creation/작성log.xlsx"
STATE = Path(tempfile.gettempdir()) / "koreanwithji-cost" / hashlib.sha256(str(ROOT).encode("utf-8")).hexdigest()[:16]
KST = timezone(timedelta(hours=9))

def load(name):
    """같은 폴더의 script를 불러 쓴다(-I로 돌면 폴더가 import 길에 없다)."""
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module); return module

lc = load("link_check")

# ---- 공식 단가: 작성log.xlsx의 token단가 시트 한 곳에만 있다(Ji 2026-12-26) ----
PRICE_SHEET = "token단가"
PRICE_COLS = ("모델", "API 이름", "적용 시작", "입력 토큰 상한", "입력", "캐시 읽기", "캐시 쓰기(짧게)", "캐시 쓰기(길게)", "출력")     # 짧게/길게 = Claude 5분/1시간, OpenAI 30분/12시간

class Halt(Exception): """적지 않고 멈춘 까닭. 글 그대로 보여 준다."""

def price_rows(rows):
    """{API 이름: (모델 이름, [(적용 시작 날, 한 요청의 입력 토큰 상한, 1M 토큰에 달러 다섯), ...])}. 칸은 첫 줄 이름으로 찾고, 숫자가 아닌 칸은 단가 없음이다."""
    head = [str(c or "").strip() for c in rows[0]] if rows else []
    if lost := [k for k in PRICE_COLS if k not in head]: raise Halt(f"작성log.xlsx의 {PRICE_SHEET} 시트 첫 줄에서 못 찾은 칸 이름: {', '.join(lost)}")
    out, num = {}, lambda v: v if isinstance(v, (int, float)) and not isinstance(v, bool) else None
    for r in rows[1:]:
        name, api, since, limit, *five = (r[head.index(k)] for k in PRICE_COLS)
        if not api: continue
        try: since = str(datetime.fromisoformat(str(since)).date()) if since else ""
        except ValueError: raise Halt(f"{PRICE_SHEET} 시트의 적용 시작 날을 못 읽었다: {since}")
        out.setdefault(str(api).strip(), (str(name or api).strip(), []))[1].append((since, num(limit) or float("inf"), tuple(map(num, five))))
    return out

@lru_cache(4)
def read_prices(path, stamp):
    import openpyxl
    wb = openpyxl.load_workbook(io.BytesIO(path.read_bytes()), data_only=True)
    if PRICE_SHEET not in wb.sheetnames: raise Halt(f"작성log.xlsx에 {PRICE_SHEET} 시트가 없어 금액을 셀 수 없다")
    return price_rows(list(wb[PRICE_SHEET].iter_rows(values_only=True)))

def prices(): return read_prices(SHEET, SHEET.stat().st_mtime_ns)

def bare(model): return re.sub(r"-\d{8}$|\[1m\]$", "", (model or "").rsplit("/", 1)[-1])       # omni 이름은 앞에 회사가 붙는다(moonshotai/kimi-k3.1-pro)

def usd(model, *tokens, at=None):
    """tokens = (새로 읽음, 다시 읽음, 캐시 쓰기 짧게, 길게, 씀). at = 요청한 때: 그날 쓰던 단가로 센다. 공식 단가가 없는 모델이면 None."""
    day = str((at or datetime.now(KST)).date())
    rows = [r for r in prices().get(bare(model), ("", []))[1] if r[0] <= day]
    fit = [r for r in rows if r[0] == max(x[0] for x in rows) and sum(tokens[:4]) <= r[1]]
    if not fit: return None
    row = min(fit, key=lambda r: r[1])[2]
    return None if any(n and p is None for n, p in zip(tokens, row)) else sum(n * (p or 0) for n, p in zip(tokens, row)) / 1e6

def shown(model):
    """시트에 적는 모델 이름: 단가 시트의 모델 칸 글자 그대로(Ji 2026-12-26). 단가 시트에 없는 모델은 API 이름."""
    m = bare(model); return prices()[m][0] if m in prices() else m


# ---- 기록 읽기: Claude Code와 Codex의 서로 다른 줄을 같은 사건으로 바꾼다 ----
@dataclass
class Ev:
    t: datetime
    kind: str               # ask 새 지시, wake 그 밖의 시작 줄, use 요청 한 번, work 도구 결과, stop 답이 끊김, compact 요약, limit 한도 %
    parts: tuple = ()       # use: ((모델, 토큰, 달러 또는 None, advisor인가), ...)
    effort: str = ""
    omni: bool = False
    ends: bool = False      # 이 사건으로 답이 끝났다
    wait: int = 0           # work: 질문 창에서 Ji 답을 기다린 초
    limit: tuple = ()       # (5시간 %, 주간 %, 5시간 창이 새로 차는 때)

QUESTIONS = ("AskUserQuestion", "ExitPlanMode", "request_user_input")

def when(s): return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(KST)
def secs(a, b): return int(b.timestamp()) - int(a.timestamp())

def read_records(path):
    if str(path).endswith(".zst"):      # .venv(3.12)에는 zstd가 없어 3.14를 빌린다
        code = "import sys,shutil;from compression import zstd;shutil.copyfileobj(zstd.open(sys.argv[1]),sys.stdout.buffer)"
        lines = subprocess.run(["py", "-3", "-c", code, str(path)], capture_output=True, check=True).stdout.decode("utf-8").split("\n")
    else: lines = open(path, encoding="utf-8", errors="replace")
    for line in lines:
        try: o = json.loads(line)
        except ValueError: continue     # 지금 쓰이고 있는 마지막 줄
        if isinstance(o, dict): yield o

def claude_events(path, sub=False, omni=False):
    evs, uses, asked, asks = [], {}, {}, 0
    for o in read_records(path):
        kind = o.get("type")
        if kind == "api-request-route": omni = o.get("provider") == "customEndpoint"
        if kind not in ("user", "assistant", "system") or "timestamp" not in o: continue
        t, m = when(o["timestamp"]), o.get("message") or {}
        body = m.get("content") or ""
        blocks = [b for b in body if isinstance(b, dict)] if isinstance(body, list) else []
        if kind == "system":
            if o.get("subtype") == "compact_boundary": evs.append(Ev(t, "compact"))
        elif kind == "assistant":
            asked.update({b["id"]: t for b in blocks if b.get("name") in QUESTIONS})
            ends = m.get("stop_reason") not in (None, "tool_use")
            if m.get("model") == "<synthetic>": evs.append(Ev(t, "stop", ends=True)); continue
            # 요청 하나가 여러 줄로 적히고 줄마다 같은 합계를 단다: 마지막 줄만 센다
            uses[o.get("requestId") or m.get("id")] = Ev(t, "use", claude_parts(m, t), o.get("effort") or "", omni, ends)
        elif done := [b.get("tool_use_id") for b in blocks if b.get("type") == "tool_result"]:
            evs.append(Ev(t, "work", wait=sum(secs(asked.pop(i), t) for i in done if i in asked)))
        elif "[Request interrupted" in (body if isinstance(body, str) else json.dumps(blocks)):
            evs.append(Ev(t, "stop", ends=True))
        else:
            who = (o.get("origin") or {}).get("kind")
            new = who in ("human", "coordinator") or sub and not asks      # subagent의 첫 줄은 세션이 준 지시다
            asks += new; evs.append(Ev(t, "ask" if new else "wake"))
    return sorted(evs + list(uses.values()), key=lambda e: e.t)

def claude_parts(m, at):
    u, out = m.get("usage") or {}, []
    for r in u.get("iterations") or [u]:    # advisor 몫은 위쪽 합계에 없고 iterations에만 있다
        n = lambda k: r.get(k) or 0
        model, made = r.get("model") or m.get("model"), n("cache_creation_input_tokens")
        hour = (r.get("cache_creation") or {}).get("ephemeral_1h_input_tokens") or 0
        tokens = (n("input_tokens"), n("cache_read_input_tokens"), made - hour, hour, n("output_tokens"))
        cost = usd(model, *tokens, at=at)
        if cost and u.get("speed") == "fast": cost *= 2     # fast mode는 모든 칸이 두 배다
        out.append((model, sum(tokens), cost, r.get("type") == "advisor_message"))
    return tuple(out)

def codex_events(path, sub=False, omni=False):
    evs, model, effort, asked = [], {}, {}, {}
    for o in read_records(path):
        kind, p = o.get("type"), o.get("payload") or {}
        if "timestamp" not in o: continue
        t, turn, what = when(o["timestamp"]), p.get("turn_id"), p.get("type")
        if kind == "session_meta": omni = omni or (p.get("model_provider") or "openai") != "openai"
        elif kind == "turn_context": model[turn], effort[turn] = p.get("model"), p.get("effort") or ""
        elif kind == "token_usage_record" and p.get("usage"):       # 자동 요약에 쓴 토큰도 여기에는 있다
            n = lambda k: p["usage"].get(k) or 0
            name, read, made = p.get("model") or model.get(turn), n("cached_input_tokens"), n("cache_write_input_tokens")
            tokens = (n("input_tokens") - read - made, read, made, 0, n("output_tokens"))
            evs.append(Ev(t, "use", ((name, sum(tokens), usd(name, *tokens, at=t), False),), effort.get(turn, ""), omni))
        elif what == "task_started":        # subagent 기록에는 부모의 지시도 복사돼 있다: 뿌리가 자기인 줄은 자기 지시가 아니다
            evs.append(Ev(t, "ask" if (p.get("root_turn_id") in (None, turn)) != sub else "wake"))
        elif what in ("task_complete", "turn_aborted"): evs.append(Ev(t, "stop", ends=True))
        elif what in ("function_call", "custom_tool_call"):
            if p.get("name") in QUESTIONS: asked[p.get("call_id")] = t
        elif what in ("function_call_output", "custom_tool_call_output"):
            evs.append(Ev(t, "work", wait=secs(asked.pop(p.get("call_id")), t) if p.get("call_id") in asked else 0))
        elif what == "token_count" and (r := p.get("rate_limits")):
            five, week = r.get("primary") or {}, r.get("secondary") or {}
            evs.append(Ev(t, "limit", limit=(five.get("used_percent"), week.get("used_percent"), five.get("resets_at"))))
    return sorted(evs, key=lambda e: e.t)

SEEN = {}

def events(path, client, sub=False, omni=False):
    key = str(path), os.path.getsize(path), sub, omni, str(prices())       # 기록은 뒤에 붙기만 해서 크기가 같으면 같은 기록이다
    if key not in SEEN: SEEN[key] = (codex_events if client == "codex" else claude_events)(path, sub, omni)
    return SEEN[key]


# ---- 세기 ----
def spans(evs, marks, cuts=()):
    """이 판의 몫인 (시작, 끝) 구간들. marks = 이 판을 적은 때들의 (때, 앞 지시부터 셀 때 그 시각), cuts = 다른 판을 적은 때들."""
    asks = [e.t for e in evs if e.kind == "ask"] or [evs[0].t]
    last = datetime.max.replace(tzinfo=KST)
    began = lambda t: max((a for a in asks if a <= t), default=asks[0])
    after = lambda t: min((a for a in asks if a > t), default=last)
    out = []
    for at, since in sorted(marks, key=lambda m: m[0]):
        lo, hi = began(since or at), after(at)
        if before := [c for c in cuts if lo <= c < at]:     # 다른 판을 적은 뒤부터가 이 판의 몫이다
            lo = after(max(before)) if after(max(before)) <= at else max(before)
        if any(at < c < hi for c in cuts): hi = at
        if out and lo <= out[-1][1]: out[-1] = (out[-1][0], max(hi, out[-1][1]))
        else: out.append((lo, hi))
    return out

def worked(evs, lo, hi):
    """lo부터 hi까지 실제로 일한 초. 답이 끝나고 다시 시작할 때까지와 질문 창에서 기다린 시간은 뺀다."""
    total, begin, last, idle, again = 0, lo, lo, False, None
    for e in evs:
        if not lo < e.t <= hi: continue
        if e.kind in ("ask", "wake"): again = e.t
        elif e.kind in ("use", "work"):
            if idle: total += secs(begin, last); begin, idle = again or e.t, False
            last = e.t; total -= e.wait
        if e.ends: idle, again = True, None
    return total + secs(begin, last)

def work(path, client, marks, cuts=(), sub=False, omni=False, helpers=()):
    """한 판에 든 것: 시작, 완료, 초, 토큰, 금액, 모델, effort, 환경, 요약(기록에 없는 자동 요약 수), 한도. 센 요청이 없으면 None."""
    evs = events(path, client, sub, omni)
    if not evs: return None
    parts = spans(evs, marks, cuts)
    inside = lambda e: any(lo < e.t <= hi for lo, hi in parts)
    own = [e for e in evs if e.kind == "use" and inside(e)]
    if not own: return None
    every = [p for e in own + [e for h in helpers for e in h if e.kind == "use" and inside(e)] for p in e.parts]
    names = Counter((shown(m), adv) for m, _, _, adv in every)      # 쓴 모델 먼저, 도중에 물어본 모델(advisor) 다음
    prices, end = [c for _, _, c, _ in every], own[-1].t
    foreign = any(e.omni for e in own)
    return {
        "시작": parts[0][0], "완료": end, "초": sum(worked(evs, lo, min(hi, end)) for lo, hi in parts),
        "토큰": sum(n for _, n, _, _ in every), "금액": None if None in prices else round(sum(prices), 4),
        "모델": list(dict.fromkeys(n for (n, adv), _ in sorted(names.items(), key=lambda x: (x[0][1], -x[1])))),
        "effort": [EFFORT.get(k, k) for k, _ in Counter(e.effort for e in own if e.effort).most_common()],
        "환경": "" if foreign else client, "요약": sum(e.kind == "compact" and any(lo <= e.t <= hi for lo, hi in parts) for e in evs),
        "한도": limits_used([e for e in evs if e.kind == "limit"], parts[0][0], end),
        "단가 없음": sorted({shown(m) for m, _, c, _ in every if c is None}),
    }

def limits_used(seen, start, end):
    """(시작 직전 한도, 끝난 때 한도). 시작 직전 것이 없거나 5시간 창이 그 사이 새로 찼으면 시작 뒤 첫 값을 쓴다."""
    before, during = [e.limit for e in seen if e.t <= start], [e.limit for e in seen if start < e.t <= end]
    if not during: return None
    return (before[-1] if before and before[-1][2] == during[0][2] else during[0]), during[-1]

EFFORT = {"xhigh": "extra high"}

def span(n): return (f"{n // 3600}h " if n >= 3600 else "") + f"{n % 3600 // 60}m {n % 60}s"


# ---- 판 머리 칸(frontmatter). 칸의 정본은 production_guide_v3 §5 ----
HEAD = ("날짜", "작성담당", "환경", "effort", "모델", "시작시간", "완료시간", "토큰소모량", "토큰소모금액", "입력", "메모")
COUNTED = HEAD[2:9]         # 세어서 채우는 칸. Ji가 혼자 쓴 판에는 없다
NOTE = re.compile(r" ?\[자동 요약 \d+번의 토큰은 빠짐\]")

def head_split(path):
    """(BOM, 줄바꿈, [[키, 줄들], ...], 본문). 본문은 어떤 때도 그대로 되돌려 쓴다."""
    text = path.read_bytes().decode("utf-8")
    bom, text = ("\ufeff", text[1:]) if text.startswith("\ufeff") else ("", text)
    m = re.match(r"---(\r?\n)((?:.*?\r?\n)??)---(?:\r?\n|\Z)", text, re.S)
    if not m: return bom, "\r\n" if "\r\n" in text else "\n", [], text
    blocks = []
    for line in m[2].splitlines():
        key = re.match(r"([^\s:#-][^:]*?)\s*:", line)
        if key: blocks.append([key[1], [line]])
        elif blocks: blocks[-1][1].append(line)
        else: blocks.append(["", [line]])
    return bom, m[1], blocks, text[m.end():]

def scalar(block): return lc.yaml_scalar(block[1][0].split(":", 1)[1]) if ":" in block[1][0] else ""

def head_read(path): return {b[0]: scalar(b) for b in head_split(path)[2]}

def same(key, old, new):
    if key != "토큰소모금액": return old == new
    try: return abs(float(old) - float(new)) < 0.00005
    except ValueError: return old == new

def head_write(path, values, missing=None):
    """머리 칸만 고친다. None은 그 줄을 지우고, 빈 글자는 있던 값을 두고 자리만 만든다. 바뀐 것이 있으면 True."""
    bom, nl, blocks, body = head_split(path)
    before = [list(b[1]) for b in blocks]
    def put(key, new):
        at = next((i for i, b in enumerate(blocks) if b[0] == key), None)
        if new is None:
            if at is not None: del blocks[at]
            return
        if at is not None:
            if new != "" and not same(key, scalar(blocks[at]), new): blocks[at][1] = [f"{key}: {new}"]
            return
        ahead = [i for i, b in enumerate(blocks) if b[0] in HEAD[:HEAD.index(key)]]
        blocks.insert(max(ahead, default=-1) + 1, [key, [f"{key}: {new}".rstrip()]])
    for key, new in values.items(): put(key, new)
    if missing is not None:
        memo = next((scalar(b) for b in blocks if b[0] == "메모"), "")
        clean = NOTE.sub("", memo)
        want = (clean + f" [자동 요약 {missing}번의 토큰은 빠짐]").strip() if missing else clean
        if want != memo: put("메모", json.dumps(want, ensure_ascii=False) if want else None)
    if [b[1] for b in blocks] == before: return False
    lines = ["---"] + [line for b in blocks for line in b[1]] + ["---"]
    save(path, (bom + nl.join(lines) + nl + body).encode("utf-8"))
    return True

def save(path, data):
    """쓰다 만 파일이 남지 않게 옆에 다 쓴 뒤 바꿔치기한다."""
    side = path.with_name(path.name + ".tmp")
    side.write_bytes(data)
    try: os.replace(side, path)
    except PermissionError:
        try: path.write_bytes(data)
        finally: side.unlink()


# ---- 작성log.xlsx: 이름으로 행을 찾아 agent 칸만 채운다. Ji 칸(점수, 소모율, omni일 때 환경)은 건드리지 않는다 ----
AGENT = ("날짜", "파일", "작성담당", "담당파트", "버전", "환경", "effort", "모델", "시작시간", "완료시간", "소요시간", "토큰소모량", "토큰소모금액")

def sheet_put(rows):
    """행이 있으면 agent 칸만, 없으면 맨 아래에 붙인다. 썼으면 None, 못 썼으면 까닭."""
    import openpyxl
    for _ in range(3):
        try: open(SHEET, "r+b").close()
        except PermissionError: return "작성log.xlsx가 Excel에서 열려 있다"
        old = SHEET.read_bytes()
        wb = openpyxl.load_workbook(io.BytesIO(old)); touched = sheet_fill(wb.worksheets[0], rows)
        if not touched: return None
        # 자동 높이였던 행은 높이를 비운다: openpyxl은 읽은 높이를 고정 높이로 적는다. shortcut: 첫 시트가 sheet1.xml일 때만, 시트 순서를 바꾸면 다시 볼 것
        for n, attrs in re.findall(r'<row r="(\d+)"([^>]*)>', zipfile.ZipFile(io.BytesIO(old)).read("xl/worksheets/sheet1.xml").decode("utf-8")):
            if 'customHeight="1"' not in attrs: wb.worksheets[0].row_dimensions[int(n)].height = None
        wb.calculation.fullCalcOnLoad = False       # 켜 두면 Excel이 닫을 때마다 저장할지 묻는다
        new = io.BytesIO(); wb.save(new)
        sheet_same(old, new.getvalue(), touched)
        if SHEET.read_bytes() != old: continue      # 그 사이 Ji가 저장했다: 다시 읽고 한다
        keep = STATE / "backup"; keep.mkdir(parents=True, exist_ok=True)
        (keep / f"작성log_{datetime.now(KST):%y%m%d_%H%M%S_%f}.xlsx").write_bytes(old)
        for f in sorted(keep.glob("*.xlsx"))[:-30]: f.unlink()
        try: save(SHEET, new.getvalue()); return None
        except PermissionError: return "작성log.xlsx가 Excel에서 열려 있다"
    return "작성log.xlsx가 쓰는 동안 계속 바뀐다"

def sheet_fill(ws, rows):
    """고친 칸의 자리들."""
    col = {str(c.value).strip(): c.column for c in ws[1] if c.value}
    if lost := [k for k in AGENT if k not in col]: raise ValueError(f"작성log 첫 줄에서 못 찾은 칸 이름: {', '.join(lost)}")
    at = lambda r, key: ws.cell(r, col[key])
    used = [r for r in range(2, ws.max_row + 1) if any(ws.cell(r, c).value is not None for c in col.values())]
    model = max((r for r in used if at(r, "파일").hyperlink and at(r, "토큰소모량").value), default=None)       # 모양을 본뜰 행
    touched = set()
    for row in rows:
        r = next((r for r in used if str(at(r, "파일").value or "").strip().removesuffix(".md") == row["파일"]), None)
        if r is None:
            r = max(used, default=1) + 1; used.append(r)
            for c in col.values() if model else (): ws.cell(r, c)._style = copy(ws.cell(model, c)._style)
        for key, new in row.items():
            cell = at(r, "파일" if key == "링크" else key)
            if new in (None, "") or new == (cell.hyperlink and cell.hyperlink.target if key == "링크" else cell.value): continue
            if key == "링크": cell.hyperlink = new
            else: cell.value = new
            touched.add((ws.title, cell.coordinate))
    return touched

def sheet_look(data):
    """시트의 모든 칸의 (값, 모양, 링크, 메모)."""
    import openpyxl
    out = {}
    for ws in openpyxl.load_workbook(io.BytesIO(data)):
        out[ws.title, "시트"] = (ws.freeze_panes, {k: v.width for k, v in ws.column_dimensions.items()}, str(ws.merged_cells.ranges), ws.sheet_state)
        for c in (c for row in ws.iter_rows() for c in row):
            look = (c.number_format, c.font.name, c.font.sz, c.font.b, c.font.u, c.fill.fgColor.rgb, c.alignment.wrap_text, c.alignment.horizontal, c.border.bottom.style)
            out[ws.title, c.coordinate] = (c.value, look, c.hyperlink and c.hyperlink.target, c.comment and c.comment.text)
    return out

def sheet_same(old, new, touched):
    a, b = sheet_look(old), sheet_look(new)
    odd = [k for k, v in b.items() if k not in touched and v != a.get(k, (None, v[1], None, None))] + [k for k in a if k not in b]
    if odd: raise RuntimeError(f"작성log의 다른 칸이 달라져서 쓰지 않았다: {sorted(odd)[:5]}")


# ---- 판과 그 판을 쓴 기록 찾기 ----
PROD = lc.PROD
NAME = re.compile(r"(?P<lesson>.+)_(?:draft|conti)_(?:v(?P<v>\d+)_(?P<tag>[a-z_]+)_\d{2}|FINAL)")      # production_guide_v3 §5
ROLES = ("dwight", "brian")     # 자기 행이 따로 있는 agent라 세션 판에 더하지 않는다

def now(): return datetime.now(KST)

def drafts(): return [f for sub in ("draft", "conti") for f in sorted((ROOT / PROD).glob(f"*/*/{sub}/*.md")) if NAME.fullmatch(f.stem)]

def find_draft(target):
    stem = Path(target).name.removesuffix(".md")
    hits = [f for f in drafts() if f.stem == stem]
    if len(hits) != 1: raise Halt(f"{stem}: 레슨 폴더의 draft/나 conti/에서 {'둘 이상 나왔다' if hits else '못 찾았다'}. 이름은 production_guide_v3 §5를 따른다.")
    return hits[0]

def ji_alone(stem, head): return NAME.fullmatch(stem)["tag"] == "ji" or head.get("작성담당") == "Ji"

def home(client):
    return Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") if client == "codex" else Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")

def find_record(client, sid):
    hits = list(home("codex").glob(f"sessions/*/*/*/rollout-*-{sid}.jsonl*") if client == "codex" else home("claude").glob(f"projects/*/{sid}.jsonl"))
    if not hits: raise Halt(f"세션 {sid}의 토큰 기록 파일을 못 찾았다.")
    return max(hits, key=lambda f: f.stat().st_mtime)

def session_record():
    """이 명령을 부른 세션의 (client, 세션 번호, 기록 파일)."""
    client = "codex" if os.environ.get("CODEX_THREAD_ID") else "claude"
    sid = os.environ.get("CODEX_THREAD_ID") or os.environ.get("CLAUDE_CODE_SESSION_ID")
    if not sid: raise Halt("지금 세션의 번호를 못 찾았다. Claude Code나 Codex 세션 안에서 돌린다.")
    return client, sid, find_record(client, sid)

@lru_cache(None)
def first_line(path): return next(read_records(path), {})       # 첫 줄은 적힌 뒤 안 바뀐다. 압축본은 여는 데 0.1초쯤 걸려 한 번만 연다

def agents(rec, client):
    """그 세션이 부른 subagent들: {names, kind, file}."""
    out, rec = [], Path(rec)
    if client == "claude":
        for f in (rec.with_suffix("") / "subagents").glob("agent-*.jsonl"):
            try: kind = json.loads(f.with_name(f.stem + ".meta.json").read_text(encoding="utf-8")).get("agentType")
            except (OSError, ValueError): kind = None
            out.append({"names": {f.stem.removeprefix("agent-"), kind}, "kind": kind, "file": f})
        return out
    parent = re.fullmatch(r"rollout-[\dT-]{19}-(.+?)\.jsonl(?:\.zst)?", rec.name)
    for f in home("codex").glob("sessions/*/*/*/rollout-*.jsonl*") if parent else ():
        if f.name <= rec.name: continue         # 부모보다 먼저 생긴 기록
        meta = first_line(f).get("payload") or {}
        source = meta.get("source") if isinstance(meta.get("source"), dict) else {}
        spawn = (source.get("subagent") if isinstance(source.get("subagent"), dict) else {}).get("thread_spawn") or {}
        if spawn.get("parent_thread_id") != parent[1]: continue
        last = (spawn.get("agent_path") or "").rsplit("/", 1)[-1]
        out.append({"names": {meta.get("id"), spawn.get("agent_role"), spawn.get("agent_nickname"), spawn.get("agent_path"), last}, "kind": spawn.get("agent_role") or last, "file": f})
    return out

def pick_agent(name, rec, client, stem):
    name, known = name.removeprefix("agent-"), agents(rec, client)
    hits = [a for a in known if name in a["names"]]
    if not hits and client == "claude": hits = [{"file": f} for f in home("claude").glob(f"projects/*/*/subagents/agent-{name}.jsonl")]
    if not hits: raise Halt(f"이 세션이 부른 subagent 가운데 {name}이 없다. 있는 것: {', '.join(sorted(str(a['kind']) + ' ' + a['file'].stem for a in known)) or '없음'}")
    return max(hits, key=lambda a: (stem in a["file"].read_text(encoding="utf-8", errors="replace"), a["file"].stat().st_mtime))["file"]

def through_omni(rec):
    """subagent 기록에는 길 표시가 없어 부모 기록의 마지막 표시를 본다."""
    last = [line for line in open(rec, encoding="utf-8", errors="replace") if '"api-request-route"' in line][-1:]
    return bool(last) and "customEndpoint" in last[0]

def wrote(file, stem, sure=False, after=None):
    """이 기록에 그 판 이름을 넣어 부른 쓰기 도구가 있는가. sure면 그 파일을 바로 쓴 것만, after면 그 뒤의 것만."""
    tools = ("Write", "Edit", "MultiEdit") if sure else ("Write", "Edit", "MultiEdit", "Bash", "PowerShell", "Agent", "Task", "SendMessage")
    for line in open(file, encoding="utf-8", errors="replace"):
        if stem not in line: continue
        try: o = json.loads(line)
        except ValueError: continue
        if after and ("timestamp" not in o or when(o["timestamp"]) <= after): continue
        body, p = (o.get("message") or {}).get("content"), o.get("payload") or {}
        for b in body if isinstance(body, list) else ():
            if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") in tools:
                use = b.get("input") or {}
                if stem in json.dumps(use.get("file_path", use) if sure else use, ensure_ascii=False): return True
        if p.get("type") in ("function_call", "custom_tool_call"):
            text = str(p.get("arguments") or p.get("input") or "")
            if re.search(r"\*\*\* (?:Add|Update) File: [^\n]*?" + re.escape(stem), text) if sure else stem in text: return True
    return False


# ---- 조각: 어느 판을 언제 적었는지만 남긴다. 값은 늘 기록에서 다시 센다 ----
def state_read(stem):
    try: return json.loads((STATE / "판" / f"{stem}.json").read_text(encoding="utf-8"))
    except (OSError, ValueError): return {}

def state_write(stem, state):
    (STATE / "판").mkdir(parents=True, exist_ok=True)
    save(STATE / "판" / f"{stem}.json", json.dumps(state, ensure_ascii=False, indent=1).encode("utf-8"))

def states(): return [(f.stem, state_read(f.stem)) for f in sorted((STATE / "판").glob("*.json"))]

def total(stem, state):
    """이 판의 조각을 모두 기록에서 다시 세어 합친다. closed = 더 늘어날 일이 없다."""
    others, got, closed = [m for n, s in states() if n != stem for m in s.get("marks", [])], [], True
    for rec in dict.fromkeys(m["record"] for m in state["marks"]):
        own = [m for m in state["marks"] if m["record"] == rec]; client, sub, omni = own[0]["client"], own[0]["sub"], own[0]["omni"]
        help_ = [] if sub else [events(a["file"], client, True, omni) for a in agents(rec, client) if a["kind"] not in ROLES]
        one = work(rec, client, [(when(m["at"]), m["since"] and when(m["since"])) for m in own], [when(m["at"]) for m in others if m["record"] == rec], sub, omni, help_)
        if one: got.append(one)
        evs = events(rec, client, sub, omni)
        closed = closed and bool(evs) and (sub and evs[-1].ends or any(e.kind == "ask" and e.t > when(own[-1]["at"]) for e in evs))
    if not got: raise Halt(f"{stem}: 그 지시의 기록에 센 토큰이 없다. 지금 지시가 아니라 앞 지시에서 썼으면 --from HH:MM을 붙인다.")
    join = lambda key: list(dict.fromkeys(x for g in got for x in g[key]))
    return {"시작": min(g["시작"] for g in got), "완료": max(g["완료"] for g in got), "초": sum(g["초"] for g in got), "토큰": sum(g["토큰"] for g in got),
            "금액": None if any(g["금액"] is None for g in got) else round(sum(g["금액"] for g in got), 4), "모델": join("모델"), "effort": join("effort"),
            "환경": "" if any(not g["환경"] for g in got) else ", ".join(dict.fromkeys(g["환경"] for g in got)), "요약": sum(g["요약"] for g in got),
            "한도": got[-1]["한도"], "단가 없음": join("단가 없음")}, closed

def money(n): return "" if n is None else f"{n:.4f}".rstrip("0").rstrip(".")

def fill(path, state, who, got):
    """머리 칸을 채우고 (한 줄 보고, 바뀌었나)를 준다. 적은 뒤에 누가 판을 또 저장했으면 옛 저장 시각을 그대로 둔다(unrecorded가 알아본다)."""
    kept = state.get("mtime") if state.get("mtime") not in (None, path.stat().st_mtime_ns) else None
    changed = head_write(path, {
        "날짜": f"{got['시작']:%Y-%m-%d}", "작성담당": who, "환경": got["환경"], "effort": ", ".join(got["effort"]), "모델": ", ".join(got["모델"]),
        "시작시간": f"{got['시작']:%H:%M:%S}", "완료시간": f"{got['완료']:%H:%M:%S}", "토큰소모량": str(got["토큰"]), "토큰소모금액": money(got["금액"])}, got["요약"])
    changed = changed or state.get("seconds") != got["초"]
    state |= {"who": who, "seconds": got["초"], "mtime": kept or path.stat().st_mtime_ns, "wait": state.get("wait") or changed}
    text = f"{path.stem}, {span(got['초'])}, {got['토큰']:,}토큰, " + (f"${got['금액']:.2f}" if got["금액"] is not None else "금액 비움")
    if got["한도"]:
        a, b = got["한도"]
        if None not in a[:2] + b[:2]: text += f" (5시간 {b[0] - a[0] if a[2] == b[2] else b[0]:.0f}%, 주간 {max(b[1] - a[1], 0):.0f}% 씀)"
    if who != "api" and not got["환경"]: text += " [omni로 보여 환경 칸을 비웠다. Ji가 적는다]"
    if got["단가 없음"]: text += f" [공식 단가가 표에 없음: {', '.join(got['단가 없음'])}]"
    if got["요약"]: text += f" [자동 요약 {got['요약']}번의 토큰은 기록에 없어 빠짐]"
    return text, changed

def cells(path, head, seconds=None):
    """머리 칸을 시트 한 행으로. 원본은 머리 칸이고 시트는 그것을 모은 표다."""
    m, file = NAME.fullmatch(path.stem), path.resolve().as_posix()
    row = {"날짜": datetime.fromisoformat(head["날짜"]), "파일": path.stem, "링크": "vscode://file/" + quote(file[0].lower() + file[1:], safe="/:"),
           "작성담당": "Ji" if ji_alone(path.stem, head) else head["작성담당"], "담당파트": "Ji" if m["tag"] in (None, "ji", "ji_edit") else m["tag"], "버전": f"v{m['v']}" if m["v"] else "최종"}
    if ji_alone(path.stem, head): return row
    return row | {"환경": head.get("환경"), "effort": head.get("effort"), "모델": head.get("모델", "").replace(", ", "\n"), "시작시간": time.fromisoformat(head["시작시간"]),
                  "완료시간": time.fromisoformat(head["완료시간"]), "소요시간": None if seconds is None else span(seconds), "토큰소모량": int(head["토큰소모량"]),
                  "토큰소모금액": float(head["토큰소모금액"]) if head.get("토큰소모금액") else None}

def flush():
    """시트에 아직 못 넣은 판을 모두 넣는다. 못 넣었으면 까닭."""
    waiting, rows = [], []
    for stem, state in states():
        if not state.get("wait"): continue
        try: path = find_draft(stem); rows.append(cells(path, head_read(path), state.get("seconds")))
        except (Halt, KeyError, ValueError): pass       # 그 사이 이름이 바뀌었거나 머리 칸이 지워진 판
        waiting.append((stem, state))
    if rows and (why := sheet_put(rows)): return f"{why}. 머리 칸에는 적었다. 시트에는 Excel을 닫고 \"작성log 채워\"라고 하면 들어간다"
    for stem, state in waiting: state_write(stem, state | {"wait": False})
    return ""

def sheet_names():
    import openpyxl
    ws = openpyxl.load_workbook(io.BytesIO(SHEET.read_bytes())).worksheets[0]       # 파일을 잡고 있지 않게 글자만 읽어 온다
    rows = [[str(v or "").strip() for v in r] for r in ws.iter_rows(values_only=True)]
    return {r[rows[0].index("파일")].removesuffix(".md") for r in rows[1:]}


# ---- 명령 ----
def record(target, agent=None, by=None, since=None, usage=None):
    """판 하나를 적는다. 판을 저장할 때마다 부른다. 같은 일로 두 번 불러도 값은 같다."""
    path = find_draft(target); stem, tag = path.stem, NAME.fullmatch(path.stem)["tag"]
    if tag is None and by not in ("세션", "Ji"): raise Halt("FINAL은 누가 손봤는지 붙인다: 세션이 문장을 손봤으면 --by 세션, Ji가 고르거나 혼자 고쳤으면 --by Ji")
    head, state = head_read(path), state_read(stem)
    if tag == "ji" or by == "Ji":
        seen = state or stem in sheet_names()       # 처음 적는 Ji 판의 머리 칸 날짜는 복사해 온 앞 판의 것이다
        head_write(path, {"날짜": seen and head.get("날짜") or f"{now():%Y-%m-%d}", "작성담당": "Ji"} | {k: None for k in COUNTED if head.get(k)})
        state_write(stem, {"wait": True}); why = flush()
        return f"{stem}: Ji 판이라 날짜, 파일, 담당, 버전만 적음" + (f". {why}" if why else "")
    if not state and head.get("토큰소모량") and stem in sheet_names():
        raise Halt(f"{stem}: 이미 적힌 판인데 어느 지시들을 센 것인지 남은 기록이 없다. 더하면 틀리므로 그대로 뒀다. Ji에게 알린다.")
    if usage: got, who = api_work(usage), "api"
    else:
        client, sid, rec = session_record(); who = "subagent" if agent else "세션"; omni = False
        if agent: omni = client == "claude" and through_omni(rec); rec = pick_agent(agent, rec, client, stem)
        elif writer := next((a for a in agents(rec, client) if wrote(a["file"], stem, sure=True)), None):
            raise Halt(f"{stem}: subagent {writer['kind']}가 쓴 판이다. --agent {writer['file'].stem.removeprefix('agent-') if client == 'claude' else writer['kind']}를 붙인다.")
        if path.stat().st_mtime_ns != state.get("mtime") or not state.get("marks"):     # 앞에 적은 뒤로 판을 다시 저장했을 때만 새 조각이다
            t, saved = now(), datetime.fromtimestamp(path.stat().st_mtime, KST)
            asks = [e.t for e in events(rec, client, bool(agent), omni) if e.kind == "ask" and e.t <= t]
            at = saved if asks and saved < asks[-1] else t      # 앞 지시에서 쓴 판을 늦게 적으면 그 지시의 몫이다
            state.setdefault("marks", []).append({"record": str(rec), "client": client, "sub": bool(agent), "omni": omni, "at": at.isoformat(), "since": since and clock(since).isoformat()})
        state |= {"session": sid, "say": True}
        got, state["closed"] = total(stem, state)
    state.pop("mtime", None); text, _ = fill(path, state, who, got)
    state["wait"] = True; state_write(stem, state); why = flush()
    return f"적음: {text}" + (f". {why}" if why else "")

def clock(text):
    """HH:MM[:SS]을 지금보다 앞선 가장 가까운 때로. 초가 없으면 그 분의 끝으로 본다."""
    t = datetime.combine(now().date(), time.fromisoformat(text), KST) + timedelta(seconds=59 if text.count(":") == 1 else 0)
    return t if t <= now() + timedelta(seconds=59) else t - timedelta(days=1)

def api_work(file):
    """API가 돌려준 사용량: [{model, start, end, usage}, ...]. usage는 받은 그대로."""
    calls = json.loads(Path(file).read_text(encoding="utf-8")); calls, parts = calls if isinstance(calls, list) else [calls], []
    for c in calls:
        u = c["usage"]; n = lambda *keys: next((u[k] for k in keys if u.get(k)), 0)
        if "cache_read_input_tokens" in u or "cache_creation_input_tokens" in u: parts += claude_parts(c, when(c["start"])); continue      # Anthropic 모양
        # OpenAI와 Gemini 모양: 입력에 다시 읽은 것이 들어 있고, Gemini는 생각 토큰을 출력과 따로 적는다(둘 다 출력 단가)
        read = (u.get("prompt_tokens_details") or u.get("input_tokens_details") or {}).get("cached_tokens") or n("cachedContentTokenCount", "cached_content_token_count", "total_cached_tokens")
        put = n("prompt_tokens", "input_tokens", "promptTokenCount", "prompt_token_count", "total_input_tokens") + n("toolUsePromptTokenCount", "tool_use_prompt_token_count")
        out = n("completion_tokens", "output_tokens", "candidatesTokenCount", "candidates_token_count", "total_output_tokens") + n("thoughtsTokenCount", "thoughts_token_count", "total_thought_tokens")
        out = max(out, n("total_tokens", "totalTokenCount", "total_token_count") - put)
        parts.append((c["model"], put + out, usd(c["model"], put - read, read, 0, 0, out, at=when(c["start"])), False))
    prices, begin, end = [p[2] for p in parts], [when(c["start"]) for c in calls], [when(c["end"]) for c in calls]
    return {"시작": min(begin), "완료": max(end), "초": sum(secs(a, b) for a, b in zip(begin, end)), "토큰": sum(p[1] for p in parts), "금액": None if None in prices else round(sum(prices), 4),
            "모델": list(dict.fromkeys(shown(p[0]) for p in parts)), "effort": [], "환경": "", "요약": 0, "한도": None, "단가 없음": sorted({shown(p[0]) for p in parts if p[2] is None})}

def finalize(sid, transcript, client):
    """turn 끝 hook이 부른다. 이 세션이 적은 판을 마지막 답까지 다시 세고, 이 세션이 쓰고 안 적은 판을 알린다."""
    try: rec = find_record(client, sid)
    except Halt: rec = Path(transcript or "없음")
    if not rec.is_file(): return {"message": "", "empty": [], "told": []}       # 기록을 안 남기는 세션
    if mine := [(stem, s) for stem, s in open_drafts() if s.get("session") == sid]: settle(rec, client)
    said, why = recount(mine), flush()
    return {"message": f"작성log에 적음: {' / '.join(said)}" + (f". {why}" if why else "") if said else ""} | news(sid, unrecorded(rec, client))

def open_drafts(): return [(stem, s) for stem, s in states() if s.get("marks") and not s.get("closed")]

def recount(pieces):
    """아직 늘 수 있는 판을 기록 끝까지 다시 세어 머리 칸에 적는다. 알릴 줄들을 준다."""
    said = []
    if pieces: prices()     # 단가 시트를 못 읽으면 여기서 멈춘다
    for stem, state in pieces:
        try: path = find_draft(stem); got, state["closed"] = total(stem, state); text, changed = fill(path, state, state["who"], got)
        except (Halt, OSError): continue        # 이름이 바뀐 판, 지워진 기록
        if changed or state.get("say"): said.append(text)
        state_write(stem, state | {"say": False})
    return said

def news(sid, left):
    """안 적은 판을 처음 알리는 것(empty)과 이 세션에 이미 알린 것(told)으로 나눈다. 판을 다시 저장하면 다시 처음이다."""
    file = STATE / "알림" / f"{sid}.json"
    try: known = json.loads(file.read_text(encoding="utf-8"))
    except (OSError, ValueError): known = {}
    now_ = {f.stem: f.stat().st_mtime_ns for f in left}
    out = {"empty": [n for n, t in now_.items() if known.get(n) != t], "told": [n for n, t in now_.items() if known.get(n) == t]}
    if out["empty"]: file.parent.mkdir(parents=True, exist_ok=True); save(file, json.dumps(known | now_, ensure_ascii=False).encode("utf-8"))
    return out

def settle(rec, client):
    """마지막 답의 토큰 줄이 적힐 때까지 최대 3초 기다린다."""
    for _ in range(15):
        last = next((e for e in reversed(events(rec, client)) if e.kind in ("use", "work", "stop")), None)
        if last and (last.ends or client == "codex" and last.kind == "use"): return
        sleep(.2)

def unrecorded(rec, client):
    """이 세션이나 그 subagent가 쓰고 안 적은 판: 토큰 칸이 비었거나, 적은 뒤에 또 썼다. Ji 판과 아직 쓰는 중인 subagent의 판은 뺀다."""
    maybe = []
    for f in drafts():
        head, state = head_read(f), state_read(f.stem)
        if ji_alone(f.stem, head): continue
        if not head.get("토큰소모량"): maybe.append((f, None))
        elif state.get("marks") and state.get("mtime") != f.stat().st_mtime_ns: maybe.append((f, when(state["marks"][-1]["at"])))
    team, out = agents(rec, client) if maybe else [], []
    for f, after in maybe:
        hands = [a["file"] for a in team if wrote(a["file"], f.stem, after=after)]
        # shortcut: 10분 넘게 조용한 subagent는 끊긴 것으로 본다. 10분 넘게 걸리는 요청이 생기면 다시 볼 것
        busy = any((evs := events(h, client, True)) and not evs[-1].ends and datetime.now().timestamp() - h.stat().st_mtime < 600 for h in hands)
        if not busy and (hands or wrote(rec, f.stem, after=after)): out.append(f)
    return out

def sync():
    """hook이 다 못 센 판을 마저 세고, 머리 칸은 찼는데 시트에 행이 없는 판을 넣는다. 그 밖의 있는 행은 건드리지 않는다."""
    recount(open_drafts())
    late = [stem for stem, s in states() if s.get("wait")]
    if why := flush(): return why
    have, new = sheet_names(), []
    for path in drafts():
        h = head_read(path)
        if path.stem in have or not h.get("날짜") or not h.get("작성담당"): continue
        if ji_alone(path.stem, h): new.append(cells(path, h))
        elif h.get("토큰소모량", "").isdigit():
            row = cells(path, h); n = int((datetime.combine(row["날짜"], row["완료시간"]) - datetime.combine(row["날짜"], row["시작시간"])).total_seconds()) % 86400
            new.append(row | {"소요시간": span(n)})
    new.sort(key=lambda r: (r["날짜"], NAME.fullmatch(r["파일"])["lesson"], int(NAME.fullmatch(r["파일"])["v"] or 999)))
    if new and (why := sheet_put(new)): return why
    names = late + [r["파일"] for r in new]
    return f"작성log에 넣음: {', '.join(names)}" if names else "작성log에 넣을 것이 없다"


# ---- 자체 시험 ----
def close(a, b): return a is not None and b is not None and abs(a - b) < 0.00005

def hms(t): return t.strftime("%H:%M:%S")

def sample(key, tmp):
    """시험자료 하나를 기록 파일로 되돌려 (파일, client, 맞는 답)을 준다."""
    s = json.loads(SAMPLES.read_text(encoding="utf-8"))[key]
    p = Path(tmp) / f"{key}.jsonl"
    p.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in s["줄"]) + "\n", encoding="utf-8")
    return p, s["client"], s.get("답", {})

def kst(text): return when(text + "+09:00")

def test_count_codex_38(tmp):
    p, client, want = sample("38", tmp)
    got = work(p, client, [(kst("2026-12-21T13:20:00"), None)])
    assert got["토큰"] == want["토큰"], got["토큰"]
    assert close(got["금액"], want["금액"]), got["금액"]
    assert (hms(got["시작"]), hms(got["완료"])) == (want["시작"], want["완료"])
    assert (got["모델"], got["effort"], got["환경"]) == (["sol 6.2"], ["high"], "codex")

def test_count_codex_two_instructions_27(tmp):
    p, client, want = sample("27", tmp)
    got = work(p, client, [(kst("2026-12-18T17:10:00"), None), (kst("2026-12-18T17:14:00"), None)])
    assert got["토큰"] == want["토큰"], got["토큰"]
    assert close(got["금액"], want["금액"]), got["금액"]
    assert (hms(got["시작"]), hms(got["완료"]), span(got["초"])) == (want["시작"], want["완료"], want["소요"]), span(got["초"])
    since = work(p, client, [(kst("2026-12-18T17:14:00"), kst("2026-12-18T17:07:30"))])
    assert (since["토큰"], since["초"]) == (got["토큰"], got["초"]), "--from으로 앞 지시부터 세어도 같아야 한다"

def test_count_codex_summary_40(tmp):
    p, client, want = sample("40", tmp)
    got = work(p, client, [(kst("2026-12-25T19:15:00"), None)])
    assert got["토큰"] == want["토큰"], got["토큰"]
    assert (hms(got["시작"]), hms(got["완료"]), span(got["초"])) == (want["시작"], want["완료"], want["소요"])
    assert got["모델"] == ["astra 6.3"]

def test_count_claude_36(tmp):
    p, client, want = sample("36", tmp)
    got = work(p, client, [(kst("2026-12-19T21:56:00"), None)])
    assert got["토큰"] == want["토큰"], got["토큰"]
    assert close(got["금액"], want["금액"]), got["금액"]
    assert (hms(got["시작"]), hms(got["완료"]), span(got["초"])) == (want["시작"], want["완료"], want["소요"])
    assert (got["모델"], got["effort"], got["환경"], got["요약"]) == (["opus 5.5"], ["high"], "claude", 1), got

def test_count_advisor(tmp):
    p, client, want = sample("advisor", tmp)
    got = work(p, client, [(kst("2026-12-20T10:00:30"), None)])
    assert (got["토큰"], got["모델"]) == (want["토큰"], want["모델"]), got
    assert close(got["금액"], want["금액"]), got["금액"]
    same = p.with_name("같은 모델.jsonl"); same.write_text(p.read_text(encoding="utf-8").replace("claude-sonnet-5-5", "claude-opus-5-5"), encoding="utf-8")
    assert work(same, client, [(kst("2026-12-20T10:00:30"), None)])["모델"] == ["opus 5.5"]        # 물어본 모델이 본 모델과 같으면 한 번만

def test_count_price_steps(tmp):
    for key in ("긴 입력", "haiku"):
        p, client, want = sample(key, tmp)
        got = work(p, client, [(kst("2026-12-20T10:01:30"), None)])
        assert got["토큰"] == want["토큰"] and close(got["금액"], want["금액"]), (key, got["토큰"], got["금액"])

def test_count_limits_40(tmp):
    p, client, _ = sample("40", tmp)
    a, b = work(p, client, [(kst("2026-12-25T19:15:00"), None)])["한도"]
    assert (a[:2], b[:2]) == ((11.0, 11.0), (53.0, 17.0)), (a, b)

def test_split_two_drafts_in_one_answer(tmp):
    p, client, _ = sample("이어짐", tmp)
    a, b = kst("2026-12-20T10:05:01"), kst("2026-12-20T10:09:00")
    first, second = work(p, client, [(a, None)], [b]), work(p, client, [(b, None)], [a])
    assert (first["토큰"], hms(first["시작"]), hms(first["완료"]), span(first["초"])) == (2000, "10:00:00", "10:05:00", "5m 0s"), first
    # 10:05:01~10:10:00에서 질문 창 2분을 빼고, 깨어난 10:20:00~10:21:00을 더한다
    assert (second["토큰"], hms(second["시작"]), hms(second["완료"]), span(second["초"])) == (3000, "10:05:01", "10:21:00", "3m 59s"), second

def test_split_back_to_first_draft(tmp):
    p, client, _ = sample("이어짐", tmp)
    a1, b, a2 = kst("2026-12-20T10:05:01"), kst("2026-12-20T10:08:30"), kst("2026-12-20T10:20:30")
    assert work(p, client, [(a1, None), (a2, None)], [b])["토큰"] == 4000
    assert work(p, client, [(b, None)], [a1, a2])["토큰"] == 1000

def test_whole_answer_when_recorded_once_or_twice(tmp):
    p, client, _ = sample("이어짐", tmp)
    a, b = kst("2026-12-20T10:05:01"), kst("2026-12-20T10:09:00")
    once, twice = work(p, client, [(a, None)]), work(p, client, [(a, None), (b, None)])
    assert (once["토큰"], span(once["초"]), hms(once["완료"])) == (5000, "9m 0s", "10:21:00"), once
    assert twice == once

def test_from_earlier_instruction(tmp):
    p, client, _ = sample("이어짐", tmp)
    got = work(p, client, [(kst("2026-12-20T10:05:01"), kst("2026-12-20T09:50:30"))])
    assert (got["토큰"], hms(got["시작"]), span(got["초"])) == (6000, "09:50:00", "10m 0s"), got

def test_helper_agents_added(tmp):
    p, client, _ = sample("이어짐", tmp)
    h, _, _ = sample("haiku", tmp)      # 10:01과 10:02의 요청 둘
    alone = work(p, client, [(kst("2026-12-20T10:05:01"), None)])
    got = work(p, client, [(kst("2026-12-20T10:05:01"), None)], helpers=[events(h, client, sub=True)])
    assert got["토큰"] == alone["토큰"] + 252000 and close(got["금액"], alone["금액"] + .0264), got
    assert (got["모델"], got["완료"], got["초"]) == (["opus 5.6", "haiku 5.5"], alone["완료"], alone["초"]), got

def test_subagent_last_call_only(tmp):
    p, client, _ = sample("subagent", tmp)
    first, again = (work(p, client, [(kst(t), None)], sub=True) for t in ("2026-12-20T10:10:00", "2026-12-20T10:33:00"))
    assert (first["토큰"], hms(first["시작"])) == (1000, "10:00:00"), first
    assert (again["토큰"], hms(again["시작"]), again["effort"]) == (2000, "10:30:00", ["extra high"]), again

def test_codex_subagent_ignores_copied_parent(tmp):
    p, client, _ = sample("codex subagent", tmp)
    got = work(p, client, [(kst("2026-12-20T10:03:00"), None)], sub=True)
    assert (got["토큰"], hms(got["시작"]), hms(got["완료"]), got["effort"]) == (10500, "10:00:01", "10:02:01", ["medium"]), got

def test_omni_counts_list_price_and_leaves_place_blank(tmp):      # Ji 2026-12-26: omni 판도 정가로 센다
    p, client, _ = sample("omni", tmp)
    got = work(p, client, [(kst("2026-12-20T10:01:30"), None)])
    assert (got["토큰"], got["금액"], got["환경"]) == (3000, .0033, ""), got       # Super 2번 (900×0.2 + 100×0.5) + Kimi (900×2 + 100×10), 1M으로 나눔
    assert got["모델"] == ["nemotron-3.5-super-120b-a12b", "kimi-k3.1-pro"], got["모델"]

def test_codex_wake_up_is_the_same_instruction(tmp):
    p, client, _ = sample("codex 깨어남", tmp)
    got = work(p, client, [(kst("2026-12-20T10:01:30"), None)])
    assert (got["토큰"], hms(got["완료"]), span(got["초"])) == (2000, "10:11:00", "3m 0s"), got

def test_omni_claude_model_same_price(tmp):
    p, client, _ = sample("omni claude", tmp)
    a, b = (work(p, client, [(kst(f"2026-12-20T{t}"), None)]) for t in ("10:01:30", "10:11:30"))
    assert (a["환경"], a["금액"]) == ("", .004) and (b["환경"], b["금액"]) == ("claude", .004), (a, b)

# 머리 칸 쓰기: 대사 본문은 한 글자도 바뀌지 않는다
def price_sheet(rows, title="token단가"):
    """시트 사본의 단가 시트를 이 줄들로 바꾼다."""
    wb = openpyxl.load_workbook(SHEET)
    for old in [t for t in wb.sheetnames if t == "token단가"]: del wb[old]
    ws = wb.create_sheet(title); [ws.append(r) for r in rows]; wb.save(SHEET)

def test_prices_come_from_the_sheet(tmp):
    sheet_copy(tmp); head = ["모델", "API 이름", "입력 토큰 상한", "출력", "입력", "캐시 읽기", "캐시 쓰기(짧게)", "캐시 쓰기(길게)", "확인일"]       # 칸 차례가 달라도 이름으로 찾는다
    head += ["적용 시작"]
    price_sheet([head, ["가짜 1", "claude-fake-1", None, 100, 10, 1, 20, 40, "2026-12-26"], ["가짜 2", "claude-fake-2", None, 5, 1, "-", None, None, None],
                 ["긴 것", "claude-fake-3", None, 8, 4, 2, 5, 8, None], ["짧은 것", "claude-fake-3", 1000, 4, 2, 1, 2.5, 4, None], [None] * 9,
                 ["오를 것", "gemini-fake", None, 2, 1, .1, None, None, None, None], ["오를 것", "gemini-fake", None, 4, 2, .2, None, None, None, datetime(2027, 1, 1)]])
    globals()["prices"] = SHEET_PRICES
    assert close(usd("claude-fake-1", 10000, 20000, 1000, 500, 2000), .1 + .02 + .02 + .02 + .2), usd("claude-fake-1", 10000, 20000, 1000, 500, 2000)
    assert close(usd("claude-fake-2", 1000, 0, 0, 0, 100), .0015) and usd("claude-fake-2", 1000, 5, 0, 0, 100) is None, "쓴 칸의 단가가 없으면 금액을 내지 않는다"
    assert close(usd("claude-fake-3", 1000, 0, 0, 0, 0), .002) and close(usd("claude-fake-3", 1001, 0, 0, 0, 0), .004004)
    assert [usd("gemini-fake", 1000, 0, 0, 0, 0, at=kst(f"{d}T12:00:00")) for d in ("2026-12-31", "2027-01-01")] == [.001, .002], "그 요청을 한 날의 단가로 센다"
    assert shown("claude-fake-1") == "가짜 1" and shown("claude-fake-1-20261201") == "가짜 1", "이름은 시트에 적힌 글자 그대로"
    assert usd("claude-opus-5-6", 1000, 0, 0, 0, 0) is None, "시트에 없는 모델은 script가 단가를 알고 있으면 안 된다"

def test_changed_price_changes_the_next_amount(tmp):
    v = Fake(tmp); f = v.draft(A1); v.session("이어짐", "10:05:00"); v.at("10:05:01"); globals()["prices"] = SHEET_PRICES
    row = lambda n: [["API 이름", "입력 토큰 상한", "입력", "캐시 읽기", "캐시 쓰기(짧게)", "캐시 쓰기(길게)", "출력", "모델", "적용 시작"], ["claude-opus-5-6", None, n, 0, 0, 0, 0, "Opus 5.6", None]]
    price_sheet([row(4)[0]]); assert "공식 단가가" in record(A1) and v.row(A1)[13] is None
    price_sheet(row(4)); record(A1); assert v.row(A1)[13] == .008, v.row(A1)
    price_sheet(row(40)); record(A1); assert v.row(A1)[13] == .08, v.row(A1)
    assert v.row(A1)[7] == "Opus 5.6", "H칸은 단가 시트의 모델 이름과 글자까지 같다"

def test_no_price_sheet_stops_loudly(tmp):
    v = Fake(tmp); f = v.draft(A1); v.session("이어짐", "10:05:00"); v.at("10:05:01"); globals()["prices"] = SHEET_PRICES; before = f.read_bytes()
    for rows, title in (([["a"]], "다른 시트"), ([["API 이름", "입력"]], "token단가")):
        price_sheet(rows, title)
        try: record(A1); assert False, "단가 시트를 못 읽으면 멈춰야 한다"
        except Halt as e: assert "token단가" in str(e), e
    assert f.read_bytes() == before
    v = Fake(tempfile.mkdtemp(dir=tmp)); v.draft(A1); log = v.session("이어짐", "10:05:00"); v.at("10:05:01"); globals()["prices"] = lambda: {}; record(A1)
    globals()["prices"] = SHEET_PRICES; price_sheet([["a"]], "다른 시트")
    try: finalize("S1", log, "claude"); assert False, "확정도 조용히 넘어가면 안 된다"
    except Halt as e: assert "token단가" in str(e), e

HEAD_FILLED = """---
날짜: 2026-12-25
작성담당: 세션
환경: codex
effort: High
모델: Astra 6.3
시작시간: 19:05
완료시간: 19:15
토큰소모량:
토큰소모금액:
입력:
  - "[Hangul-5_draft_v2_ji_01.md](Hangul-5_draft_v2_ji_01.md)"
메모: Ji의 한국어 메모와 영어 대사를 바탕으로 작성. Brian 검토 생략.
---
"""
BODY = "\n<!-- 레슨: Hangul-5 -->\n\n## 1\n\nOkay, 토큰소모량: 이 줄은 본문이다.\n---\n날짜: 본문\n---\nBye.  \n"
VALUES = {"날짜": "2026-12-25", "작성담당": "세션", "환경": "codex", "effort": "high", "모델": "astra 6.3", "시작시간": "19:05:46",
          "완료시간": "19:26:34", "토큰소모량": "11055885", "토큰소모금액": "7.6976"}

def draft(tmp, text, name="Hangul-5_draft_v3_ji_edit_01.md", nl="\n"):
    p = Path(tmp) / name; p.write_bytes(text.replace("\n", nl).encode("utf-8")); return p

def test_head_fills_cells_and_keeps_body(tmp):
    for nl in ("\n", "\r\n"):
        p = draft(tmp, HEAD_FILLED + BODY, nl=nl)
        assert head_write(p, VALUES) is True
        text = p.read_bytes().decode("utf-8")
        assert text.endswith(BODY.replace("\n", nl)), "본문이 바뀜"
        assert text.count("\n") == text.count(nl), "줄바꿈이 섞임"
        head = head_read(p)
        assert {k: head[k] for k in VALUES} == VALUES, head
        assert "Hangul-5_draft_v2_ji_01.md" in text and head["메모"].startswith("Ji의 한국어 메모"), head
        assert list(head) == ["날짜", "작성담당", "환경", "effort", "모델", "시작시간", "완료시간", "토큰소모량", "토큰소모금액", "입력", "메모"], list(head)
        assert head_write(p, VALUES) is False, "같은 값이면 파일을 건드리지 않는다"

def test_head_added_when_missing(tmp):
    p = draft(tmp, "---\n입력:\n  - \"[a](a.md)\"\n---\n" + BODY)
    head_write(p, VALUES)
    text = p.read_text(encoding="utf-8")
    assert text.startswith("---\n날짜: 2026-12-25\n작성담당: 세션\n") and "토큰소모금액: 7.6976\n입력:\n  - " in text, text[:300]
    assert text.endswith("---\n" + BODY)
    q = draft(tmp, BODY, "Hangul-5_conti_v1_display_01.md")
    head_write(q, VALUES)
    assert q.read_text(encoding="utf-8").endswith("토큰소모금액: 7.6976\n---\n" + BODY)

def test_head_money_within_rounding_is_left_alone(tmp):
    p = draft(tmp, HEAD_FILLED.replace("토큰소모금액:", "토큰소모금액: 1.1195106") + BODY)
    head_write(p, {"토큰소모금액": "1.1195"})
    assert head_read(p)["토큰소모금액"] == "1.1195106"

def test_head_drops_cells(tmp):
    p = draft(tmp, HEAD_FILLED + BODY)
    head_write(p, {"작성담당": "Ji", "환경": None, "effort": None, "모델": None, "시작시간": None, "완료시간": None, "토큰소모량": None, "토큰소모금액": None})
    assert list(head_read(p)) == ["날짜", "작성담당", "입력", "메모"] and p.read_text(encoding="utf-8").endswith("---\n" + BODY)

def test_head_summary_note(tmp):
    for memo in ("메모: Ji의 한국어 메모", 'memo없음', """메모: '레슨 인덱스의 "Codex Astra"는 틀림 / 끝'""", '메모: "누가: Ji가 씀"'):
        text = HEAD_FILLED.split("메모:")[0] + ("" if memo == "memo없음" else memo + "\n") + "---\n" + BODY
        p = draft(tmp, text); before = head_read(p).get("메모", "")
        head_write(p, VALUES, missing=2)
        assert head_read(p)["메모"] == (before + " " if before else "") + "[자동 요약 2번의 토큰은 빠짐]", head_read(p)["메모"]
        head_write(p, VALUES, missing=2); head_write(p, VALUES, missing=3)
        assert head_read(p)["메모"].count("자동 요약") == 1 and "3번" in head_read(p)["메모"]
        head_write(p, VALUES, missing=0)
        assert head_read(p).get("메모", "") == before and p.read_text(encoding="utf-8").endswith("---\n" + BODY)

# 시트 채우기: 진짜 시트의 사본에서만 돌린다
def sheet_copy(tmp):
    """작성log.xlsx의 사본을 진짜 자리에 바꿔 끼운다."""
    global SHEET, STATE
    SHEET, STATE = Path(tmp) / "작성log.xlsx", Path(tmp) / "state"
    SHEET.write_bytes(REAL_SHEET.read_bytes()); return SHEET

def everything(path): return sheet_look(path.read_bytes())

@contextmanager
def excel_has(path):
    """Excel처럼 남이 쓰지 못하게 파일을 잡고 있는다."""
    k = ctypes.windll.kernel32; k.CreateFileW.restype = ctypes.c_void_p
    h = k.CreateFileW(str(path), 0xC0000000, 1, None, 3, 0, None)
    try: yield
    finally: k.CloseHandle(ctypes.c_void_p(h))

def row_named(path, name):
    ws = openpyxl.load_workbook(path).worksheets[0]
    return [[c.value for c in r[:16]] + [r[1].hyperlink.target if r[1].hyperlink else None, r[0].row] for r in ws.iter_rows(min_row=2) if str(r[1].value or "").removesuffix(".md") == name]

FULL = {"날짜": datetime(2026, 12, 27), "파일": "Hangul-99_draft_v1_dwight_01", "작성담당": "subagent", "담당파트": "dwight", "버전": "v1", "환경": "claude",
        "effort": "high", "모델": "sonnet 5.5\nopus 5.5", "시작시간": time(9, 0, 1), "완료시간": time(9, 12, 4), "소요시간": "12m 3s",
        "토큰소모량": 1234567, "토큰소모금액": 1.2345, "링크": "vscode://file/c:/vault/x/Hangul-99_draft_v1_dwight_01.md"}

def test_sheet_new_row_once(tmp):
    path = sheet_copy(tmp); before = everything(path)
    assert sheet_put([FULL]) is None and sheet_put([FULL]) is None
    rows = row_named(path, FULL["파일"])
    assert len(rows) == 1, f"행이 {len(rows)}개"
    assert rows[0][:17] == [FULL[k] for k in ("날짜", "파일", "작성담당", "담당파트", "버전", "환경", "effort", "모델")] + [None] + [FULL[k] for k in ("시작시간", "완료시간", "소요시간", "토큰소모량", "토큰소모금액")] + [None, None, FULL["링크"]], rows[0]
    after = everything(path); title = openpyxl.load_workbook(path).worksheets[0].title
    used = max(int(re.sub(r"\D", "", k[1])) for k, v in before.items() if k[0] == title and k[1] != "시트" and v[0] is not None)
    assert rows[0][17] == used + 1, (rows[0][17], used)
    assert {k: v for k, v in after.items() if k in before and v != before[k] and re.sub(r"\D", "", k[1]) != str(used + 1)} == {}, "다른 칸이 바뀜"
    look = {k: after[title, f"{k}{used + 1}"][1][0] for k in "AJKMN"}
    assert (look["M"], look["J"], look["K"]) == ("#,##0", "h:mm:ss", "h:mm:ss") and "$" in look["N"] and "dd" in look["A"], look
    assert after[title, f"H{used + 1}"][1][6] is True, "모델 칸은 줄바꿈 모양이어야 한다"

def test_sheet_updates_only_agent_cells(tmp):
    path = sheet_copy(tmp); wb = openpyxl.load_workbook(path); ws = wb.worksheets[0]
    r = next(c.row for c in ws["B"][1:] if c.value and c.comment and ws.cell(c.row, 13).value); name = ws.cell(r, 2).value.removesuffix(".md")
    ws.cell(r, 2).value = name + ".md"; ws.cell(r, 6).value = "omni"; ws.cell(r, 9).value = 77; ws.cell(r, 15).value = .42; ws.cell(r, 16).value = .06; wb.save(path)
    before = everything(path)
    sheet_put([FULL | {"파일": name, "환경": "", "토큰소모금액": None}])
    rows, after = row_named(path, name), everything(path)
    assert len(rows) == 1 and rows[0][1] == name and rows[0][5] == "omni" and (rows[0][8], rows[0][14], rows[0][15]) == (77, .42, .06), rows
    assert rows[0][12] == 1234567 and rows[0][13] == before[ws.title, f"N{r}"][0], "빈 값이 있던 값을 덮었다"
    changed = {k[1] for k, v in after.items() if v != before.get(k)}
    assert changed <= {f"{c}{r}" for c in "ABCDEGHJKLM"}, changed
    assert after[ws.title, f"B{r}"][3] == before[ws.title, f"B{r}"][3], "메모가 바뀜"

def test_sheet_ji_row_has_five_cells(tmp):
    path = sheet_copy(tmp)
    sheet_put([{k: FULL[k] for k in ("날짜", "링크")} | {"파일": "Hangul-99_draft_v3_ji_01", "작성담당": "Ji", "담당파트": "Ji", "버전": "v3"}])
    assert row_named(path, "Hangul-99_draft_v3_ji_01")[0][:16] == [FULL["날짜"], "Hangul-99_draft_v3_ji_01", "Ji", "Ji", "v3"] + [None] * 11

def test_sheet_waits_while_excel_is_open(tmp):
    path = sheet_copy(tmp); before = path.read_bytes()
    with excel_has(path): assert "Excel" in (sheet_put([FULL]) or "")
    assert path.read_bytes() == before
    path.with_name("~$" + path.name).write_bytes(b"x")      # Excel이 죽으며 남긴 표시는 막지 않는다
    assert sheet_put([FULL]) is None and len(row_named(path, FULL["파일"])) == 1
    assert [f.name for f in Path(tmp).iterdir() if f.suffix == ".tmp"] == [], "옆에 쓴 임시 파일이 남음"
    assert [f.read_bytes() for f in (STATE / "backup").iterdir()] == [before], "쓰기 전 사본이 없다"

def test_sheet_rereads_when_ji_saved_meanwhile(tmp):
    path = sheet_copy(tmp); real, calls = globals()["sheet_same"], []
    def ji_saves(*a):
        if not calls:
            wb = openpyxl.load_workbook(path); wb.worksheets[0]["I2"].value = 99; wb.save(path)
        calls.append(1); return real(*a)
    globals()["sheet_same"] = ji_saves
    try: assert sheet_put([FULL]) is None
    finally: globals()["sheet_same"] = real
    ws = openpyxl.load_workbook(path).worksheets[0]
    assert ws["I2"].value == 99 and len(row_named(path, FULL["파일"])) == 1 and len(calls) == 2, (ws["I2"].value, len(calls))

def test_sheet_keeps_auto_height(tmp):
    path = sheet_copy(tmp); sheet_put([FULL])
    fixed = lambda p: set(re.findall(r'<row r="(\d+)"[^>]*customHeight="1"', zipfile.ZipFile(p).read("xl/worksheets/sheet1.xml").decode("utf-8")))
    assert fixed(path) == fixed(REAL_SHEET), "자동 높이 행이 고정 높이로 바뀜"

# 명령: 가짜 vault와 가짜 기록 폴더에서 record, finalize, sync를 실제처럼 부른다
class Fake:
    """레슨 폴더 하나, 시트 사본, Claude·Codex 기록 폴더가 든 가짜 자리."""
    def __init__(self, tmp):
        global ROOT
        sheet_copy(tmp); self.tmp = Path(tmp); ROOT = self.tmp / "vault"
        self.draft_dir = ROOT / PROD / "02_Hangul/99_Test/draft"; self.draft_dir.mkdir(parents=True)
        (self.draft_dir.parent / "conti").mkdir()
        for k in ("CODEX_THREAD_ID", "CLAUDE_CODE_SESSION_ID"): os.environ.pop(k, None)
        os.environ["CLAUDE_CONFIG_DIR"], os.environ["CODEX_HOME"] = str(self.tmp / "claude"), str(self.tmp / "codex")
    def at(self, clock, day="2026-12-20"):
        t = kst(f"{day}T{clock}"); globals()["now"] = lambda: t; return t
    def session(self, key, until="23:59:59", sid="S1", extra=()):
        """시험자료를 그 시각까지만 적힌 세션 기록으로 둔다(일하는 도중의 기록을 흉내)."""
        s = json.loads(SAMPLES.read_text(encoding="utf-8"))[key]; lines = [x for x in s["줄"] if "timestamp" not in x or hms(when(x["timestamp"])) <= until] + list(extra)
        if s["client"] == "claude": f, env = self.tmp / f"claude/projects/p/{sid}.jsonl", "CLAUDE_CODE_SESSION_ID"
        else: f, env = self.tmp / f"codex/sessions/2026/12/20/rollout-2026-12-20T10-00-00-{sid}.jsonl", "CODEX_THREAD_ID"
        os.environ[env] = sid; return self.write(f, lines)
    def agent(self, key, kind, aid, sid="S1", extra=()):
        s = json.loads(SAMPLES.read_text(encoding="utf-8"))[key]
        f = self.write(self.tmp / f"claude/projects/p/{sid}/subagents/agent-{aid}.jsonl", s["줄"] + list(extra))
        f.with_name(f"agent-{aid}.meta.json").write_text(json.dumps({"agentType": kind}), encoding="utf-8"); return f
    def write(self, f, lines):
        f.parent.mkdir(parents=True, exist_ok=True); f.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in lines) + "\n", encoding="utf-8"); return f
    def draft(self, name, clock="10:04:59", head="---\n입력:\n  - \"[a](a.md)\"\n---\n", sub="draft"):
        """그 시각에 저장된 판."""
        f = self.draft_dir.parent / sub / f"{name}.md"; f.write_bytes((head + BODY).encode("utf-8")); self.saved(f, clock); return f
    def saved(self, f, clock): t = kst(f"2026-12-20T{clock}").timestamp(); os.utime(f, (t, t))
    def row(self, name): r = row_named(SHEET, name); assert len(r) <= 1, f"{name} 행이 {len(r)}개"; return r[0] if r else None

def tool(clock, name, text, stop="tool_use", **k):
    return {"timestamp": f"2026-12-20T{clock}+09:00", "type": "assistant", "requestId": f"q{clock}{name}", "message": {"model": "claude-opus-5-6", "stop_reason": stop, "content": [{"type": "tool_use", "name": name, "id": f"i{clock}{name}", "input": {"x": text}}], "usage": {"input_tokens": 1000}}} | k

A1, A2 = "Hangul-99_draft_v1_dwight_01", "Hangul-99_draft_v2_brian_01"

def test_record_then_finalize_session_draft(tmp):
    v = Fake(tmp); f = v.draft(A1); log = v.session("이어짐", "10:05:00"); v.at("10:05:01")
    assert A1 in record(A1), "record는 무엇을 적었는지 알려 준다"
    head = head_read(f)
    assert [head[k] for k in HEAD[:9]] == ["2026-12-20", "세션", "claude", "high", "opus 5.6", "10:00:00", "10:05:00", "2000", "0.008"], head
    assert v.row(A1)[:16] == [datetime(2026, 12, 20), A1, "세션", "dwight", "v1", "claude", "high", "opus 5.6", None, time(10, 0), time(10, 5), "5m 0s", 2000, .008, None, None], v.row(A1)
    assert v.row(A1)[16].endswith(f"/draft/{A1}.md") and "vscode://file/" in v.row(A1)[16]
    v.session("이어짐", "10:10:00"); v.at("10:10:01"); said = finalize("S1", log, "claude")
    assert head_read(f)["완료시간"] == "10:10:00" and v.row(A1)[10:14] == [time(10, 10), "8m 0s", 4000, .016], v.row(A1)
    assert A1 in said["message"] and "8m 0s" in said["message"] and "$0.02" in said["message"] and said["empty"] == [], said
    assert finalize("S1", log, "claude")["message"] == "", "바뀐 것이 없으면 다시 알리지 않는다"
    v.session("이어짐", "10:21:00"); v.at("10:21:01"); finalize("S1", log, "claude")       # 알림으로 깨어나 더 일함
    assert v.row(A1)[10:13] == [time(10, 21), "9m 0s", 5000], v.row(A1)
    v.session("이어짐"); v.at("11:01:01"); assert finalize("S1", log, "claude")["message"] == ""      # 새 지시는 이 판 몫이 아니다
    assert v.row(A1)[12] == 5000 and f.read_text(encoding="utf-8").endswith("---\n" + BODY)

def test_two_drafts_in_one_answer(tmp):
    v = Fake(tmp); v.draft(A1); log = v.session("이어짐", "10:05:00"); v.at("10:05:01"); record(A1)
    v.draft(A2, "10:08:59"); v.session("이어짐", "10:08:59"); v.at("10:09:00"); record(A2)
    v.session("이어짐", "10:10:00"); v.at("10:10:01"); said = finalize("S1", log, "claude")["message"]
    assert (v.row(A1)[12], v.row(A2)[12]) == (2000, 2000) and v.row(A2)[9:11] == [time(10, 5, 1), time(10, 10)], (v.row(A1), v.row(A2))
    assert A1 in said and A2 in said

def test_late_record_goes_to_the_answer_that_wrote_it(tmp):
    v = Fake(tmp); v.draft(A1, "10:04:59"); v.session("이어짐"); v.at("11:01:00"); record(A1)
    assert v.row(A1)[9:13] == [time(10, 0), time(10, 21), "9m 0s", 5000], v.row(A1)

def test_record_again_without_new_writing_changes_nothing(tmp):
    v = Fake(tmp); f = v.draft(A1); v.session("이어짐", "10:05:00"); v.at("10:05:01"); record(A1)
    v.session("이어짐"); v.at("11:01:00"); record(A1); record(A1)
    assert v.row(A1)[12] == 5000, v.row(A1)
    v.saved(f, "11:00:30"); record(A1)       # 새 지시에서 본문을 다시 고쳤다: 그 지시만 더한다
    assert v.row(A1)[12] == 6000 and v.row(A1)[11] == "10m 0s", v.row(A1)

def test_subagent_draft_and_helpers(tmp):
    v = Fake(tmp); v.draft(A2, "10:31:30"); v.session("이어짐", "10:21:00"); v.agent("subagent", "brian", "b1"); v.agent("haiku", "Explore", "e1"); v.at("10:33:00")
    record(A2, agent="b1")
    assert v.row(A2)[2:8] == ["subagent", "brian", "v2", "claude", "extra high", "opus 5.6"] and v.row(A2)[9:13] == [time(10, 30), time(10, 32), "2m 0s", 2000], v.row(A2)
    v.draft(A1); record(A1)       # 세션 판에는 보조 agent(Explore) 몫을 더하고 brian 몫은 뺀다
    assert v.row(A1)[12] == 5000 + 252000 and v.row(A1)[7] == "opus 5.6\nhaiku 5.5", v.row(A1)

def test_subagent_draft_needs_its_agent(tmp):
    v = Fake(tmp); v.draft(A1, "10:00:40"); v.session("이어짐", "10:21:00"); v.at("10:22:00")
    v.agent("subagent", "dwight", "d1", extra=[tool("10:00:40", "Write", str(v.draft_dir / f"{A1}.md"))])
    try: record(A1); assert False, "막아야 한다"
    except Halt as e: assert "--agent d1" in str(e), e
    record(A1, agent="dwight"); assert v.row(A1)[2:4] == ["subagent", "dwight"]

def test_ji_draft_and_final(tmp):
    v = Fake(tmp); v.session("이어짐", "10:05:00"); v.at("10:05:01")
    copied = HEAD_FILLED.replace("토큰소모량:", "토큰소모량: 123")        # 앞 판을 복사해 만든 머리 칸
    j, f = v.draft("Hangul-99_draft_v3_ji_01", head=copied), v.draft("Hangul-99_draft_FINAL", head=copied)
    record(j.stem)
    assert v.row(j.stem)[:16] == [datetime(2026, 12, 20), j.stem, "Ji", "Ji", "v3"] + [None] * 11, "복사해 온 앞 판의 날짜가 아니라 오늘"
    v.at("10:05:01", "2026-12-22"); record(j.stem); assert v.row(j.stem)[0] == datetime(2026, 12, 20), "다시 적어도 처음 날짜 그대로"
    v.at("10:05:01")
    assert list(head_read(j)) == ["날짜", "작성담당", "토큰소모금액", "입력", "메모"] and head_read(j)["작성담당"] == "Ji", head_read(j)
    try: record(f.stem); assert False, "FINAL은 누가 손봤는지 받아야 한다"
    except Halt as e: assert "--by" in str(e)
    record(f.stem, by="세션"); assert v.row(f.stem)[2:5] == ["세션", "Ji", "최종"] and v.row(f.stem)[12] == 2000, v.row(f.stem)

def test_sync_ji_copy_never_recorded(tmp):
    v = Fake(tmp); v.at("12:00:00"); v.draft("Hangul-99_draft_v3_ji_01", head="---\n날짜: 2026-12-25\n작성담당: subagent\n모델: opus 5.5\n토큰소모량: 123\n---\n"); sync()
    assert v.row("Hangul-99_draft_v3_ji_01")[2:16] == ["Ji", "Ji", "v3"] + [None] * 11, v.row("Hangul-99_draft_v3_ji_01")

def test_final_by_ji(tmp):
    v = Fake(tmp); v.at("10:05:01"); f = v.draft("Hangul-99_draft_FINAL", head=HEAD_FILLED.replace("토큰소모량:", "토큰소모량: 123"))
    record(f.stem, by="Ji"); assert v.row(f.stem)[2:16] == ["Ji", "Ji", "최종"] + [None] * 11, v.row(f.stem)

def test_conti_draft(tmp):
    v = Fake(tmp); v.session("이어짐", "10:05:00"); v.at("10:05:01"); v.draft("Hangul-99_conti_v1_display_01", sub="conti")
    record("Hangul-99_conti_v1_display_01"); assert v.row("Hangul-99_conti_v1_display_01")[2:5] == ["세션", "display", "v1"]

def test_api_draft(tmp):
    v = Fake(tmp); v.session("이어짐", "10:05:00"); v.at("10:05:01"); v.draft(A1)
    u = v.tmp / "usage.json"
    u.write_text(json.dumps([{"model": "gpt-6.2-sol", "start": "2026-12-20T09:00:00+09:00", "end": "2026-12-20T09:01:00+09:00", "usage": {"prompt_tokens": 10000, "completion_tokens": 500, "total_tokens": 10500, "prompt_tokens_details": {"cached_tokens": 8000}}},
                             {"model": "claude-opus-5-5", "start": "2026-12-20T09:02:00+09:00", "end": "2026-12-20T09:02:30+09:00", "usage": {"input_tokens": 1000, "output_tokens": 100, "cache_read_input_tokens": 0}}]), encoding="utf-8")
    record(A1, usage=str(u))      # 새로 2,000 x $2 + 다시 8,000 x $0.10 + 씀 500 x $10 = $0.0098 / 1,000 x $4 + 100 x $20 = $0.0060
    assert v.row(A1)[2:14] == ["api", "dwight", "v1", None, None, "sol 6.2\nopus 5.5", None, time(9, 0), time(9, 2, 30), "1m 30s", 11600, .0158], v.row(A1)
    u.write_text(json.dumps({"model": "mistral-large", "start": "2026-12-20T09:00:00+09:00", "end": "2026-12-20T09:01:00+09:00", "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15}}), encoding="utf-8")
    v.draft(A2); record(A2, usage=str(u)); assert v.row(A2)[7] == "mistral-large" and v.row(A2)[12:14] == [15, None], v.row(A2)

def test_api_gemini_counts_thinking(tmp):
    call = lambda u: [{"model": "gemini-3.8-flash", "start": "2026-12-27T10:00:00+09:00", "end": "2026-12-27T10:01:00+09:00", "usage": u}]; f = Path(tmp) / "u.json"
    want = (5000 * .75 + 3000 * .075 + (200 + 800) * 3.75) / 1e6       # 생각 토큰도 출력 단가로 낸다(공식 문서)
    for u in ({"promptTokenCount": 8000, "cachedContentTokenCount": 3000, "candidatesTokenCount": 200, "thoughtsTokenCount": 800, "totalTokenCount": 9000},
              {"prompt_token_count": 8000, "cached_content_token_count": 3000, "candidates_token_count": 200, "thoughts_token_count": 800, "total_token_count": 9000},
              {"total_input_tokens": 8000, "total_cached_tokens": 3000, "total_output_tokens": 200, "total_thought_tokens": 800, "total_tokens": 9000},
              {"promptTokenCount": 8000, "cachedContentTokenCount": 3000, "candidatesTokenCount": 200, "thoughtsTokenCount": 800},
              {"promptTokenCount": 7000, "toolUsePromptTokenCount": 1000, "cachedContentTokenCount": 3000, "candidatesTokenCount": 200, "thoughtsTokenCount": 800, "totalTokenCount": 9000}):
        f.write_text(json.dumps(call(u)), encoding="utf-8"); got = api_work(str(f)); assert got["토큰"] == 9000 and close(got["금액"], want), (u, got)

def test_filled_draft_without_pieces_is_left_alone(tmp):
    v = Fake(tmp); f = v.draft(A1); v.session("이어짐", "10:05:00"); v.at("10:05:01"); record(A1)
    shutil.rmtree(STATE); before = f.read_bytes(), SHEET.read_bytes()
    try: record(A1); assert False, "조각 기록이 없는 채워진 판은 막아야 한다"
    except Halt as e: assert "이미" in str(e), e
    assert (f.read_bytes(), SHEET.read_bytes()) == before
    v.draft(A2, head=HEAD_FILLED.replace("토큰소모량:", "토큰소모량: 123")); record(A2)       # 앞 판을 복사한 새 판은 시트에 행이 없다
    assert v.row(A2)[12] == 2000, v.row(A2)

def test_excel_open_then_sync(tmp):
    v = Fake(tmp); f = v.draft(A1); log = v.session("이어짐", "10:09:59"); v.at("10:09:59")
    with excel_has(SHEET):
        assert "Excel" in record(A1)
        v.session("이어짐", "10:10:00"); v.at("10:10:01"); said = finalize("S1", log, "claude"); assert "Excel" in said["message"], said
        assert finalize("S1", log, "claude")["message"] == "", "같은 말을 답마다 되풀이하지 않는다"
    assert head_read(f)["토큰소모량"] == "4000" and v.row(A1) is None
    assert A1 in sync() and v.row(A1)[11:13] == ["8m 0s", 4000], v.row(A1)
    assert A1 not in sync()

def test_next_record_carries_waiting_rows(tmp):
    v = Fake(tmp); v.draft(A1); v.session("이어짐", "10:05:00"); v.at("10:05:01")
    with excel_has(SHEET): record(A1)
    v.draft("Hangul-99_draft_v3_ji_01"); record("Hangul-99_draft_v3_ji_01"); assert v.row(A1)[12] == 2000

def test_sync_adds_missing_rows_only(tmp):
    v = Fake(tmp); v.at("12:00:00"); full = HEAD_FILLED.replace("토큰소모량:", "토큰소모량: 1000").replace("토큰소모금액:", "토큰소모금액: 0.5").replace("시작시간: 19:05", "시작시간: 19:05:00").replace("완료시간: 19:15", "완료시간: 19:15:30")
    v.draft(A1, head=full); v.draft(A2, head=full.replace("1000", "기록 없음")); v.draft("Hangul-99_draft_v3_ji_01", head="---\n날짜: 2026-12-25\n작성담당: Ji\n---\n"); v.draft("Hangul-99_draft_v4_ji_edit_01")
    said = sync()
    assert v.row(A1)[9:14] == [time(19, 5), time(19, 15, 30), "10m 30s", 1000, .5] and v.row("Hangul-99_draft_v3_ji_01")[2] == "Ji", said
    assert v.row(A2) is None and v.row("Hangul-99_draft_v4_ji_edit_01") is None
    wb = openpyxl.load_workbook(SHEET); wb.worksheets[0].cell(v.row(A1)[17], 12).value = "9m 0s"; wb.save(SHEET); sync()
    assert v.row(A1)[11] == "9m 0s", "있는 행은 건드리지 않는다"

def test_sync_finishes_what_the_hook_missed(tmp):
    v = Fake(tmp); f = v.draft(A1); v.session("이어짐", "10:05:00"); v.at("10:05:01"); record(A1)
    v.session("이어짐"); v.at("12:00:00"); assert A1 in sync() and head_read(f)["토큰소모량"] == "5000" and v.row(A1)[12] == 5000, v.row(A1)
    assert A1 not in sync()

def test_unfilled_drafts_of_this_session(tmp):
    v = Fake(tmp); v.at("10:22:00"); w = lambda n, clock="10:04:00", t="Write", **k: tool(clock, t, str(v.draft_dir / f"{n}.md"), **k)
    v.draft(A1); v.draft(A2); v.draft("Hangul-99_draft_v3_ji_01"); v.draft("Hangul-99_draft_v4_ji_edit_01", head="---\n작성담당: 세션\n토큰소모량:\n---\n"); v.draft("Hangul-99_draft_FINAL", head="---\n작성담당: Ji\n---\n")
    log = v.session("이어짐", "10:21:00", extra=[w(A1), w("Hangul-99_draft_v3_ji_01"), w("Hangul-99_draft_FINAL"), w(A2, t="Read")])
    left = lambda: (lambda r: (r["empty"], r["told"]))(finalize("S1", log, "claude"))
    assert left() == ([A1], []), "읽기만 한 판, Ji 판, 이름이 안 나온 판은 넘어간다"
    assert left() == ([], [A1]), "한 번 알린 판은 따로 준다: hook이 답마다 막지 않게"
    v.agent("subagent", "brian", "b1", extra=[w(A2, "10:40:00")]); assert left() == ([], [A1]), "아직 쓰는 중인 subagent의 판은 넘어간다"
    v.agent("subagent", "brian", "b1", extra=[w(A2, "10:40:00"), tool("10:41:00", "Read", "x", stop="end_turn")]); assert left() == ([A2], [A1])
    record(A1); assert left() == ([], [A2])

def test_rewritten_draft_not_recorded_again(tmp):
    v = Fake(tmp); f = v.draft(A1); v.at("10:05:01"); edit = lambda clock, name="Edit": tool(clock, name, str(f)); first = edit("10:04:00", "Write")
    log = v.session("이어짐", "10:05:00", extra=[first]); record(A1)
    v.session("이어짐", "10:21:00", extra=[first]); v.at("10:21:01"); assert finalize("S1", log, "claude")["empty"] == []
    v.session("이어짐", extra=[first, edit("11:00:20", "Read")]); v.at("11:01:01"); v.saved(f, "11:00:30")
    assert finalize("S1", log, "claude")["empty"] == [], "Ji가 고쳐 저장한 것은 세션의 일이 아니다"
    v.session("이어짐", extra=[first, edit("11:00:20")]); assert finalize("S1", log, "claude")["empty"] == [A1], "적은 뒤에 이 세션이 또 고쳤다"
    record(A1); again = finalize("S1", log, "claude"); assert (again["empty"], again["told"]) == ([], []) and v.row(A1)[12] == 6000 + 2000, v.row(A1)
    v.session("이어짐", extra=[first, edit("11:00:20"), edit("11:01:30")]); v.at("11:01:40"); v.saved(f, "11:01:31")
    assert finalize("S1", log, "claude")["empty"] == [A1], "또 고치면 또 알린다"

def test_finalize_finds_the_record_by_session(tmp):
    v = Fake(tmp); f = v.draft(A1); v.session("이어짐", "10:05:00"); v.at("10:05:01"); record(A1)
    v.session("이어짐", "10:10:00"); v.at("10:10:01"); assert A1 in finalize("S1", "", "claude")["message"] and head_read(f)["토큰소모량"] == "4000"
    assert finalize("없는세션", "", "claude") == {"message": "", "empty": [], "told": []}, "기록을 안 남기는 세션은 조용히 넘어간다"

def test_codex_session_and_subagent(tmp):
    v = Fake(tmp); v.draft(A1, "10:01:30"); log = v.session("긴 입력", sid="T1"); v.at("10:03:00"); record(A1)
    assert v.row(A1)[5:8] == ["codex", "high", "sol 6.2"] and v.row(A1)[12:14] == [574000, .344], v.row(A1)
    child = json.loads(SAMPLES.read_text(encoding="utf-8"))["codex subagent"]["줄"]; child[0]["payload"]["source"]["subagent"]["thread_spawn"]["parent_thread_id"] = "T1"
    v.write(v.tmp / "codex/sessions/2026/12/20/rollout-2026-12-20T10-00-01-C1.jsonl", child + [{"timestamp": "2026-12-20T10:02:00+09:00", "type": "response_item", "payload": {"type": "custom_tool_call", "name": "exec", "input": f"apply_patch {A2}.md"}}])
    v.draft(A2, "10:02:00"); record(A2, agent="brian")
    assert v.row(A2)[2:8] == ["subagent", "brian", "v2", "codex", "medium", "sol 6.2"] and v.row(A2)[12] == 10500, v.row(A2)
    record(A1); assert v.row(A1)[12] == 574000, "brian 몫은 세션 판에 더하지 않는다"
    assert "%" not in finalize("T1", log, "codex")["message"]

def test_codex_limits_in_message(tmp):
    v = Fake(tmp); v.draft(A1); s = json.loads(SAMPLES.read_text(encoding="utf-8"))["40"]["줄"]
    log = v.write(v.tmp / "codex/sessions/2026/12/25/rollout-2026-12-25T19-00-48-T2.jsonl", s); os.environ["CODEX_THREAD_ID"] = "T2"
    t = kst("2026-12-25T19:15:00"); os.utime(v.draft_dir / f"{A1}.md", (t.timestamp(),) * 2); v.at("19:15:30", "2026-12-25"); record(A1)
    said = finalize("T2", log, "codex")["message"]; assert "5시간 42%" in said and "주간 6%" in said, said

def test_notes_for_omni_and_summary(tmp):
    v = Fake(tmp); v.draft(A1, "10:02:30"); log = v.session("omni"); v.at("10:03:01"); said = record(A1)
    assert "omni" in said and v.row(A1)[5] is None and v.row(A1)[13] == .0033 and v.row(A1)[7] == "nemotron-3.5-super-120b-a12b\nkimi-k3.1-pro", (said, v.row(A1))
    v = Fake(tempfile.mkdtemp(dir=tmp)); f = v.draft(A1, "10:04:00"); v.session("이어짐", "10:05:00", extra=[{"timestamp": "2026-12-20T10:03:00+09:00", "type": "system", "subtype": "compact_boundary"}]); v.at("10:05:01")
    assert "자동 요약 1번" in record(A1) and "자동 요약 1번" in head_read(f)["메모"]


def self_test():
    global openpyxl; import openpyxl
    global SHEET_PRICES; SHEET_PRICES = prices
    fixed = price_rows(json.loads(SAMPLES.read_text(encoding="utf-8"))["단가"])       # 셈 시험은 시트의 지금 단가가 바뀌어도 그대로여야 한다
    tests = [(n, f) for n, f in globals().items() if n.startswith("test_")]
    bad = 0
    for name, f in tests:
        with tempfile.TemporaryDirectory(prefix="qct-") as tmp:
            globals()["prices"] = lambda: fixed
            try: f(tmp); print("통과", name)
            except Exception as e:
                bad += 1; print("실패", name, "|", type(e).__name__, str(e)[:300])
                if "-v" in sys.argv: traceback.print_exc()
    print(f"자체 시험 {len(tests)}개, 실패 {bad}")
    return 1 if bad else 0


def main(argv):
    top = argparse.ArgumentParser(description="판의 시간, 토큰, 금액을 기록에서 세어 머리 칸과 작성log.xlsx에 적는다. 칸 규칙은 quality-cost-tracking 스킬.")
    cmd = top.add_subparsers(dest="cmd", required=True)
    r = cmd.add_parser("record", help="판 하나를 적는다. 판을 저장할 때마다 부른다")
    r.add_argument("draft", metavar="판", help="판 파일 경로나 이름")
    r.add_argument("--agent", metavar="ID", help="subagent가 쓴 판: 그 subagent의 ID(Codex는 이름)")
    r.add_argument("--by", choices=("세션", "Ji"), help="FINAL만: 문장을 손본 쪽")
    r.add_argument("--from", dest="since", metavar="HH:MM", help="이 판 일이 앞 지시부터 이어졌으면 그 지시의 시각")
    r.add_argument("--usage", metavar="파일", help="API로 받아 온 판: 돌려받은 사용량 JSON")
    cmd.add_parser("sync", help="시트에 아직 못 들어간 판을 넣는다(작성log 채워)")
    f = cmd.add_parser("finalize", help="turn 끝 hook만 부른다")
    for name in ("--client", "--session", "--transcript"): f.add_argument(name, required=name != "--transcript", default="")
    cmd.add_parser("self-test", help="자체 시험. -v를 붙이면 자세히"); top.add_argument("-v", action="store_true", help=argparse.SUPPRESS)
    a = top.parse_args(argv)
    try:
        if a.cmd == "self-test": return self_test()
        if a.cmd == "finalize": print(json.dumps(finalize(a.session, a.transcript, a.client), ensure_ascii=False)); return 0
        print(sync() if a.cmd == "sync" else record(a.draft, a.agent, a.by, a.since, a.usage)); return 0
    except Halt as e: print(f"멈춤: {e}"); return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
