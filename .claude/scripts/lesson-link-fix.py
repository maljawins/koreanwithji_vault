"""lesson-link-fix: vault 링크·이름 꼬임 조사와 고치기 (2026-12-15 처음, 2026-12-22 링크 점검 기획으로 키움, Ji 결정 1~4).

본질: "처음부터 지금 양식이었다면 이 글자가 이렇게 적혔을까?" 살아 있는 문서와 기록(_archive, worklog, conversation_log, brian/raw),
html·csv·json까지 본다. 01_raw는 열지 않는다(Hard Stop 3).
엔진 셋: scan()이 파일을 한 번 읽어 참조를 뽑고, CHECKS의 함수들이 Finding을 내고, apply()가 Edit 목록을 dry/diff/run 한다.
규칙은 정본에서 읽는다: 공통 핵심 link_check.py, 옛 이름 장부(옛 옮김표 포함), 판 이름 판정사례표_셈.DRAFT,
파일명 표와 폴더 그림 production_guide_v3 §5. 링크 글자는 하나: lc.dest(VS Code가 옮길 때 쓰는 글자와 같음, CLAUDE.md §5). agent는 link 명령이 낸 글자를 쓴다(Ji 2026-12-25).
쓰는 법(vault 맨 위에서): python -I .claude/scripts/lesson-link-fix.py [dry | diff | run 계획번호 백업.zip | move 옛 새 [이유] [--근거 marker] [--누가 X] | record 옛 새(지움은 -) 이유 [--종류 X] [--날짜 YYYY-MM-DD] [--근거 marker] [--누가 X] | ledger 줄파일 [dry|diff|run 계획번호 백업.zip] | where 이름 | detect(Stop hook) | self-test] [--root 경로]
  아무것도 안 주면 조사. move도 뒤에 dry/diff/run을 붙인다(예: move a.md b/a.md diff). run은 Ji가 diff를 보고 "응"한 뒤에만(SKILL 5단계).
"""
import os, re, sys, glob, json, datetime, difflib, hashlib, zipfile, tempfile, shutil, subprocess, fnmatch, importlib.util
from urllib.parse import unquote
from collections import defaultdict, namedtuple, Counter
sys.stdout.reconfigure(encoding="utf-8")          # python -I는 PYTHONIOENCODING을 무시한다
HERE = os.path.dirname(os.path.abspath(__file__))
def load(name, *path):
    try:
        spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, *path)); m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m); return m
    except Exception: return None
lc = load("link_check", "link_check.py")
SEM = load("sem", "..", "..", "02_product", "02_course_creation", "instructions", "05_self-improve", "261224_brian-memory_before_audit", "grilling", "판정사례표_셈.py")

# ---- 설정(표). 코드 본문에는 경로·이름 글자를 두지 않는다 ----
SCAN_EXT = (".md", ".html", ".csv", ".json")
GUIDE = lc.D + "/instructions/production_guide_v3.md"
LOG, WORKLOG = "01_inbox/conversation_log/conversation_log.md", "00_daily_worklog/*/*.md"
CATS = {"깨지거나 모양이 틀린 링크": 1, "앵커 깨짐": 1, "§N 글자": 1, "백틱 경로": 1, "새 모양 아님": 1, "줄 끝 CRLF": 1,
        "레슨 인덱스와 폴더": 1, "옛 이름 흔적": 1, "있으면 안 되는 대상": 1, "이름 규칙": 1,   # 1 = 0이 아니면 실패
        "후보: 장부에 없는 옛 이름": 0, "후보: 사람이 가름": 0, "후보: 맨글자 경로 대상 없음": 0}     # 0 = 보고만
TEMP = re.compile(r"(^|/)(~\$|\.~lock\.|\.#)|(\.tmp|\.swp|~)$")   # 프로그램이 열 때 만들고 닫을 때 지우는 잠금·임시 파일: Word·Excel·PowerPoint ~$, LibreOffice .~lock., emacs .#, vim .swp, 백업 ~, .tmp(Ji 2026-12-25)
LINK = lc.MDL     # 마크다운 링크 읽기는 link_check와 하나(lc.md_lines, lc.code_free)
WIKI = re.compile(r"!?\[\[(?!\s*\]\])([^\]\n|#]+)(#[^\]\n|]+)?(?:\|([^\]\n]+))?\]\]")      # [[이름#제목|글자]]: 새 모양 아님
HEAD = re.compile(r"^(#{1,6})[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$")
HREF = re.compile(r'(?:href|src)="([^"#][^"]*)"')
PLAIN = r"(?<![\w/.-])((?:%s)/[^\s`'\"<>()\[\]|,*{}]+\.[A-Za-z0-9]{1,5})"     # %s = 실제 맨 위 폴더
JI_QUOTE = re.compile(r'Ji (?:요청|답|원문)[^"]*"|원문\(Ji[^"]*"')            # 이 뒤 따옴표가 홀수면 Ji 원문 인용 안(Round 16)
JI_TEXT = [                    # 파일 전체가 Ji 글: 옛 이름은 두고 뒤에 " [= 지금 이름]"(장부 머리말의 Ji 인용 다리). (glob, 뺄 glob, 근거)
    ("_archive/*/_삭제할_문서/production_guide_v3_작업_prompt.md", "", "Ji가 저장한 prompt(worklog 261201 L295), brian raw에서 'Ji 원문'"),
    ("_archive/261201_대사_프로세스_update/ji_intention_설계_prompt.md", "", "같은 날 Ji가 준 prompt(worklog 261201 L119)")]
NO_EDIT = [("%s/raw/*" % "02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit", "*_agent*", "Brian 옛 메모리의 Ji 원문(세션별, 고치지 않음), Ji 2026-12-24")]   # 아무것도 고치지 않는 파일: 조사에서 빼고, 고치면 자체 확인이 막는다. (glob, 뺄 이름 glob, 근거)
MARKER = re.compile(r"<!-- (?:claude|codex)-turn:")
COMMENT = re.compile(r"<!--.*?-->", re.S)
DEAD = "{text}(지금 없는 파일: `{path}`{line})"                       # 기록에서 사라진 대상(Round 13 Q4)
DEAD_DIR = "{text}(지금 없는 폴더: `{path}`)"                         # 기록에서 사라진 폴더(Ji 2026-12-24 질문 5)
OPTS = {"dead": False}   # --dead: 기록의 없는 대상을 DEAD 글로 바꾸는 고침도 낸다. 이름이 바뀐 파일일 수 있어 장부 되채우기 뒤에만 켠다
REBOOT = "261205"   # 2026-12-05 폴더 Reboot. 이날까지의 기록(_archive/YYMMDD_, worklog, brian/raw) 속 이름은 vault 밖으로 나간 파일이라 "후보"에서 뺀다(Ji 2026-12-23, 6단계 질문 2)
PRE_REBOOT = re.compile(r"(?:_archive/(\d{6})_|00_daily_worklog/(\d{6})_log/|02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/raw/(\d{6}))")
def pre_reboot(f):
    m = PRE_REBOOT.match(f); d = m and next(g for g in m.groups() if g)
    return bool(d) and d <= REBOOT
KEPT = lc.KEPT   # Ji가 "둠"으로 정한 자리 표는 link_check.py에 있다(두 도구가 같은 표를 읽음)
OLD_TERMS = [(re.compile(r"\*\*Ji_edit\*\*"), "옛 꼬리표, 지금은 **_ji**(Round 14 Q3)")]
SHOW = 12        # 묶음마다 보일 자리 수
# Ji 파일(ji판, ji_edit판과 옛 이름). 2026-12-23 ji_edit_guard.py에서 옮김(Ji: guard는 없앰, Ji판 frontmatter 링크는 고칠 수 있어야 함)
JI_NAME = re.compile(r'(?:_draft_v[1-9]\d*_ji(?:_edit)?_\d{2}|_draft_ji_\d{2}'
                     r'|_ji_(?:edit(?:_v?\d+)?|session_\d+)|_draft_(?:ast|sol|opu|son|gpt)_chat_v[1-9]\d*)\.md$', re.I)

Ref = namedtuple("Ref", "f i kind text raw s e ws we")     # 파일, 행, 종류, 링크 글자, 적힌 대상, 대상 자리, 링크 전체 자리
Finding = namedtuple("Finding", "cat key where msg edit", defaults=(None,))  # edit = ("edit", 파일, 행, 시작, 끝, 옛 글, 새 글) 또는 None

def kept(c, f, ln): return f in c["kept_files"] or any(sc == "줄" and fnmatch.fnmatch(f, g) and t in ln for g, t, sc, *_ in KEPT)
def kept_name(f, name): return any(sc == "이름" and fnmatch.fnmatch(f, g) and t == name for g, t, sc, *_ in KEPT)
def no_edit(f): return any(fnmatch.fnmatch(f, g) and not (x and fnmatch.fnmatch(os.path.basename(f), x)) for g, x, _ in NO_EDIT)
def ji_text(f): return any(fnmatch.fnmatch(f, g) and not (x and fnmatch.fnmatch(os.path.basename(f), x)) for g, x, _ in JI_TEXT)
def ji_file(f): return bool(JI_NAME.search(os.path.basename(f)))
def body(t): return COMMENT.sub("", lc.FRONTMATTER.sub("", t.replace("\r\n", "\n"), count=1))
def body_line(f, lines, i, who, block=False):
    """who(f)인 파일의 본문 줄이면 True(frontmatter, 주석 줄은 뺀다. 여러 줄 주석의 가운데 줄도 주석: Ji 2026-12-24 "Ji판에서 고치면 안 되는 건 본문 내용뿐", Round 12 Q8)."""
    if not who(f): return False
    fm = next((k for k in range(1, len(lines)) if lines[k].rstrip("\r") == "---"), 0) if lines[0].rstrip("\r") == "---" else -1
    before = "\n".join(lines[max(fm + 1, 0):i - 1])
    return i > fm + 1 and "<!--" not in lines[i - 1] and "-->" not in lines[i - 1] and not (block and before.rfind("<!--") > before.rfind("-->"))
def ji_body_line(f, lines, i): return body_line(f, lines, i, ji_file, True)         # Ji 파일 본문은 고치지 않는다(Round 12 Q8)
def is_draft(f): return bool(re.match(lc.PROD + r"/[^/]+/[^/]+/draft/", f))
def line_body(f, lines, i): return body_line(f, lines, i, is_draft)              # 대사 본문: 링크 규칙 예외(CLAUDE.md §5)
def slug(h): return re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-")        # VS Code식 앵커(옛 모양)
def fm_vals(t, keep=lambda m: "[]()"):
    """frontmatter (키, 값) 목록. 값은 따옴표를 벗기고 링크를 keep(m)으로 바꿈. 기본은 링크 전체를 가림(링크 안만 바뀌었는지 볼 때)."""
    m = lc.FRONTMATTER.match(t.replace("\r\n", "\n"))
    return [(k, LINK.sub(keep, lc.yaml_scalar(v))) for k, v in re.findall(r"^(\s*-|[^:\n]+:)[ \t]*(.*)$", m.group(1), re.M)] if m else []
def fm_words_kept(a, b):
    """Ji 파일 frontmatter: 링크 안만 바뀌었거나(대상·글자), 링크 껍데기만 바뀌고 글자는 그대로다(글을 링크 글자 안으로 옮김, 2026-12-25)."""
    return fm_vals(a) == fm_vals(b) or fm_vals(a, lambda m: m.group(1)) == fm_vals(b, lambda m: m.group(1))
def tmpl_rx(t):
    """§5 파일명 틀 → 정규식."""
    rx = re.escape(os.path.basename(t))
    for k, v in TMPL: rx = re.sub(k, lambda _: v, rx)
    return re.compile("^" + rx + "$")
TMPL = [(r"vNtovN\\\+1", r"v\d+tov\d+"), (r"\\\[_\\\{n\\\}\\\]", r"(?:_\d+)?"), (r"\\\{L\\\}", r".+?"), (r"\\\{NN\\\}", r"\d{2}"),   # 틀 자리 → 정규식
        (r"\\\{N\\\}", r"\d+"), (r"\\\{YYMMDD\\\}", r"\d{6}"), (r"\\\{담당\\\}", r"[a-z_]+"), (r"\\\{[^}]+\\\}", r"[^_/]+")]
LINE_TAIL = re.compile(r":\d+(?:-\d+)?$")
def relink(path, src_dir, tail="", kind="link"):
    """링크 대상 글자: md 링크는 lc.dest(링크 쓰는 법 하나, Ji 2026-12-25), html href·src는 상대 경로 그대로."""
    return os.path.relpath(lc.full(path), lc.full(src_dir)).replace("\\", "/") + tail if kind == "href" else lc.dest(path, src_dir, tail)
def plain(text): return text.replace("`", "")     # 링크 이름: 백틱 없는 글자(Ji 2026-12-25, 링크 밖 백틱은 자유)
def edit(ref, new, whole=False): return ("edit", ref.f, ref.i, ref.ws if whole else ref.s, ref.we if whole else ref.e, None, new)

# ---- 엔진 1: 한 번 걷기 ----
SKIP = lc.NO_SEARCH + (".obsidian", ".trash")   # Obsidian 상태 파일과 휴지통은 Obsidian이 쓴다: 조사·감지 둘 다 안 본다(Ji 2026-12-24)
SEEN = {}   # 조사 때 읽은 글(전체 경로 → 글). run이 쓰기 직전에 디스크 글과 맞춰 본다(2026-12-25)
def scan():
    tops = "|".join(re.escape(x) for x in sorted(os.listdir(lc.ROOT)) if os.path.isdir(lc.full(x)) and not lc.under(x, SKIP))
    plain = re.compile(PLAIN % tops) if tops else None
    docs = []
    for f in lc.walk(SKIP, SCAN_EXT):
        txt = lc.read(f); lines = txt.split("\n"); SEEN[lc.full(f)] = txt
        masked = lc.md_lines(txt) if f.endswith(".md") else lines
        refs = []
        for i, (ln, mk) in enumerate(zip(lines, masked), 1):
            free = lc.code_free(mk)
            spans = []
            for m in (LINK.finditer(free) if f.endswith(".md") else ()):     # 자리는 가린 줄에서, 글자는 원래 줄에서
                refs.append(Ref(f, i, "link", lc.grp(ln, m, 1), lc.grp(ln, m, 2), m.start(2), m.end(2), m.start(), m.end())); spans.append(m.span())
            for m in (WIKI.finditer(free) if f.endswith(".md") else ()):
                refs.append(Ref(f, i, "wiki", m.group(3) or "", m.group(0), m.start(), m.end(), m.start(), m.end())); spans.append(m.span())
            for m in (HREF.finditer(ln) if f.endswith(".html") else ()):
                refs.append(Ref(f, i, "href", "", m.group(1), m.start(1), m.end(1), m.start(1), m.end(1))); spans.append(m.span())
            for m in (plain.finditer(ln) if plain else ()):
                if not any(a <= m.start() < b for a, b in spans): refs.append(Ref(f, i, "plain", "", m.group(1), m.start(1), m.end(1), m.start(1), m.end(1)))
        docs.append((f, lines, refs))
    return docs
def context():
    docs = scan()
    lessons = sorted({os.path.dirname(f) for f, _, _ in docs if f.startswith(lc.PROD + "/") and lc.is_lesson_index(f)})
    g = guide5(); kinds = sorted({k for t in (g[0] if g else []) for k in re.findall(r"\{L\}_([a-z]+)_", t)})   # §5 틀의 산출물 이름(draft 등)
    ids = sorted({m.group(1) for f, _, _ in docs if f.startswith(lc.PROD + "/") and kinds for m in [re.match(r"^(.+?)_(?:%s)_" % "|".join(kinds), os.path.basename(f))] if m})
    kf = {f for f, lines, _ in docs for g, t, sc, *_ in KEPT if sc == "파일" and fnmatch.fnmatch(f, g) and any(t in ln for ln in lines)}
    mv = lc.moves(); back = {n.split(" ")[0].rstrip("/") for _, n, _ in mv}   # 장부에서 다시 들어온 자리
    return dict(docs=docs, kept_files=kf, idx=lc.name_index(), olds=lc.old_names(), mv=mv, back=back, gone=lc.gone_paths(), lessons=lessons, ids=ids, guide=g)
def guide5():
    """production_guide_v3 §5: (파일명 표의 틀들, 담당 목록, 폴더 그림의 폴더 이름들). 못 읽으면 None."""
    if not os.path.exists(lc.full(GUIDE)): return None
    sec = re.search(r"^## 5\..*?(?=^## 6\.)", lc.read(GUIDE), re.S | re.M)
    if not sec: return None
    s = sec.group(0); tree = re.search(r"```(.*?)```", s, re.S)
    temps = re.findall(r"`([^`]*\{L\}[^`]*\.md)`", s)
    who = re.findall(r"`([a-z_]+)`\(", (re.search(r"^담당:.*$", s, re.M) or re.match("", "")).group(0))
    return temps, who, set(re.findall(r"([^\s│├└─]+)/", tree.group(1) if tree else ""))

# ---- 엔진 2: 검사 등록표 ----
def rt(r): return None if r.kind == "wiki" else (r.raw, "", "") if r.kind == "plain" else lc.target(r.f, r.raw)       # 참조의 (대상, 꼬리, 모양)
def each_line(c):
    """다리·KEPT 줄을 뺀 (파일, 줄 목록, 참조, 행, 줄)."""
    for f, lines, refs in c["docs"]:
        for i, ln in enumerate(lines, 1):
            if not (lc.is_bridge(f, ln) or lc.NAME_NOTE.search(ln) or kept(c, f, ln)): yield f, lines, refs, i, ln
def leftover(c, t):
    """장부의 옛 자리에 남은 사본(파일)이면 지금 자리. 폴더와 장부에서 다시 들어온 자리는 뺀다(예: 다시 만든 Hangul-6 draft/)."""
    if not t or not os.path.isfile(lc.full(t)) or t in c["back"]: return None
    n = lc.chain(t, c["olds"][0], c["mv"])
    return n if n and n != t and os.path.isfile(lc.full(n)) else None
def check_links(c):
    out = []
    for f, lines, refs in c["docs"]:
        for r in refs:
            t = r.kind != "plain" and not kept(c, f, lines[r.i - 1]) and rt(r)
            lo = t and t[2] != "abs" and leftover(c, t[0])
            if not t or os.path.exists(lc.full(t[0])) and t[2] != "abs" and not lo: continue
            if is_gone(c, t[0]): out.append(Finding("깨지거나 모양이 틀린 링크", t[0], f"{f}:{r.i}", "장부에서 지움")); continue     # 지운 대상은 짐작하지 않는다. 기록의 DEAD 글은 "있으면 안 되는 대상" 칸이 맡는다
            tgt, tail, kind = t; written = unquote(r.raw.strip("<>")); written = written[:-len(tail)] if tail and written.endswith(tail) else written
            new, how, _ = (lo, "남은 사본", None) if lo else (tgt, "절대경로", None) if os.path.exists(lc.full(tgt)) else lc.find_target(tgt, written, c["idx"], c["olds"], c["mv"], f)
            if new and not lo and leftover(c, new): new, how = leftover(c, new), how + "·남은 사본"
            fix = None
            if ji_body_line(f, lines, r.i): pass
            elif new: fix = edit(r, relink(new, os.path.dirname(f), ("/" if written.endswith("/") and os.path.isdir(lc.full(new)) and not tail else "") + tail, r.kind))     # 폴더 링크는 끝 /를 지킨다
            elif OPTS["dead"] and how == "없음" and lc.under(f, lc.RECORDS) and r.kind == "link" and not lc.under(tgt, lc.NO_SEARCH) and os.path.splitext(tgt)[1]:   # 폴더는 이름이 바뀌었을 수 있어 글로 바꾸지 않는다
                fix = edit(r, DEAD.format(text=r.text if r.text.strip("`") != os.path.basename(tgt) else "", path=tgt, line=f" {tail[1:]}행" if tail.startswith(":") else ""), True)
            out.append(Finding("깨지거나 모양이 틀린 링크", tgt, f"{f}:{r.i}", f"{how}{' → ' + new if new else ''}", fix))
    return out
def check_index(c):
    g = c["guide"]; dirs = lambda d: {x for x in os.listdir(lc.full(d)) if os.path.isdir(lc.full(d + "/" + x))}
    out = [Finding("레슨 인덱스와 폴더", "§5 폴더 그림", GUIDE, f"link_check LESSON_SUBS의 '{s}'가 §5 그림에 없음") for s in (lc.LESSON_SUBS if g else ()) if s not in g[2]]
    for d in c["lessons"]:
        idx = d + "/" + os.path.basename(d) + ".md"; subs = dirs(d); have = subs | {y for x in subs for y in dirs(d + "/" + x)}
        files = {f for f, _, _ in c["docs"] if any(f.startswith(d + "/" + s + "/") for s in lc.ROW_SUBS) and f.endswith(".md")}
        rows = {t[0].rstrip("/") for f, _, rs in c["docs"] if f == idx for r in rs if r.kind == "link" for t in [rt(r)] if t}
        tree = re.search(r"```(.*?)```", lc.read(idx), re.S); drawn = set(re.findall(r"([^\s│├└─]+)/", tree.group(1) if tree else ""))
        bad = [f"파일만: {x}" for x in sorted(files - rows)] + [f"폴더 줄 없음: {d}/{x}/" for x in sorted(subs - set(lc.ROW_SUBS)) if f"{d}/{x}" not in rows]
        bad += [f"행만: {x}" for x in sorted(rows) if x.startswith(d + "/") and not os.path.exists(lc.full(x))] + [f"그림에 없는 폴더: {x}/" for x in sorted(have - drawn)]
        bad += [f"§5에 없는 폴더: {x}/" for x in sorted(have - g[2])] if g else []
        out += [Finding("레슨 인덱스와 폴더", idx, idx, m) for m in bad]
    return out
def fenced(f, lines):
    """``` 울타리 안의 행 번호들."""
    inside, got = False, set()
    for i, ln in enumerate(lines, 1):
        if ln.lstrip().startswith("```"): inside = not inside; got.add(i)
        elif inside: got.add(i)
    return got
DEAD_IN, DEAD_AFTER = re.compile(r"\(지금 없는 (?:파일|절|폴더): `(?:\.\./)*$"), re.compile(r"\(지금 없는 (?:파일|절|폴더): `[^`]*`[^)]*\)")   # 절: 파일은 있고 제목이 사라짐(Ji 2026-12-24 5묶음 질문 1)
def trace_fix(c, f, ln, i, s, e, new, where, fence):
    """기록 속 옛 이름 글자(Ji 2026-12-24 8단계 3묶음): 링크로 바꾼다. 보이는 글자 = 지금 파일 이름, 대상 = 지금 자리.
    그날 어디서 일이 있었는지는 바꾸지 않고, 누르면 지금 파일이 열린다. 링크 글자 안은 이름만 바꾸고, 링크가 들지 않는 자리(md 밖, 주석, 코드 안)와
    지금 자리를 하나로 못 찾으면 글자만 바꾼다. "(지금 없는 파일: ...)" 글은 그 파일이 지금 있으면 링크 하나로 합친다."""
    path = new if "/" in new else (lambda cs: cs[0] if len(cs) == 1 else None)([x for x in c["idx"].get(new, []) if os.path.exists(lc.full(x))])
    if where == "링크 글자": return ("edit", f, i, s, e, None, os.path.basename(new.rstrip("/")) + "/" * new.endswith("/"))
    ok = f.endswith(".md") and where == "글자" and not fence and path and os.path.exists(lc.full(path))
    link = ok and f"[{os.path.basename(path.rstrip('/'))}]({relink(path, os.path.dirname(f))})"
    d = DEAD_IN.search(ln[:s])
    if link and d and ln.find(")", e) > 0: return ("edit", f, i, d.start(), ln.find(")", e) + 1, None, f"({link})")
    tick = ln[s - 1:s] == "`" and ln[e:e + 1] == "`"
    if not link or (ln[:s].count("`") % 2 == 1 and not tick): return ("edit", f, i, s, e, None, new)
    after = DEAD_AFTER.match(ln, e + tick)
    return ("edit", f, i, s - tick, after.end() if after else e + tick, None, link)
CHILD = re.compile(r"[^\s`'\"<>()\[\]|,;]*[^\s`'\"<>()\[\]|,;.:]")
def child_end(ln, e, base, now=None):
    """옛 폴더 이름 뒤 "/안 이름"의 끝. 지금 자리에 있는(now를 주면 장부 사슬로 지금 파일에 닿는) 가장 긴 이름까지(뒤에 조사가 붙으면 확장자에서 끊는다). 못 찾으면 e 그대로."""
    if not (ln[e:e + 1] == "/" and base and os.path.isdir(lc.full(base))): return e
    m = CHILD.match(ln, e + 1)
    if not m: return e + 1          # "옛 폴더/" 뒤에 이름이 없으면 끝 / 까지가 폴더 이름
    seg = ln[e + 1:m.end()]
    for k in range(len(seg), 0, -1):
        cand = seg[:k]
        if (k == len(seg) or re.search(r"\.[A-Za-z0-9]+$", cand) and not re.match(r"[A-Za-z0-9_./-]", seg[k])) and (os.path.exists(lc.full(base + "/" + cand)) or now and now(ln[:e] + "/" + cand)): return e + 1 + k
    return e
def check_traces(c):
    paths, names = c["olds"]
    nd = [o for o in paths if "/" in o] + [o for o in names if "." in o and o not in c["idx"]]
    pat = re.compile("|".join(re.escape(n) for n in sorted(nd, key=len, reverse=True)) or "(?!)"); out = []
    for f, lines, refs, i, ln in each_line(c):
        on = [r for r in refs if r.i == i and r.kind != "plain"]
        for m in pat.finditer(ln):
            pre, e = ln[:m.start()], m.end()
            e = child_end(ln, e, lc.chain(m.group(0), paths, c["mv"]), lambda p: alive(c, m.group(0) + p[len(ln[:m.end()]):]))     # 폴더째 옮긴 행의 안 파일 이름도 같은 규칙(Ji 2026-12-24)
            if any(r.s <= m.start() < r.e for r in on) or lc.is_bridge(f, ln, e): continue      # 대상 자리는 check_links 몫
            if re.search(r"[\w\\-]$|[\w-]/$", pre) and not re.search(r"(?:^|[^\w.])\.{1,2}/$", pre) or re.match(r"[\w/]" if e == m.end() else r"[A-Za-z0-9_./-]", ln[e:e + 1]): continue   # 더 긴 이름의 일부
            old = ln[m.start():e]; new = lc.chain(old.rstrip("/"), paths, c["mv"]) if "/" in old else lc.chain(old, names)
            if new and old.endswith("/"): new += "/"
            where = "주석" if "<!--" in pre else "링크 글자" if any(r.ws <= m.start() < r.s for r in on) else "글자"
            quoted = JI_QUOTE.search(pre) and pre.count('"') % 2 == 1 or ji_text(f); tk = int(ln[m.start() - 1:m.start()] == "`" and ln[e:e + 1] == "`")     # 백틱 안 이름이면 닫는 백틱 뒤에
            fix = None if not new or "{" in new or ji_body_line(f, lines, i) else ("edit", f, i, e + tk, e + tk, None, f" [= {new}]") if quoted else trace_fix(c, f, ln, i, m.start(), e, new, where, i in fenced(f, lines))
            out.append(Finding("옛 이름 흔적", old, f"{f}:{i}", f"{where} → {new or '지금 이름 모름'}", fix))
    return out
def check_unknown(c):
    pat = re.compile(r"(?<![\w-])((?:%s)_[^\s`'\"<>()\[\]|,/{}]+?\.md)" % "|".join(map(re.escape, c["ids"])) if c["ids"] else "(?!)")
    return [Finding("후보: 장부에 없는 옛 이름", m.group(1), f"{f}:{i}", "vault에도 장부에도 없음") for f, _, _, i, ln in each_line(c)
            for m in pat.finditer(ln) if m.group(1) not in c["idx"] and m.group(1) not in c["olds"][1] and not lc.is_bridge(f, ln, m.end()) and not lc.NAME_NOTE.search(ln) and not pre_reboot(f) and not kept_name(f, m.group(1))]
def check_gone(c):
    """장부에서 지움으로 적힌 대상을 가리키는 링크. 기록이면 Round 13 Q4 모양(DEAD 글)으로 바꾼다(Round 12 Q6: 어떤 링크도 지운 대상을 가리키지 않게)."""
    txt = lambda r, t: r.text if r.text.strip("`") != os.path.basename(t[0]) else ""
    dead = lambda f, r, t: None if not lc.under(f, lc.RECORDS) else (edit(r, DEAD.format(text=txt(r, t), path=t[0], line=""), True) if r.kind == "link"
                            else dead_plain(r, t[0], c) if r.kind == "plain" else None) if os.path.splitext(t[0])[1] else \
                           edit(r, DEAD_DIR.format(text=txt(r, t), path=t[0]), True) if r.kind == "link" else None     # 폴더는 링크만(맨글자 폴더 이름은 흔해서 둠)
    return [Finding("있으면 안 되는 대상", t[0], f"{f}:{r.i}", "장부에서 지움으로 적힌 대상을 가리킴", dead(f, r, t)) for f, lines, refs in c["docs"] for r in refs
            for t in [rt(r)] if t and is_gone(c, t[0]) and not lc.is_bridge(f, lines[r.i - 1]) and not lc.NAME_NOTE.search(lines[r.i - 1]) and not kept(c, f, lines[r.i - 1])
            and not DEAD_IN.search(lines[r.i - 1][:r.s])]      # 이미 DEAD 글 안의 경로, 장부 사슬로 지금 파일에 닿는 경로(지운 폴더 안이라도 그 전에 옮긴 것)는 뺀다
def is_gone(c, t): return any(t == g or t.startswith(g + "/") for g in c["gone"]) and not alive(c, t)
def dead_plain(r, t, c):
    """백틱이나 맨글자로 적은 지운 경로 → DEAD 글. 백틱으로 싸여 있으면 백틱까지 바꾼다."""
    ln = next(ls[r.i - 1] for f, ls, _ in c["docs"] if f == r.f)
    bt = int(r.s > 0 and ln[r.s - 1:r.s] == "`" and ln[r.e:r.e + 1] == "`")
    return ("edit", r.f, r.i, r.s - bt, r.e + bt, None, DEAD.format(text="", path=t, line=""))
def alive(c, t):
    n = lc.chain(t, c["olds"][0], c["mv"]); return bool(n and os.path.exists(lc.full(n)))
def check_names(c):
    out, g = [], c["guide"]
    bad = lambda m: out.append(Finding("이름 규칙", "이름 규칙", GUIDE, m)) if m not in {x.msg for x in out} else None
    if not (SEM and hasattr(SEM, "DRAFT")): bad("셈 DRAFT를 불러오지 못함"); return out
    if not g or not g[0] or not g[1]: bad("§5 파일명 표나 담당 줄을 읽지 못함"); g = ([], [], set())
    for t, w in ((t, w) for t in g[0] for w in g[1]):
        s = os.path.basename(t)
        for k, v in (("{L}", (c["ids"] or ["L"])[0]), ("{N}", "3"), ("{NN}", "01"), ("{담당}", w)): s = s.replace(k, v)
        if re.search(r"_draft_v\d+_%s_\d{2}\.md$" % w, s):
            if not SEM.DRAFT.match(s): bad(f"§5 표본 {s}: 셈 DRAFT가 못 알아봄")
            if (w in SEM.SESSION_TAGS) != ji_file(s): bad(f"§5 표본 {s}: Ji 파일 판별이 담당과 다름(담당 {w})")
    for f, _, _ in c["docs"]:
        b = os.path.basename(f)
        if not re.match(lc.PROD + r"/[^/]+/[^/]+/draft/[^/]+$", f) or any(tmpl_rx(t).match(b) for t in g[0] if "{N}" not in t): continue
        m = SEM.DRAFT.match(b)
        if not m and not ji_file(b): bad(f"{f}: Ji 파일 판별도 셈도 못 알아보는 draft 이름")
        elif m and (m.group("tag").lower() in SEM.SESSION_TAGS) != ji_file(b): bad(f"{f}: 셈 담당과 Ji 파일 판별이 다름")
        elif not m: out.append(Finding("후보: 사람이 가름", "셈이 못 세는 draft", f, "Ji 파일 판별은 알아보나 셈 DRAFT는 못 알아봄"))
        elif not SEM.LESSON_SEG.match(m.group("lesson")): out.append(Finding("후보: 사람이 가름", "셈 LESSON_SEG 밖 레슨", f, m.group("lesson")))
    return out
def check_candidates(c):
    out = [Finding("후보: 사람이 가름", "옛 뜻 용어", f"{f}:{i}", why) for f, _, _, i, ln in each_line(c) for rx, why in OLD_TERMS if rx.search(ln)]
    for f, lines, refs in c["docs"]:
        out += [Finding("후보: 사람이 가름", "행 참조가 파일보다 김", f"{f}:{r.i}", r.raw) for r in refs for t in [r.kind != "plain" and rt(r)]
                if t and t[1].startswith(":") and os.path.isfile(lc.full(t[0])) and int(t[1][1:]) > lc.read(t[0]).count("\n") + 1]
        v, h = re.search(r"_v(\d+)[_.]", os.path.basename(f)), re.search(r"\bv(\d+)\b", next((ln for ln in lines if ln.startswith("# ")), ""))
        if f.startswith(lc.PROD + "/") and v and h and h.group(1) != v.group(1): out.append(Finding("후보: 사람이 가름", "제목 판 번호가 이름과 다름", f, h.string.strip()[:80]))
    return out
def heads(c, t):
    """md 파일의 제목 글자(frontmatter, 코드 블록 뺌, 끝의 # 뺌). 앵커는 이 글자와 정확히 같아야 한다."""
    if t not in c.setdefault("heads", {}):
        txt = COMMENT.sub("", lc.FRONTMATTER.sub("", lc.read(t).replace("\r\n", "\n"), count=1))     # 주석 속 제목은 제목이 아니다
        c["heads"][t] = [m.group(2) for m in map(HEAD.match, re.sub(r"```.*?```", "", txt, flags=re.S).split("\n")) if m]
    return c["heads"][t]
def marks(c, t):
    """<a id="x"></a> 표식 → 바로 아래 제목 글자. 지금 규칙은 앵커 = 제목 글자(CLAUDE.md §5)라 표식을 가리킨 링크는 그 제목으로 잇는다."""
    if t not in c.setdefault("marks", {}):
        ls = lc.read(t).replace("\r\n", "\n").split("\n"); got = {}
        for i, ln in enumerate(ls):
            m = re.match(r'\s*<a\s+(?:id|name)="([^"]+)"\s*>\s*</a>\s*$', ln)
            nxt = next((x for x in ls[i + 1:i + 3] if x.strip()), "")
            if m and HEAD.match(nxt): got[m.group(1)] = HEAD.match(nxt).group(2)
        c["marks"][t] = got
    return c["marks"][t]
def check_anchor(c):
    out = []
    for f, lines, refs in c["docs"]:
        for r in refs:
            t = r.kind == "link" and rt(r)
            if not t or not t[1].startswith("#") or not t[0].endswith(".md") or not os.path.isfile(lc.full(t[0])) or kept(c, f, lines[r.i - 1]): continue
            a, hs = t[1][1:], heads(c, t[0])
            if a in hs and "#" not in a: continue
            hit = [marks(c, t[0])[a]] if a in marks(c, t[0]) else [h for h in hs if slug(h) == a.lower()]
            key = "표식 앵커" if a in marks(c, t[0]) else "VS Code식 앵커" if len(hit) == 1 else "제목에 # 있음(앵커로 못 검)" if "#" in a else t[0]
            fix = edit(r, relink(t[0], os.path.dirname(f), "#" + hit[0], r.kind)) if len(hit) == 1 and "#" not in hit[0] and not ji_body_line(f, lines, r.i) else None
            out.append(Finding("앵커 깨짐", key, f"{f}:{r.i}", f"#{a} → {'#' + hit[0] if len(hit) == 1 else '그런 제목 없음'}", fix))
    return out
FM_VAL = re.compile(r'^(\s*-\s+|[^\s:-][^:]*:\s*)(["\']?)(.*?)\2\s*$')     # frontmatter 한 줄: 머리(목록 표시나 키), 따옴표, 값
def check_shape(c):
    """새 모양 아님: 링크 글자가 lc.dest(한 글자)와 다름, [[ ]], href 감싸기. 대상이 없거나 앵커가 틀린 링크는 check_links·check_anchor 몫. 대사 본문은 예외."""
    out = []
    for f, lines, refs in c["docs"]:
        for r in refs:
            if r.kind == "href" and r.raw.startswith("<"): out.append(Finding("새 모양 아님", "href 감싸기", f"{f}:{r.i}", r.raw, edit(r, r.raw.strip("<>")))); continue     # html href·src는 감싸지 없이
            if r.kind not in ("link", "wiki") or line_body(f, lines, r.i) or kept(c, f, lines[r.i - 1]) or lc.is_moves(f) and lines[r.i - 1].lstrip().startswith("|"): continue     # 옛이름 칸이 든 행, 다리 폴더, 장부·옮김표 머리말도 링크 모양은 고친다(옛 이름은 자체 확인이 지킨다, Ji 2026-12-24·25). 장부 표 행은 덧붙이기만
            if r.kind == "wiki":
                name, sub = WIKI.match(r.raw).group(1).strip(), (WIKI.match(r.raw).group(2) or "")
                got = [p for p in c["idx"].get(name if os.path.splitext(name)[1] else name + ".md", []) if os.path.isfile(lc.full(p))]
                fix = None if len(got) != 1 or r.raw.startswith("!") or ji_body_line(f, lines, r.i) or sub and sub[1:] not in heads(c, got[0]) else edit(r, f"[{r.text or name}]({relink(got[0], os.path.dirname(f), sub)})", True)
                out.append(Finding("새 모양 아님", "[[ ]]" if fix else "[[ ]] 대상 없음·여럿·끼워넣기", f"{f}:{r.i}", r.raw, fix)); continue
            t = rt(r)
            if not t or t[2] == "abs" or not os.path.exists(lc.full(t[0])) or t[1].startswith("#") and t[0].endswith(".md") and t[1][1:] not in heads(c, t[0]): continue
            want = lc.dest(t[0], os.path.dirname(f), t[1])
            if (f, r.i, r.ws) in c.get("sec_fixed", ()): continue
            tick = r.kind == "link" and "`" in r.text                 # 링크 이름에 백틱: 이름에서 백틱만 뺀다(Ji 2026-12-25)
            if r.raw == want and not tick: continue
            inner, winner = unquote(r.raw.strip("<>")), unquote(want.strip("<>"))
            bad = ("% 인코딩" if re.search(r"%(?!23)[0-9A-Fa-f]{2}", r.raw) else "./ 붙음" if r.raw.strip("<").startswith("./")
                   else "감싸기 다름" if inner == winner else "경로 글자 다름") + (" · 이름 백틱" if tick else "") if r.raw != want else "링크 이름에 백틱"
            same = lc.target(f, want) == (t[0], t[1], "")          # 고친 글자가 같은 파일·제목을 가리키는지 바꾸기 전에 확인한다
            fix = None if ji_body_line(f, lines, r.i) or not same else edit(r, f"[{plain(r.text)}]({want})", True) if tick else edit(r, want)
            out.append(Finding("새 모양 아님", bad if same else bad + " · 같은 대상으로 못 풂", f"{f}:{r.i}", r.raw if r.raw != want else f"[{r.text}]", fix))
    return out
def check_form(c):
    """줄 끝 CRLF: md 줄 끝은 LF(2026-12-23). 고침은 LF로."""
    return [Finding("줄 끝 CRLF", "줄 끝 CRLF", f, f"{sum(ln.endswith(chr(13)) for ln in lines)}줄", ("crlf", f))
            for f, lines, _ in c["docs"] if f.endswith(".md") and any(ln.endswith("\r") for ln in lines)]
SEC_AFTER = re.compile(r"\s?§\s?(\d+(?:[-.]\d+)*)")
SEC_MORE = re.compile(r"(\s?(?:,|·|~|와|과|및|또는)\s?)§\s?(\d+(?:[-.]\d+)*)")    # 이어지는 절: 이음 글자, 번호
def sec_head(hs, sec):
    """절 번호 → 제목 글자. 그 번호 제목이 없으면(§6-5처럼 절 안 항목) 가장 가까운 위 번호 제목. (제목, 위 제목인가)"""
    k = sec
    while k:
        hit = [h for h in hs if re.match(r"(?:§\s?)?%s(?:\.|\s|\)|$)" % re.escape(k), h)]
        if len(hit) == 1: return hit[0], k != sec
        if hit: return None, False
        k = re.sub(r"[-.]?\d+$", "", k) if re.search(r"[-.]\d+$", k) else ""
    return None, False
def check_plain(c):
    """후보: 맨글자 경로 대상 없음. 링크 모양이 아닌 경로 글자(agent가 따라가는 글)의 대상이 지금 없다. 틀(YYMMDD 등)이나 안 만든 파일일 수 있어 사람이 가른다.
    링크는 check_links 몫, 장부·옮김표의 경로는 이름 기록이라 안 본다. 기록은 "기록 · "을 붙여 따로."""
    return [Finding("후보: 맨글자 경로 대상 없음", ("기록 · " if lc.under(f, lc.RECORDS) else "") + "맨글자 경로", f"{f}:{r.i}", r.raw[:80])
            for f, lines, refs in c["docs"] if not lc.is_moves(f) for r in refs if r.kind == "plain" and not os.path.exists(lc.full(r.raw.strip("<>")))]
def check_sections(c):
    """§N 글자: 링크 뒤에 글자로 붙은 "§N"을 그 절 앵커 링크 하나로(CLAUDE.md §5, Ji 2026-12-23). 절 안 항목(§6-5)은 가장 가까운 위 제목으로 잇고 글자는 그대로 둔다.
    여러 절이 이어지면(§1, §5 / §0~§6) 첫 절은 링크 글자에 붙이고 뒤 절은 [§M](<경로#제목>)으로 하나씩(Ji 2026-12-24). 하나라도 제목을 못 찾으면 줄째 둔다."""
    out = []
    for f, lines, refs in c["docs"]:
        if not f.endswith(".md") or lc.under(f, lc.BRIDGE_DIRS) or lc.is_moves(f): continue
        for r in refs:
            if r.kind != "link": continue
            ln = lines[r.i - 1]; mm = SEC_AFTER.match(ln, r.we); t = mm and rt(r)
            if not t or t[1] or "§" in r.text or not t[0].endswith(".md") or not os.path.isfile(lc.full(t[0])): continue
            if kept(c, f, ln) or line_body(f, lines, r.i) or ji_body_line(f, lines, r.i): continue
            hs, d = heads(c, t[0]), os.path.dirname(f); sec = mm.group(1); h, up = sec_head(hs, sec)
            more, end = [], mm.end()
            while (n := SEC_MORE.match(ln, end)): more.append((n.group(1), n.group(2), sec_head(hs, n.group(2))[0])); end = n.end()
            ok = h and all(x[2] for x in more)
            fix = ("edit", f, r.i, r.ws, end, None, f"[{plain(r.text)} §{sec}]({relink(t[0], d, '#' + h)})" + "".join(f"{j}[§{k}]({relink(t[0], d, '#' + g)})" for j, k, g in more)) if ok else None
            why = (f"여러 절 {len(more) + 1}개" if ok else "여러 절 중 제목 없는 것 있음") if more else f"위 제목 {h}" if up and h else "제목 하나" if h else "그 번호 제목 없음"
            out.append(Finding("§N 글자", t[0], f"{f}:{r.i}", f"§{sec} → {why}", fix))
            if fix: c.setdefault("sec_fixed", set()).add((f, r.i, r.ws))     # 이 링크는 §N 고침이 통째로 다시 쓴다(이름 백틱도 뺌): 모양 점검은 겹쳐 고치지 않는다
    return out
TICK = re.compile(r"`([^`\n]+)`")
TICK_PATH = re.compile(r"[^\s*{}<>#?|\\:~]+(?:\.[A-Za-z0-9]{1,5}|/)")
DOTS = re.compile(r"(?:\.\.?/)*\.\.?/?")          # `./`, `../`, `../../`만 든 백틱은 경로 표기 자체라 링크로 안 바꾼다(가리키는 파일이 없다, Ji 2026-12-23 Q2와 같은 종류, Ji 2026-12-24)
NO_LINK = re.compile(r"(?:^|/)(?:\.env[^/]*|cookies\.txt|[^/]+\.(?:key|pem|exe|dll|com|lock))$", re.I)     # 키 파일(Hard Stop 4)과 실행 파일은 링크로 열게 하지 않는다
TICK_TAIL = re.compile(r"(.+?)(?:\s*§(\d+(?:-\d+)*)|(\s*\(.*\)))")     # 꼬리 붙은 백틱 경로: `경로.md §3`, `경로.md(설명)`. 줄 번호(:NN)와 명령은 꼬리로 안 본다(9-3, Ji 2026-12-25)
VIDEO_NOTE = re.compile(r"^tech_.+_\d{6}\.md$")     # 영상 변환 노트(이름 규칙: _vault_setup/01_md_convert/tech_yt_md_guide.md "파일명 규칙"): 그 영상 속 파일 이야기라 vault 파일이 아니다
def check_backticks(c):
    """백틱 경로: 백틱 안에 경로 하나만 있고 그것이 지금 있는 파일·폴더면 링크로(CLAUDE.md §5 "파일을 가리킬 때는 항상 링크로").
    꼬리가 붙으면(`경로.md §3`, `경로.md(설명)`) 경로만 링크로: §N은 링크 글자에 붙이고 그 절 앵커로(제목이 없으면 보고만), 괄호 설명은 링크 뒤에 그대로(9-3, Ji 2026-12-25).
    보이는 글자 = 백틱째 그대로(지금도 맞는 글자라 바꾸지 않는다. 옛 이름을 고치는 3묶음과 다르다. 백틱을 벗기면 글자 속 _가 링크를 삼킬 수 있다), 대상 = 지금 자리. 경로는 맨 위 기준이나 문서 기준으로 있을 때만. 이름만 적은 백틱(`CLAUDE.md`)은 그 일반 개념일 수 있어 같은 폴더에 있을 때만 잇는다.
    울타리 코드, 주석, 링크 글자 안, 명령(빈칸 든 백틱), 키·실행 파일, 영상 변환 노트, 다리·장부, KEPT 줄, 이름 바꿈 줄, Ji판·대사 본문은 둔다."""
    out = []
    for f, lines, refs in c["docs"]:
        if not f.endswith(".md") or VIDEO_NOTE.match(os.path.basename(f)) or lc.under(f, lc.BRIDGE_DIRS) or lc.is_moves(f) or no_edit(f): continue
        fen = fenced(f, lines); d = os.path.dirname(f)
        for i, ln in enumerate(lines, 1):
            if i in fen or kept(c, f, ln) or lc.NAME_NOTE.search(ln) or line_body(f, lines, i) or ji_body_line(f, lines, i) or HEAD.match(ln): continue     # 제목 줄은 안 고친다(앵커)
            spans = [(r.ws, r.we) for r in refs if r.i == i and r.kind in ("link", "wiki")] + [x.span() for x in re.finditer(r"<!--.*?(?:-->|$)", ln)]
            for mm in TICK.finditer(ln):
                k, sec, par = mm.group(1), None, ""
                if not TICK_PATH.fullmatch(k) and (tl := TICK_TAIL.fullmatch(k)) and TICK_PATH.fullmatch(tl.group(1)): k, sec, par = tl.group(1), tl.group(2), tl.group(3) or ""
                if any(a <= mm.start() < b for a, b in spans) or not TICK_PATH.fullmatch(k) or DOTS.fullmatch(k) or NO_LINK.search(k.rstrip("/")) or DEAD_IN.search(ln[:mm.start() + 1]): continue
                path = next((b for b in (k.rstrip("/"), os.path.normpath(os.path.join(d, k)).replace("\\", "/").rstrip("/")) if b and b != "." and not b.startswith("..") and os.path.exists(lc.full(b))), None)
                if not path or lc.under(path, SKIP): continue
                dr = os.path.isdir(lc.full(path))
                h = sec and path.endswith(".md") and not dr and sec_head(heads(c, path), sec)[0]     # 절 꼬리: md 파일의 그 번호 제목이 있어야 앵커 링크로
                new = f"[{k} §{sec}]({relink(path, d, '#' + h)})" if h else None if sec else f"[{k}]({relink(path, d, '/' * dr)})" + par
                out.append(Finding("백틱 경로", path, f"{f}:{i}", f"`{mm.group(1)}`" + ("" if new else " → 그 번호 제목 없음"), new and ("edit", f, i, mm.start(), mm.end(), None, new)))
                if not new: continue
    return out
CHECKS = [check_links, check_anchor, check_sections, check_backticks, check_shape, check_form, check_plain, check_index, check_traces, check_gone, check_names, check_unknown, check_candidates]
def survey(): c = context(); return [fd for chk in CHECKS for fd in chk(c) if not no_edit(fd.where.rsplit(":", 1)[0])], c

# ---- 보고 ----
def git(*a):
    try: return subprocess.run(["git", "-C", lc.ROOT, *a], capture_output=True, text=True, encoding="utf-8").stdout.strip()
    except OSError: return ""
def entries(path):
    out, head, start, buf = [], None, 0, []
    for i, ln in enumerate(lc.read(path).split("\n"), 1):
        if ln.startswith("## "):
            if head: out.append((start, head, "\n".join(buf)))
            head, start, buf = ln[3:].strip(), i, []
        elif head: buf.append(ln)
    return out + ([(start, head, "\n".join(buf))] if head else [])
def explain(tgt, c):
    """깨진 대상의 맥락: 지금, 추정, 장부, archive 인덱스, git, log, worklog (SKILL 2단계 배우기의 출발점)."""
    now = [p for p in c["idx"].get(os.path.basename(tgt), []) if os.path.exists(lc.full(p))]
    new = lc.moved_to(tgt, c["mv"]); hist = git("log", "--all", "-1", "--format=%ad %s", "--date=short", "--", tgt)
    guess = "옮겨짐(장부)" if new else "지워졌거나 이름이 바뀜(같은 이름 없음)" if not now else "옮겨짐(_archive)" if any(p.startswith("_archive/") for p in now) else "옮겨짐(옛 경로에 git 기록 있음)" if hist else "경로를 잘못 씀"
    arch = next((p for p in now if p.startswith("_archive/")), None)
    if "logs" not in c:
        c["logs"] = ([(LOG, entries(LOG))] if os.path.exists(lc.full(LOG)) else [], [(lc.rel(p), entries(lc.rel(p))) for p in sorted(glob.glob(lc.full(WORKLOG)))])
    srcs, wl = c["logs"]
    hit = lambda ss: [f"{os.path.basename(n)}:L{s} {h}" for n, es in ss for s, h, b in es if os.path.basename(tgt) in h + b][-3:][::-1]
    yield f"지금: {', '.join(now[:3]) or '없음'}{f' 외 {len(now) - 3}' if len(now) > 3 else ''} / 추정: {guess}" + (f" / 장부: {new}" if new else "")
    if arch: yield f"archive 인덱스: _archive/{arch.split('/')[1]}/{arch.split('/')[1]}.md"
    yield f"git: {hist or '커밋 기록 없음'} / log: {' | '.join(hit(srcs)) or '없음'} / worklog: {' | '.join(hit(wl)) or '없음'}"
def report(fs, c):
    for cat in CATS:
        group = defaultdict(list)
        for fd in fs:
            if fd.cat == cat: group[fd.key].append(fd)
        print(f"[{cat}] {sum(map(len, group.values()))} (묶음 {len(group)})")
        for k, (key, items) in enumerate(sorted(group.items(), key=lambda x: -len(x[1])), 1):
            fixable = sum(1 for x in items if x.edit)
            print(f"  [{k}] {key}  ({len(items)}곳, 고칠 수 있음 {fixable})")
            if cat == "깨지거나 모양이 틀린 링크": [print("      " + ln) for ln in explain(key, c)]
            for x in items[:SHOW]: print(f"      {x.where}  {x.msg}")
            if len(items) > SHOW: print(f"      ... 외 {len(items) - SHOW}")
    n = {cat: sum(1 for fd in fs if fd.cat == cat) for cat in CATS}
    print("합계: " + ", ".join(f"{k} {v}" for k, v in n.items()) + f" / 고칠 수 있음 {sum(1 for fd in fs if fd.edit)}")
    return any(v for k, v in n.items() if CATS[k])

# ---- 엔진 3: 적용 ----
def eol(t): return ("\r\n" in t, bool(re.search(r"(?<!\r)\n", t)))
def rows(t): return [ln for ln in t.split("\n") if ln.lstrip().startswith("|")]
def live_olds():
    """장부에서 지금 자리가 있는 옛 이름(경로와 이름). 지운 대상은 갈 자리가 없어 다리가 아니다(DEAD 글이 맡는다)."""
    mv = lc.moves(); paths = lc.old_names()[0]; out = set()
    for o, n, _ in mv:
        if n.startswith("("): continue
        o = o.rstrip("/"); tail = (lc.chain(o, paths, mv) or n.split(" ")[0]).rstrip("/")
        if "{" in n or os.path.exists(lc.full(tail)): out |= {o, os.path.basename(o)}
    return out
def seen(t): return re.sub(r'\]\([^)]*\)|href="[^"]*"', "", t)          # 보이는 글자: 링크 대상은 뺀다
def olds_kept(f, a, b):
    """다리 줄(다리 폴더, 다리 줄)에 있던 살아 있는 옛 이름이 같은 줄에 그대로 남는다(Ji 2026-12-24). 줄 수가 바뀌면 줄끼리 못 맞춰 막는다."""
    if lc.is_moves(f): return True
    al, bl, names = a.split("\n"), b.split("\n"), None
    if len(al) != len(bl) and any(lc.is_bridge(f, x) for x in al): return False
    for x, y in zip(al, bl):
        if x == y or not lc.is_bridge(f, x): continue
        names = live_olds() if names is None else names
        cx = Counter({n: seen(x).count(n) for n in names if n in seen(x)})
        if not cx <= Counter({n: seen(y).count(n) for n in cx}): return False
    return True
INVARIANTS = [
    ("Ji 파일 본문이 같고 Ji 원문은 그대로다", lambda f, a, b: (not ji_file(f) or body(a) == body(b)) and (not no_edit(f) or a == b)),
    ("Ji 파일 frontmatter는 링크 말고 글자가 같다", lambda f, a, b: not ji_file(f) or fm_words_kept(a, b)),
    ("hook marker 수가 같다", lambda f, a, b: len(MARKER.findall(a)) == len(MARKER.findall(b))),
    ("줄 끝이 그대로이거나 LF로만 바뀐다", lambda f, a, b: eol(a) == eol(b) or not a or eol(b) == (False, True)),
    ("장부·옮김표의 표 행은 덧붙이기만", lambda f, a, b: not lc.is_moves(f) or rows(b)[:len(rows(a))] == rows(a)),
    ("다리 줄의 옛 이름이 그대로다", olds_kept),
    ("01_raw를 건드리지 않는다", lambda f, a, b: not lc.under(f, lc.NO_SEARCH)),
]
def render(ops):
    """op 목록 → (파일: (전, 후)), 옮기기 목록. 아래 줄부터, 같은 줄은 오른쪽부터 고치고, 겹치면 앞 것만.
    끝이 줄 길이를 넘으면(e = 줄 길이 + 1) 줄바꿈까지 지운다: 줄 하나를 통째로 지우는 고침(0, 줄 길이 + 1, "")."""
    texts, moved, last = {}, [(o[1], o[2]) for o in ops if o[0] == "move"], {}
    for op in sorted((o for o in ops if o[0] == "edit"), key=lambda o: (o[1], -o[2], -o[3])):
        _, f, i, s, e, _, new = op
        if e > last.get((f, i), e): continue      # 겹치는 고침은 오른쪽 것만
        last[(f, i)] = s; a = texts.setdefault(f, [lc.read(f)] * 2); lines = a[1].split("\n")
        if e > len(lines[i - 1]): lines[i - 1:i + 1] = [lines[i - 1][:s] + new + "".join(lines[i:i + 1])[e - len(lines[i - 1]) - 1:]]
        else: lines[i - 1] = lines[i - 1][:s] + new + lines[i - 1][e:]
        a[1] = "\n".join(lines)
    for o in (o for o in ops if o[0] in ("fm", "crlf")):
        a = texts.setdefault(o[1], [lc.read(o[1])] * 2)
        if o[0] == "crlf": a[1] = a[1].replace("\r\n", "\n")
        elif "---\n" + o[2] + "\n---" in a[1]: a[1] = a[1].replace("---\n" + o[2] + "\n---", "---\n" + o[3] + "\n---", 1)
    for _, f, row in (o for o in ops if o[0] == "append"):
        a = texts.setdefault(f, [lc.read(f)] * 2); nl = "\r\n" if "\r\n" in a[1] else "\n"; a[1] += ("" if a[1].endswith("\n") else nl) + row + nl
    return {f: tuple(v) for f, v in texts.items()}, moved
def broken(src, txt):
    """md 글 txt를 src 자리에 두었을 때 대상이 없는 링크 글자들(앵커는 check_anchor 몫)."""
    return [raw for _, ln, m in lc.md_links(txt) for raw in [lc.grp(ln, m, 2)] for t in [lc.target(src, raw)] if t and not os.path.exists(lc.full(t[0]))]
def targets(src, txt):
    """md 글 txt 속 링크가 가리키는 (파일, 꼬리) 목록, 정렬. 모양만 고치는 묶음은 고치기 전후가 같아야 한다."""
    return sorted(t[:2] for _, ln, m in lc.md_links(txt) for t in [lc.target(src, lc.grp(ln, m, 2))] if t)
def plan_id(ops): return hashlib.sha256(json.dumps(sorted(map(list, ops)), ensure_ascii=False).encode()).hexdigest()[:10]
def apply(ops, mode, pid=None, zpath=None):
    ops = sorted(set(ops)); texts, moved = render(ops); k = plan_id(ops)
    if mode == "dry":
        for f, (a, b) in texts.items(): print(f"  {f}: {sum(1 for x, y in zip(a.split(chr(10)), b.split(chr(10))) if x != y)}줄")
        for a, b in moved: print(f"  옮김: {a} → {b}")
    elif mode == "diff":
        for f, (a, b) in texts.items():
            if len(b.split("\n")) < len(a.split("\n")):      # 줄을 지운 파일은 difflib로 보인다
                for g in difflib.SequenceMatcher(None, a.split("\n"), b.split("\n"), autojunk=False).get_opcodes():
                    if g[0] != "equal": print(f"{f}:{g[1] + 1}" + "".join(f"\n  - {x.rstrip()}" for x in a.split("\n")[g[1]:g[2]]) + "".join(f"\n  + {y.rstrip()}" for y in b.split("\n")[g[3]:g[4]]))
                continue
            for i, (x, y) in enumerate(zip(a.split("\n"), b.split("\n")), 1):
                if x != y: print(f"{f}:{i}\n  - {x.rstrip()}\n  + {y.rstrip()}")
            if len(b.split("\n")) > len(a.split("\n")): print(f"{f}: 덧붙임\n  + " + "\n  + ".join(b.split("\n")[len(a.split("\n")):]).rstrip())
        for a, b in moved: print(f"옮김: {a} → {b}")
    n = Counter(o[0] for o in ops)
    print(f"계획 번호 {k}: 파일 {len(texts)}개, 고침 {n['edit']}, frontmatter {n['fm']}, 줄 끝 {n['crlf']}, 옮김 {len(moved)}, 덧붙임 {n['append']}")
    if mode != "run": return True
    if pid != k: print(f"멈춤: 계획 번호가 다르다({pid} ≠ {k}). diff를 다시 보고 Ji 확인을 받는다."); return False
    moved_on = [f for f, (a, _) in texts.items() if lc.read(f) != a or SEEN.get(lc.full(f), a) != a]     # 조사·diff 뒤 다른 세션이 고친 파일
    if moved_on: print("멈춤: 조사 뒤 파일이 바뀜. 아무것도 쓰지 않았다. 조사부터 다시 한다.\n  " + "\n  ".join(moved_on[:10])); return False
    before = {f: len(broken(f, a)) for f, (a, _) in texts.items() if f.endswith(".md")}     # 고친 뒤 깨진 링크가 늘면 되돌린다(2026-12-25)
    with zipfile.ZipFile(zpath, "w") as z:
        for f in set(texts) | {a for a, _ in moved}: z.write(lc.full(f), f)
    print(f"백업: {zpath}")
    try:
        for f, (_, b) in texts.items(): open(lc.full(f), "w", encoding="utf-8", newline="").write(b)
        for a, b in moved: os.makedirs(os.path.dirname(lc.full(b)), exist_ok=True); shutil.move(lc.full(a), lc.full(b))
        fails = [f"{f}: {name}" for f, (a, _) in texts.items() for name, ok in INVARIANTS
                 if not ok(f, a, lc.read(next((n + f[len(o):] for o, n in moved if f == o or f.startswith(o + "/")), f)))]
        nf = lambda f: next((n + f[len(o):] for o, n in moved if f == o or f.startswith(o + "/")), f)
        fails += [f"{f}: 고친 뒤 깨진 링크가 늘어남 {broken(nf(f), lc.read(nf(f)))[:3]}" for f, k0 in before.items() if len(broken(nf(f), lc.read(nf(f)))) > k0]
        if OPTS.get("same_targets"): fails += [f"{f}: 모양만 고치는데 가리키는 곳이 바뀜" for f, (a, _) in texts.items() if f.endswith(".md") and targets(f, a) != targets(nf(f), lc.read(nf(f)))]   # 폴더째 옮겼으면 안의 파일도 새 자리에서 읽는다 + [f"{a}: 옮긴 파일이 없음" for a, b in moved if not os.path.exists(lc.full(b))]
    except Exception as e: fails = [f"적용 중 오류: {e}"]
    if fails:
        for a, b in moved:
            if os.path.exists(lc.full(b)) and not os.path.exists(lc.full(a)): shutil.move(lc.full(b), lc.full(a))
        for f, (a, _) in texts.items(): open(lc.full(f), "w", encoding="utf-8", newline="").write(a)
        print("되돌림. 자체 확인 실패:\n  " + "\n  ".join(fails)); return False
    SEEN.update({lc.full(nf(f)): lc.read(nf(f)) for f in texts})     # 도구가 쓴 글이 다음 run의 기준이다
    print(f"적용함. 자체 확인 {len(INVARIANTS)}가지 통과.")
    return True
def move_ops(old, new, note, c, ref="기록 없음", who="기록 없음"):
    """move: 옮기기, 장부 한 줄(날짜|옛|새|옮김|이유|근거|누가), 참조를 '해석해서 다시 상대경로로'(옮긴 파일 안 링크는 옛 위치로 해석)."""
    mp = lambda p: new + p[len(old):] if p == old or p.startswith(old + "/") else p
    row = f"| {datetime.date.today().isoformat()} | {old}{'/' if os.path.isdir(lc.full(old)) else ''} | {new} | 옮김 | {note} | {ref} | {who} |"
    ops = [("move", old, new), ("append", lc.LEDGER, row)]
    for f, lines, refs in c["docs"]:
        for r in refs:
            t = rt(r)
            if not t or lc.is_moves(f) and (r.kind == "plain" or lines[r.i - 1].lstrip().startswith("|")) or (r.kind == "plain" and (lc.is_bridge(f, lines[r.i - 1]) or lc.NAME_NOTE.search(lines[r.i - 1]))): continue     # 장부·옮김표: 표 행과 맨글자는 두고, 머리말 링크는 고친다(2026-12-26)
            nt, nf = mp(t[0]), mp(f)
            if (nt, nf) == (t[0], f) or not os.path.exists(lc.full(t[0])): continue     # 옮기기 전에 그 자리에 없던 파일(먼저 떠난 파일)의 경로는 바꾸지 않는다(Ji 2026-12-24 옛자료 총점검)
            nl = nt if r.kind == "plain" else relink(nt, os.path.dirname(nf), t[1], r.kind)     # nl: 이름 new(옮길 자리)를 덮지 않게
            if nl.strip("<>") != unquote(r.raw.strip("<>")): ops.append(edit(r, nl))     # 상대 경로가 그대로면 둔다(모양 바꾸기는 조사 몫)
    return ops

def where(q):
    """옛 이름(경로나 파일 이름) → 장부(옛 옮김표 포함)를 따라간 지금 자리. 지금 이름을 주면 예전 이름들."""
    mv, (paths, names) = lc.moves(), lc.old_names(); q = q.replace("\\", "/").rstrip("/"); hit = 0
    for old, new, why in mv:
        if q in (old.rstrip("/"), os.path.basename(old.rstrip("/"))):
            end = lc.chain(old.rstrip("/"), paths, mv) or new; hit += 1
            print(f"{old} → {new}  ({why})" + (f"\n  지금: {end} ({'있음' if os.path.exists(lc.full(end)) else '없음'})" if end != new.split(" ")[0].rstrip("/") else ""))
    end = lambda o: (lc.chain(o, paths, mv) or "").rstrip("/")
    past = [o for o in paths if not hit and (end(o) == q or ("/" not in q and os.path.basename(end(o)) == q))]
    if past: hit += 1; print("예전 이름: " + ", ".join(past))
    if not hit: print(f"장부에 없음: {q}")
    return bool(hit)

def was_dir(p):
    """p가 폴더인가: 지금 있으면 디스크로, 지운 뒤면 turn 끝 감지의 직전 목록으로, 그래도 모르면 확장자가 있으면 파일. 모르면 None."""
    if os.path.exists(lc.full(p)): return os.path.isdir(lc.full(p))
    try: snap = json.load(open(snap_file(), encoding="utf-8"))
    except (OSError, ValueError): snap = []
    return True if any(x.startswith(p + "/") for x in snap) else False if p in snap or re.search(r"\.[A-Za-z0-9]{1,5}$", p) else None
def record_ops(old, new, why, kind="옮김", ref="기록 없음", who="기록 없음", date=None):
    """record: 이미 옮기거나 지운 것을 장부에 한 줄로. 지움은 새 자리 "-" → "(삭제)". 경로는 vault 맨 위에서, 폴더는 끝에 /(도구가 정함, 끝에 /를 주면 폴더).
    쓰기 전에 그 줄을 장부 읽기(lc.ledger_row)로 다시 읽어, 옛 경로가 그대로 읽히지 않으면 쓰지 않는다(2026-12-25 354행)."""
    new = "(삭제)" if kind == "지움" or new == "-" else new; kind = "지움" if new == "(삭제)" else kind
    d = True if old.endswith("/") else was_dir(old.rstrip("/")) if new == "(삭제)" else os.path.isdir(lc.full(new.rstrip("/")))
    old, new = old.rstrip("/"), new if new == "(삭제)" else new.rstrip("/") + ("/" if d else "")
    if d is None: print(f"멈춤: {old}가 파일인지 폴더인지 모른다. 폴더면 끝에 /를 붙여 다시 준다."); return []
    row = f"| {date or datetime.date.today().isoformat()} | {old}{'/' if d else ''} | {new} | {kind} | {why} | {ref} | {who} |"
    back = lc.ledger_row(row)
    if not back or back[0].rstrip("/") != old or back[1] != new: print(f"멈춤: 장부 읽기가 이 줄을 다시 못 읽는다: {row}"); return []
    return [("append", lc.LEDGER, row)]

def link_line(doc, spec):
    """link: 링크 쓰는 법 하나(Ji 2026-12-25). doc(쓸 문서, Ji와의 대화는 ".")에서 spec(vault 맨 위에서 본 대상[#제목 글자])을 가리키는 링크 글자.
    이름은 파일 이름(폴더는 끝에 /), 제목이 번호로 시작하면 뒤에 §번호. 대상이나 제목이 없으면 (None, 이유)."""
    path, _, head = spec.replace("\\", "/").partition("#"); path = path.rstrip("/")
    if not os.path.exists(lc.full(path)): return None, f"대상 없음: {path}"
    if head and (not path.endswith(".md") or head not in heads({}, path)): return None, f"제목 없음: {path}#{head}"     # 앵커 점검(check_anchor)과 같은 제목 읽기
    sec = re.match(r"(\d+(?:-\d+)*)\.", head) if head else None
    name = os.path.basename(path) + ("/" if os.path.isdir(lc.full(path)) else "") + (f" §{sec.group(1)}" if sec else "")
    return f"[{name}]({lc.dest(path, '' if doc == '.' else os.path.dirname(doc), '#' + head if head else '')})", None

# ---- turn 끝 감지: 장부 없이 사라진 파일 (link-fix-system_261223 ③) ----
SNAP_SKIP = SKIP
def snap_file():
    return OPTS.get("snap") or os.path.join(tempfile.gettempdir(), "koreanwithji-hooks", hashlib.sha256(os.path.normcase(os.path.abspath(lc.ROOT)).encode()).hexdigest()[:16], "files.json")   # Claude·Codex가 같은 목록을 쓴다
def detect(event):
    """Stop마다: 직전 목록과 비교해 사라진 파일 가운데 장부(옛 옮김표 포함)에 없는 것. 새로 생긴 파일은 짝 찾기에만 쓴다.
    처음엔 목록만 저장. stop_hook_active면 저장도 안 함(다음 turn에 잡힘). 돌려주는 것: Stop hook block 이유 글 또는 None."""
    if event.get("stop_hook_active"): return None
    now = {f for f in lc.walk(SNAP_SKIP, None) if "__pycache__" not in f and not TEMP.search(f)}
    sp = snap_file(); prev = None
    try: prev = set(json.load(open(sp, encoding="utf-8")))
    except (OSError, ValueError): pass
    os.makedirs(os.path.dirname(sp), exist_ok=True); open(sp + ".tmp", "w", encoding="utf-8").write(json.dumps(sorted(now), ensure_ascii=False)); os.replace(sp + ".tmp", sp)
    if prev is None: return None
    mv, gone = lc.moves(), lc.gone_paths()
    lost = sorted(f for f in prev - now if not lc.moved_to(f, mv) and not any(f == g or f.startswith(g + "/") for g in gone))
    if not lost: return None
    new, lost_set, groups = sorted(now - prev), set(lost), {}
    for f in lost:                                   # 안의 파일이 다 사라진 가장 위 폴더로 묶는다
        top, d = f, os.path.dirname(f)
        while d and all(x in lost_set for x in prev if x.startswith(d + "/")): top, d = d + "/", os.path.dirname(d)
        groups.setdefault(top, []).append(f)
    groups = {(k if len(v) > 1 or not k.endswith("/") else v[0]): v for k, v in groups.items()}   # 파일 하나면 폴더 말고 파일로
    lines = []
    for key, fs in groups.items():
        if key.endswith("/"):
            roots = Counter(n[:-len(f[len(key):]) - 1] for f in fs for n in new if n.endswith("/" + f[len(key):]))
            pair = roots.most_common(1)[0][0] + "/" if roots else None; what = f"{key} (파일 {len(fs)}개)"
        else:
            same = [n for n in new if os.path.basename(n) == os.path.basename(key)]
            stem, ext = os.path.splitext(os.path.basename(key)); cand = {os.path.splitext(os.path.basename(n))[0]: n for n in new if n.endswith(ext)}
            close = difflib.get_close_matches(stem, list(cand), 1, 0.6)      # 확장자가 같은 파일끼리, 확장자 뺀 이름으로
            pair = same[0] if same else cand[close[0]] if close else None; what = key
        lines.append(f"- {what} → " + (f"짝 후보 {pair}" if pair else "짝 없음(지워졌나?)"))
    more = f"\n- ... 외 {len(lines) - 8}" if len(lines) > 8 else ""
    return ("이름 장부 점검(turn 끝 감지): 장부에 줄 없이 사라진 파일이 있다.\n" + "\n".join(lines[:8]) + more + "\n"
            "이 turn에 네가 옮기거나 지웠으면 그 이유로 장부에 적는다: python -I .claude/scripts/lesson-link-fix.py record 옛 새 이유 --근거 <이 turn marker> --누가 <메인 세션|Codex> "
            "(지웠으면 새 자리에 -). 아니면 Ji에게 짝마다 한 줄로 묻는다: \"A가 B로 옮겨졌나요? 이유는?\"(짝 없으면 \"A를 지웠나요? 이유는?\") "
            "Ji 답을 받으면 같은 명령으로 --누가 Ji 로 적는다. 그 뒤 lesson-link-fix 조사로 깨진 링크를 본다.")

# ---- self-test: §3 경우마다 표본 vault 하나 ----
G5 = "## 5. 판\n| draft | `{L}_draft_v{N}_{담당}_{NN}.md` |\n담당: `dwight`(D), `ji`(J).\n```\n├─ draft/\n```\n## 6. x\n"
MV = "| 옛 경로 | 새 경로 | 옮긴 쪽 |\n|---|---|---|\n| c/old1.md | c/old2.md | t |\n| c/old2.md | c/y.md | t |\n| c/gone.md | (삭제 예정) | t |\n| p/n.md | q/n.md | t |\n| q/ | r/ | t |\n"
LED = "| 날짜 | 옛 경로 | 새 경로 | 종류 | 이유 | 근거 | 누가 |\n|---|---|---|---|---|---|---|\n| 2026-12-23 | c/l1.md | c/l2.md | 옮김 | t | x | Ji |\n| 2026-12-23 | c/l2.md | c/y.md | 옮김 | t | x | Ji |\n"
BASE = {"c/y.md": "a\nb\nc\n", "r/n.md": "", "_archive/m/옮김표.md": MV, "c/gone.md": "x", "_vault_setup/이름_장부.md": LED}
H = "# 제목 하나\n## 5. 문서 작성 원칙 (Single Source of Truth)\n"
DRAFT_F = "02_product/02_course_creation/production/L/1/draft/L_draft_v1_dwight_01.md"
JI_DIR = "02_product/02_course_creation/production/L/1/draft/"; JI_F = JI_DIR + "L_draft_v2_ji_01.md"
FIXTURES = [  # (§3 번호, 더할 파일, 기대 {칸: 수}, 고친 뒤 0이어야 할 칸[, 고친 뒤 파일 글자])
    (1, {"a/b/x.md": "[t](../../../c/y.md)"}, {"깨지거나 모양이 틀린 링크": 1}, ["깨지거나 모양이 틀린 링크"], {"a/b/x.md": "[t](../../c/y.md)"}),
    (1.1, {"a/b/x.md": "[t](../../../c/h.md#제목%20하나)", "c/h.md": H}, {"깨지거나 모양이 틀린 링크": 1}, ["깨지거나 모양이 틀린 링크"], {"a/b/x.md": "[t](<../../c/h.md#제목 하나>)"}),
    (30, {"c/h.md": H, "a/x.md": "[a](<../c/h.md#제목 하나>) [b](<../c/h.md#없는 제목>)"}, {"앵커 깨짐": 1, "새 모양 아님": 0}, []),
    (30.1, {"c/h.md": H, "a/x.md": "[c](../c/h.md#5-문서-작성-원칙-single-source-of-truth)"}, {"앵커 깨짐": 1}, ["앵커 깨짐", "새 모양 아님"],
     {"a/x.md": "[c](<../c/h.md#5. 문서 작성 원칙 (Single Source of Truth)>)"}),
    (31, {"a/x.md": "[x](../c/y.md) [s](<../c/y.md>) [h](https://e.com/a%20b)"}, {"새 모양 아님": 1}, ["새 모양 아님"], {"a/x.md": "[x](../c/y.md) [s](../c/y.md) [h](https://e.com/a%20b)"}),   # 한 글자(lc.dest)와 다른 것만: 공백 없는 경로를 감싼 [s]
    (31.3, {"c/y.md": "", "a/x.md": "[`../c/y.md`](<../c/y.md>)를 따른다 [`../c/`](<../c/>)에 두고 (`~/z/`)"}, {"새 모양 아님": 2}, ["새 모양 아님"], {"a/x.md": "[../c/y.md](../c/y.md)를 따른다 [../c/](../c/)에 두고 (`~/z/`)"}),   # 한 줄에 백틱 글자 링크가 둘이어도 링크로 본다
    (31.4, {"c/y.md": "", "c/d/e.md": "", "a/z.md": "", ".env": "", "a/x.md": "`c/y.md` 와 `../c/d/` 와 `z.md` 와 `e.md`\n`run c/y.md` `c/no.md` `.env` [`c/y.md`](../c/y.md) <!-- `c/y.md` -->\n```\n`c/y.md`\n```\n"}, {"백틱 경로": 3}, ["백틱 경로"],
     {"a/x.md": "[c/y.md](../c/y.md) 와 [../c/d/](../c/d/) 와 [z.md](z.md) 와 `e.md`\n`run c/y.md` `c/no.md` `.env` [c/y.md](../c/y.md) <!-- `c/y.md` -->\n```\n`c/y.md`\n```\n"}),   # 백틱 경로는 지금 파일 링크로, 명령·없는 파일·키 파일·링크 글자·주석·코드는 둠
    (32.2, {"a/h.md": "## 4. 라우팅: 무엇\n", "a/x.md": "[h](<h.md#4. 라우팅: 무엇>)\n[v](h.md#4-라우팅-무엇)\n[o](<./h.md#4. 라우팅: 무엇>)\n[t](h.md:12)\n"}, {"새 모양 아님": 1, "앵커 깨짐": 1}, ["새 모양 아님", "앵커 깨짐"],
     {"a/x.md": "[h](<h.md#4. 라우팅: 무엇>)\n[v](<h.md#4. 라우팅: 무엇>)\n[o](<h.md#4. 라우팅: 무엇>)\n[t](h.md:12)\n"}),   # ./는 뺀다(VS Code는 원래 없으면 안 붙임), 제목에 공백이 있으면 감쌈, 줄 꼬리 :NN은 둠
    (32.3, {"c/h.md": "## 5. 원칙\n", "a/x.md": "[`y.md`](../c/y.md)는 글 [`h.md`](../c/h.md) §5\n"}, {"§N 글자": 1}, ["§N 글자"],
     {"a/x.md": "[y.md](../c/y.md)는 글 [h.md §5](<../c/h.md#5. 원칙>)\n"}),   # 링크 글자는 원래 줄에서 읽는다(백틱을 가린 글을 쓰면 가운데 글이 지워진다, 2026-12-24 04_marketing 47행)
    (32.4, {"a/d/h.md": "## 1. 증거: 바꾼 문장\n", "a/x.md": "[h](<d/h.md#1. 증거: 바꾼 문장>) [= [h](d/h.md)]\n`[[ ]]` 와 [[ ]] 글\n", "a/d/h_한.md": ""}, {"새 모양 아님": 0, "깨지거나 모양이 틀린 링크": 0}, []),   # "[= [x](y)]"는 안쪽만 링크, 속 빈 [[ ]]는 링크 아님
    (32.6, {"a/x.md": "", "a/b/x.md": "`./` 와 `../` 와 `../../` 와 `../x.md`\n"}, {"백틱 경로": 1}, ["백틱 경로"],
     {"a/b/x.md": "`./` 와 `../` 와 `../../` 와 [../x.md](../x.md)\n"}),   # 점만 든 경로는 표기라 백틱 그대로
    (32.9, {"c/y.md": "# 1. 처음\n## 3. 셋째\n", "c/z.md": "", "a/x.md": "`c/y.md §3` 와 `c/z.md(설명 \"따옴\")` 와 `c/y.md:12` 와 `run c/y.md §3`\n"}, {"백틱 경로": 2}, ["백틱 경로"],
     {"a/x.md": "[c/y.md §3](<../c/y.md#3. 셋째>) 와 [c/z.md](../c/z.md)(설명 \"따옴\") 와 `c/y.md:12` 와 `run c/y.md §3`\n"}),   # 꼬리 붙은 백틱 경로(§N, 괄호 설명)도 링크로, 꼬리는 링크 글자·뒤에 그대로. 줄 번호 인용·명령은 둠(9-3, Ji 2026-12-25)
    (32.91, {"c/y.md": "# 1. 처음\n", "a/x.md": "`c/y.md §9`\n"}, {"백틱 경로": 1}, []),   # 그 번호 제목이 없는 절 꼬리는 고치지 않고 보고만
    (32.5, {"c/d/x.md": "", "_vault_setup/이름_장부.md": LED + "| 2026-12-23 | c/old/ | c/d/ | 옮김 | t | x | Ji |\n", "a/x.md": "[d](../c/old/)\n"}, {"깨지거나 모양이 틀린 링크": 1}, ["깨지거나 모양이 틀린 링크"],
     {"a/x.md": "[d](../c/d/)\n"}),   # 폴더 링크를 고칠 때 끝 /를 지킨다
    (31.1, {"c/sp ace.md": "", "a/x.md": "[p](../c/sp%20ace.md)"}, {"새 모양 아님": 1}, ["새 모양 아님"], {"a/x.md": "[p](<../c/sp ace.md>)"}),
    (30.3, {"c/h.md": "## 5. 원칙\n## 6. 작업\n### 7-1. 하위\n", "a/x.md": "[h](../c/h.md) §5 끝\n[h](../c/h.md)§6-2 끝\n[h](../c/h.md) §7-1, §5과 §6-3 끝\n[h](../c/h.md) §9\n[h](<../c/h.md#5. 원칙>) §5\n[h](../c/h.md) §5·§9\n"}, {"§N 글자": 5}, [], {"a/x.md": "[h §5](<../c/h.md#5. 원칙>) 끝\n[h §6-2](<../c/h.md#6. 작업>) 끝\n[h §7-1](<../c/h.md#7-1. 하위>), [§5](<../c/h.md#5. 원칙>)과 [§6-3](<../c/h.md#6. 작업>) 끝\n[h](../c/h.md) §9\n[h](<../c/h.md#5. 원칙>) §5\n[h](../c/h.md) §5·§9\n"}),   # 링크 뒤 §N은 앵커 링크로, 절 안 항목은 위 제목, 여러 절은 절마다 링크, 제목 없음은 둠
    (30.2, {"c/m.md": "<a id=\"e1\"></a>\n### E1. 첫 항목\n", "a/x.md": "[e](../c/m.md#e1)"}, {"앵커 깨짐": 1}, ["앵커 깨짐"], {"a/x.md": "[e](<../c/m.md#E1. 첫 항목>)"}),   # 표식 앵커는 바로 아래 제목으로
    (31.2, {"c/P#1 a.md": "", "a/x.md": "[p](../c/P%231%20a.md) [q](<../c/P%231 a.md>)"}, {"새 모양 아님": 1}, ["새 모양 아님"], {"a/x.md": "[p](<../c/P%231 a.md>) [q](<../c/P%231 a.md>)"}),   # 파일 이름의 #은 %23으로 둔다
    (32, {"c/h.md": H, "a/x.md": "[[y]] [[nobody]] [[h#제목 하나|글]]"}, {"새 모양 아님": 3}, [], {"a/x.md": "[y](../c/y.md) [[nobody]] [글](<../c/h.md#제목 하나>)"}),
    (33, {DRAFT_F: '---\n입력:\n  - "[y](<../../../../../../c/y.md>)"\n---\n대사 [y](<../../../../../../c/y.md>)\n'}, {"새 모양 아님": 1, "깨지거나 모양이 틀린 링크": 0}, []),
    (36, {"a/pl.md": "c/y.md 를 본다, c/none.md 도\n", "_archive/z/r.md": "c/gone2.md\n"}, {"후보: 맨글자 경로 대상 없음": 2}, []),   # 대상 없는 맨글자 경로는 빼지 않고 보인다(살아 있는 문서·기록)
    (31.5, {"a/x.md": "[`a` 와 b](<../c/y.md>) 와 [`c`](../c/y.md) 와 `코드` 그대로\n"}, {"새 모양 아님": 2}, ["새 모양 아님"], {"a/x.md": "[a 와 b](../c/y.md) 와 [c](../c/y.md) 와 `코드` 그대로\n"}),   # 링크 이름의 백틱만 뺀다, 대상 글자도 같이 한 글자로, 링크 밖 백틱은 둔다(Ji 2026-12-25)
    (34, {"a/c.md": "x\r\ny\r\n"}, {"줄 끝 CRLF": 1}, ["줄 끝 CRLF"], {"a/c.md": "x\ny\n"}),
    (3, {"a/x.md": "old1.md 이야기"}, {"옛 이름 흔적": 1}, ["옛 이름 흔적"]),
    (3.1, {"a/x.md": "`p/n.md` 참고"}, {"옛 이름 흔적": 1}, ["옛 이름 흔적"]),
    (5, {"s/a/SKILL.md": "", "s/b/SKILL.md": "", "s/c/SKILL.md": "", "t/x.md": "[k](../q/a/SKILL.md)"}, {"깨지거나 모양이 틀린 링크": 1}, ["깨지거나 모양이 틀린 링크"]),
    (6, {"_archive/r/n.md": "[n](nope.md)"}, {"깨지거나 모양이 틀린 링크": 1}, ["깨지거나 모양이 틀린 링크"]),
    (6.1, {"s/a/SKILL.md": "", "s/b/SKILL.md": "", "s/c/SKILL.md": "", "_archive/r/n.md": "[k](SKILL.md)"}, {"깨지거나 모양이 틀린 링크": 1}, []),
    (6.2, {"02_product/01_raw/r.md": "", "_archive/q/n.md": "[r](../../01_raw/r.md) [d](../old_dir/)"}, {"깨지거나 모양이 틀린 링크": 2}, []),
    (7, {"a/x.md": "[g](../c/gone.md)"}, {"있으면 안 되는 대상": 1}, []),
    (7.2, {"_archive/k/x.md": "역할(지금 없는 절: `c/y.md#옛 제목`) 끝\n", "c/y.md": "# 새 제목\n"}, {}, [], {}),   # 사라진 절 표시 안의 경로는 다시 잡지 않음
    (7.1, {"_archive/k/x.md": "[g](../../c/gone.md)"}, {"있으면 안 되는 대상": 1}, ["있으면 안 되는 대상"], {"_archive/k/x.md": "g(지금 없는 파일: `c/gone.md`)"}),   # 기록은 DEAD 글로
    (7.3, {"_archive/k/y.md": "목록: `c/gone.md` 끝\n목록 c/gone.md와 끝"}, {"있으면 안 되는 대상": 2}, ["있으면 안 되는 대상"], {"_archive/k/y.md": "목록: (지금 없는 파일: `c/gone.md`) 끝\n목록 (지금 없는 파일: `c/gone.md`)와 끝"}),   # 백틱·맨글자 경로도 DEAD 글로, 경로 뒤 한글 조사는 떼고
    (7.4, {"_archive/k/z.md": "[gd/](../../c/gd) 끝\n맨글자 c/gd 끝", "_vault_setup/이름_장부.md": LED + "| 2026-12-24 | c/gd/ | (지움) | 지움 | t | x | Ji |\n"}, {"있으면 안 되는 대상": 1}, ["있으면 안 되는 대상"], {"_archive/k/z.md": "gd/(지금 없는 폴더: `c/gd`) 끝\n맨글자 c/gd 끝"}),   # 지운 폴더: 링크는 DEAD 글, 맨글자는 둠
    (9, {"a/x.md": "[y]({ROOT}/c/y.md)"}, {"깨지거나 모양이 틀린 링크": 1}, ["깨지거나 모양이 틀린 링크"]),
    (10, {"a/b/x.md": "[y](c/y.md)"}, {"깨지거나 모양이 틀린 링크": 1}, ["깨지거나 모양이 틀린 링크"]),
    (12, {"d/Part#1.md": "", "d/x.md": "[p](Part#1.md) [q](../c/y.md#sec)"}, {"깨지거나 모양이 틀린 링크": 0}, []),
    (13, {"a/x.md": "[y](../c/y.md:999) [z](../c/y.md:2)"}, {"후보: 사람이 가름": 1, "깨지거나 모양이 틀린 링크": 0}, []),
    (15, {"h/r.html": '<a href="../missing.md">m</a>'}, {"깨지거나 모양이 틀린 링크": 1}, []),
    (15.1, {"h/r.html": '<a href="../c/l1.md">m</a>'}, {"깨지거나 모양이 틀린 링크": 1}, ["깨지거나 모양이 틀린 링크"], {"h/r.html": '<a href="../c/y.md">m</a>'}),   # href 고침은 꺾쇠 없이
    (15.2, {"h/r.html": '<a href="<../c/y.md>">m</a>'}, {"새 모양 아님": 1}, ["새 모양 아님"], {"h/r.html": '<a href="../c/y.md">m</a>'}),   # 감싼 href는 새 모양 아님
    (16, {"_archive/r/w.md": "line1\r\n[n](nope2.md)\r\n<!-- claude-turn:x -->\r\n"}, {"깨지거나 모양이 틀린 링크": 1}, ["깨지거나 모양이 틀린 링크"]),
    (17, {"a/x.md": "`c/old2.md` 참고"}, {"옛 이름 흔적": 1}, ["옛 이름 흔적"]),
    (18, {"a/x.md": "<!-- ../c/old1.md -->"}, {"옛 이름 흔적": 1}, ["옛 이름 흔적"]),
    (19, {"a/x.md": "[old1.md](../c/y.md)"}, {"옛 이름 흔적": 1}, ["옛 이름 흔적"]),
    (24, {}, {"옛 이름 흔적": 0}, []),
    (25, {"a/x.md": "---\n옛이름: old1.md\n메모: 처음 이름 old2.md\n---\n본문\n", "02_product/02_course_creation/production/L/1/1.md": "| x | 옛이름 old1.md |\n"}, {"옛 이름 흔적": 0}, []),
    (25.2, {"a/x.md": "링크 모양 [[ ]] 8곳을 글로 적음"}, {"새 모양 아님": 0}, []),   # 속이 빈 [[ ]]는 링크가 아니라 글(Ji 2026-12-24)
    (25.1, {"a/x.md": "옛 이름 old1.md → y.md [t](<../c/y.md>)"}, {"옛 이름 흔적": 0, "새 모양 아님": 1}, ["새 모양 아님"], {"a/x.md": "옛 이름 old1.md → y.md [t](../c/y.md)"}),   # 이름 이력 글: 옛 이름은 두고 링크 모양만(장부 머리말)
    (25.3, {"02_product/02_course_creation/production/L/1/1.md": "| [y](<../../../../../c/y.md>) | 옛이름 old1.md |\n"}, {"새 모양 아님": 1, "옛 이름 흔적": 0}, ["새 모양 아님"], {"02_product/02_course_creation/production/L/1/1.md": "| [y](../../../../../c/y.md) | 옛이름 old1.md |\n"}),   # 옛이름 칸이 든 행도 링크 모양은 고친다
    (3.4, {"_vault_setup/이름_장부.md": LED + "| 2026-12-24 | s/od/ | t/nw/ | 옮김 | t | x | Ji |\n| 2026-12-24 | t/nw/z.md | u/z.md | 옮김 | t | x | Ji |\n", "t/nw/k.md": "", "u/z.md": "", "a/x.md": "`s/od/k.md` 있음 `s/od/gone.md` 없음 `s/od/z.md` 끝"}, {"옛 이름 흔적": 2}, [], {"a/x.md": "[k.md](../t/nw/k.md) 있음 `s/od/gone.md` 없음 [z.md](../u/z.md) 끝"}),   # 옛 폴더 안 이름: 지금 자리 또는 장부 사슬로 닿을 때만
    (26, {"a/x.md": 'Ji 요청: "old1.md [= y.md] 고쳐"'}, {"옛 이름 흔적": 0}, []),
    (26.1, {"a/x.md": 'Ji 요청: "old1.md 고쳐"'}, {"옛 이름 흔적": 1}, ["옛 이름 흔적"]),
    (27, {"02_product/12-21_audit/r.md": "old1.md"}, {"옛 이름 흔적": 0}, []),
    (41, {DRAFT_F: "", "_archive/261111_x/a.md": "L_draft_old9.md", "00_daily_worklog/261205_log/l.md": "L_draft_old7.md", "_archive/261221_x/b.md": "L_draft_old8.md"}, {"후보: 장부에 없는 옛 이름": 1}, []),   # 12-05까지의 기록은 뺀다
    (40, {"a/x.md": "[l](../c/l1.md) 그리고 l1.md"}, {"깨지거나 모양이 틀린 링크": 1, "옛 이름 흔적": 1}, ["깨지거나 모양이 틀린 링크", "옛 이름 흔적"], {"a/x.md": "[l](../c/y.md) 그리고 [y.md](../c/y.md)"}),
    (3.2, {"a/x.md": "`p/n.md` 생성\n`run p/n.md` 명령\n<!-- p/n.md -->\n```\np/n.md\n```\n"}, {"옛 이름 흔적": 4}, ["옛 이름 흔적"],
     {"a/x.md": "[n.md](../r/n.md) 생성\n`run r/n.md` 명령\n<!-- r/n.md -->\n```\nr/n.md\n```\n"}),
    (3.3, {"a/x.md": "v(지금 없는 파일: `../p/n.md`) 끝\n`p/n.md`(지금 없는 파일: `z/n.md`) 끝\n[p/n.md](../r/n.md)\n"}, {"옛 이름 흔적": 3}, ["옛 이름 흔적"],
     {"a/x.md": "v([n.md](../r/n.md)) 끝\n[n.md](../r/n.md) 끝\n[n.md](../r/n.md)\n"}),   # 기록 속 옛 이름은 링크로, 링크가 들지 않는 자리는 글자만
]
FIXTURES_BY = {x[0]: x[1] for x in FIXTURES}
def self_test():
    kl = lc.kept_line("00_daily_worklog/261127_log/261127_log.md", "a `_archive/instruction_old_20261120/`를 실제 폴더명 b") and not lc.kept_line("a/x.md", "z")
    print(f"  link_check KEPT 줄: {'통과' if kl else '실패'}")
    fa, fo, fx = ('---\n입력:\n  - "[a](<a.md>) (설명)"\n---\nx\n', '---\n입력:\n  - "[a (설명)](<a.md>)"\n---\nx\n', '---\n입력:\n  - "[a](<a.md>)"\n---\nx\n')
    fw = fm_words_kept(fa, fo) and not fm_words_kept(fa, fx) and fm_words_kept(fx, fx.replace("a.md", "b.md"))   # 글 옮김은 됨, 글 지움은 막음, 링크 대상만 바꿈은 됨
    print(f"  Ji frontmatter 글자 지킴: {'통과' if fw else '실패'}"); kl = kl and fw
    real, ok = lc.ROOT, bool(kl); OPTS["dead"] = True
    ml = [(i, m.group(2)) for i, _, m in lc.md_links("```\n[x](<a.md>)\n```\n`[c](<b.md>)` [`d`](<d.md>) `e` [f](<f.md>)\n")]   # 하나인 링크 읽기: 울타리 코드 줄 번호 그대로, 백틱 짝
    print(f"  링크 읽기 하나(lc.md_links): {'통과' if ml == [(4, '<d.md>'), (4, '<f.md>')] else '실패 ' + str(ml)}"); ok &= ml == [(4, "<d.md>"), (4, "<f.md>")]
    DEST = [(("옮길곳/t.md", "", ""), "옮길곳/t.md"), (("a.md", "옮길곳", ""), "../a.md"),          # 정답 출처: Ji의 VS Code 시험(2026-12-25)이 쓴 글자
            (("옮길곳/t.md", "", "#3. 사업 전체 기술 스택"), "<옮길곳/t.md#3. 사업 전체 기술 스택>"),
            (("sp ace/t.md", "", ""), "<sp ace/t.md>"), (("a(1).md", "", ""), "a(1).md"), (("a(b.md", "", ""), "<a(b.md>"),   # VS Code needsAngleBracketLink
            (("v/Part#1.md", "", ""), "v/Part%231.md"), (("x/y.md", "x/z", "#h"), "../y.md#h")]       # 파일 이름의 #은 %23(우리만 다른 점)
    dg = [(a, lc.dest(*a), w) for a, w in DEST if lc.dest(*a) != w]
    print(f"  링크 쓰는 법 하나(lc.dest): {'통과' if not dg else '실패 ' + str(dg)}"); ok &= not dg
    rd = [lc.grp(ln, m, 2) for _, ln, m in lc.md_links("(see [x](a(1).md)) ([y](b.md)) [z](<a b.md>) [w](a(b.md)")]
    print(f"  괄호 든 맨 경로 읽기: {'통과' if rd == ['a(1).md', 'b.md', '<a b.md>'] else '실패 ' + str(rd)}"); ok &= rd == ["a(1).md", "b.md", "<a b.md>"]
    for n, files, want, zero, *exp in FIXTURES:
        tmp = tempfile.mkdtemp(); lc.ROOT = tmp
        try:
            for p, t in {**BASE, **files, GUIDE: G5}.items():
                os.makedirs(os.path.dirname(lc.full(p)) or tmp, exist_ok=True); open(lc.full(p), "w", encoding="utf-8", newline="").write(t.replace("{ROOT}", tmp.replace("\\", "/")))
            fs, _ = survey(); got = {k: sum(1 for x in fs if x.cat == k) for k in want}
            res = got == want
            if res and (zero or exp):
                apply([x.edit for x in fs if x.edit], "run", plan_id(sorted(set(x.edit for x in fs if x.edit))), os.path.join(tmp, "b.zip")) if any(x.edit for x in fs) else None
                fs2, _ = survey(); left = {k: sum(1 for x in fs2 if x.cat == k) for k in zero}
                bad = {p: lc.read(p) for p, t in (exp[0] if exp else {}).items() if lc.read(p) != t}
                res = not any(left.values()) and not bad; got = {"고친 뒤": left, "글자": bad}
            print(f"  #{n}: {'통과' if res else '실패'} {'' if res else got}"); ok &= res
        finally: lc.ROOT = real; shutil.rmtree(tmp, ignore_errors=True)
    tmp = tempfile.mkdtemp(); lc.ROOT = tmp                                       # 옮기기 전 자리·맨 위 기준으로 다시 읽기
    try:
        led = LED + "| 2026-12-23 | d/x.md | e/f/x.md | 옮김 | t | x | Ji |\n"
        for p, t in {**BASE, "_vault_setup/이름_장부.md": led, "e/f/x.md": "[t](../c/l1.md)", "z/w.md": "[t](c/l1.md)"}.items():
            os.makedirs(os.path.dirname(lc.full(p)) or tmp, exist_ok=True); open(lc.full(p), "w", encoding="utf-8", newline="").write(t)
        idx, olds, mv = lc.name_index(), lc.old_names(), lc.moves()
        a = lc.find_target("e/c/l1.md", "../c/l1.md", idx, olds, mv, "e/f/x.md")[:2]; b = lc.find_target("z/c/l1.md", "c/l1.md", idx, olds, mv, "z/w.md")[:2]
        res = a == ("c/y.md", "옮기기 전 자리·옛 이름") and b == ("c/y.md", "맨 위 기준·옛 이름")
        print(f"  옮기기 전 자리·맨 위 기준: {'통과' if res else '실패 ' + str((a, b))}"); ok &= res
    finally: lc.ROOT = real; shutil.rmtree(tmp, ignore_errors=True)
    tmp = tempfile.mkdtemp(); lc.ROOT = tmp                                       # 남은 사본: 옛 자리 파일은 새 자리로, 다시 들어온 자리·폴더는 그대로
    try:
        led = LED + "| 2026-12-23 | s/a.md | n/a.md | 옮김 | t | x | Ji |\n| 2026-12-23 | s/b.md | n/b.md | 옮김 | t | x | Ji |\n| 2026-12-24 | n/b.md | s/b.md | 옮김 | t | x | Ji |\n| 2026-12-23 | s/d/ | n/d/ | 옮김 | t | x | Ji |\n"
        for p, t in {**BASE, "_vault_setup/이름_장부.md": led, "s/a.md": "", "n/a.md": "", "s/b.md": "", "n/b.md": "", "s/d/x.md": "", "n/d/x.md": "", "r/w.md": "[a](../s/a.md#h) [b](../s/b.md) [d](../s/d)"}.items():
            os.makedirs(os.path.dirname(lc.full(p)) or tmp, exist_ok=True); open(lc.full(p), "w", encoding="utf-8", newline="").write(t)
        got = sorted((x.msg, x.edit[6]) for x in survey()[0] if x.cat == "깨지거나 모양이 틀린 링크" and x.where.startswith("r/w.md"))
        res = got == [("남은 사본 → n/a.md", "<../n/a.md#h>")] or got == [("남은 사본 → n/a.md", "../n/a.md#h")]
        print(f"  남은 사본: {'통과' if res else '실패 ' + str(got)}"); ok &= res
    finally: lc.ROOT = real; shutil.rmtree(tmp, ignore_errors=True)
    tmp = tempfile.mkdtemp(); lc.ROOT = tmp; KEPT.append(("k/*", "L_draft_old5.md", "이름", "t", "t"))   # KEPT "이름": 그 이름만 빼고 같은 줄의 다른 이름은 낸다
    try:
        for p, t in {**BASE, DRAFT_F: "", "k/a.md": "L_draft_old5.md 그리고 L_draft_old6.md", GUIDE: G5}.items():
            os.makedirs(os.path.dirname(lc.full(p)) or tmp, exist_ok=True); open(lc.full(p), "w", encoding="utf-8", newline="").write(t)
        got = [x.key for x in survey()[0] if x.cat == "후보: 장부에 없는 옛 이름"]; res = got == ["L_draft_old6.md"]
        print(f"  KEPT 이름: {'통과' if res else '실패 ' + str(got)}"); ok &= res
    finally: KEPT.pop(); lc.ROOT = real; shutil.rmtree(tmp, ignore_errors=True)
    tmp = tempfile.mkdtemp(); lc.ROOT = tmp                                       # 되돌리기: 옮김표 가운데를 고치는 계획은 멈춰야 한다
    try:
        for p, t in BASE.items(): os.makedirs(os.path.dirname(lc.full(p)), exist_ok=True); open(lc.full(p), "w", encoding="utf-8", newline="").write(t)
        bad = [("edit", "_archive/m/옮김표.md", 3, 2, 4, None, "zz")]
        res = not apply(bad, "run", plan_id(bad), os.path.join(tmp, "b.zip")) and lc.read("_archive/m/옮김표.md") == MV
        print(f"  되돌리기: {'통과' if res else '실패'}"); ok &= res
        au, L0 = "02_product/12-21_audit/p.md", lc.read(lc.LEDGER)                     # 장부 머리말은 통과, 행은 막힘. 다리 자리: DEAD 글 통과, 살아 있는 옛 이름 지우기·줄 수 바뀜 막힘
        os.makedirs(lc.full("02_product/12-21_audit"), exist_ok=True); open(lc.full(lc.LEDGER), "w", encoding="utf-8", newline="").write("머리 [p](<x_1.html>)\n\n" + L0)
        os.remove(lc.full("c/gone.md")); open(lc.full(au), "w", encoding="utf-8", newline="").write("옛 c/l1.md, [g](<../../c/gone.md>)\n둘\n")
        t = [[("edit", lc.LEDGER, 1, 3, 18, None, "[p](<x_2.html>)")], [("edit", lc.LEDGER, 5, 15, 22, None, "c/zz.md")],
             [("edit", au, 1, 11, 33, None, "g(지금 없는 파일: `c/gone.md`)")], [("edit", au, 1, 2, 9, None, "c/y.md")], [("edit", au, 2, 0, 0, None, "끼움\n")], [("edit", "c/prose.md", 2, 0, 0, None, "끼움\n")]]
        open(lc.full("c/prose.md"), "w", encoding="utf-8", newline="").write("옛 이름 c/l1.md 설명\n둘\n")   # 다리 아닌 "옛 이름" 낱말: 줄을 끼워도 통과
        got = [apply(x, "run", plan_id(x), os.path.join(tmp, f"i{k}.zip")) for k, x in enumerate(t)]
        res = got == [True, False, True, False, False, True] and "x_2.html" in lc.read(lc.LEDGER) and lc.read(au) == "옛 c/l1.md, g(지금 없는 파일: `c/gone.md`)\n둘\n"
        open(lc.full(lc.LEDGER), "w", encoding="utf-8", newline="").write(L0); open(lc.full("c/gone.md"), "w").write("x"); os.remove(lc.full(au)); os.remove(lc.full("c/prose.md"))
        print(f"  표 행·다리 줄의 옛 이름: {'통과' if res else '실패 ' + str(got)}"); ok &= res
        rw, ra = NO_EDIT[0][0].replace("*", "x.md"), NO_EDIT[0][0].replace("*", "x_agent.md")   # Ji 원문: 고치면 막힘, _agent 파일은 고침, 조사에서 빠짐
        os.makedirs(lc.full(os.path.dirname(rw)), exist_ok=True); [open(lc.full(q), "w", encoding="utf-8", newline="").write("[g](<../../../../c/none.md>)\n") for q in (rw, ra)]
        t = [[("edit", rw, 1, 0, 3, None, "[h]")], [("edit", ra, 1, 0, 3, None, "[h]")]]
        got = [apply(x, "run", plan_id(x), os.path.join(tmp, f"n{k}.zip")) for k, x in enumerate(t)]
        wh = [x.where.rsplit(":", 1)[0] for x in survey()[0]]
        res = got == [False, True] and rw not in wh and ra in wh and lc.read(rw).startswith("[g]")
        [os.remove(lc.full(q)) for q in (rw, ra)]
        print(f"  고치지 않는 파일: {'통과' if res else '실패 ' + str(got)}"); ok &= res
        L0 = lc.read(lc.LEDGER); open(lc.full(lc.LEDGER), "a", encoding="utf-8", newline="").write("| 2026-12-24 | r.json | (삭제) | 지움 | t | x | Ji |\n| 2026-12-24 | n.md(이름, 경로 기록 없음) | c/y.md | 옮김 | t | x | Ji |\n")   # 장부: 맨 위 파일 행은 읽고, 설명 붙은 이름 행은 안 읽음
        res = "r.json" in lc.gone_paths() and not any(o.startswith("n.md") for o in lc.old_paths()); open(lc.full(lc.LEDGER), "w", encoding="utf-8", newline="").write(L0)
        print(f"  장부 맨 위 파일: {'통과' if res else '실패'}"); ok &= res
        os.makedirs(lc.full("dl/nw"), exist_ok=True); open(lc.full("dl/t.md"), "w", encoding="utf-8", newline="").write("a\nb\nc\nd\n"); open(lc.full("dl/nw/x.md"), "w").write("")
        dl = [("edit", "dl/t.md", 1, 0, 1, None, "A"), ("edit", "dl/t.md", 2, 0, 2, None, ""), ("edit", "dl/t.md", 4, 0, 1, None, "D")]   # 줄 지우기와 그 아래 줄 고침
        res = apply(dl, "run", plan_id(dl), os.path.join(tmp, "dl.zip")) and lc.read("dl/t.md") == "A\nc\nD\n"
        ln = "old/x.md를 본다, old/x.md, old/y.md"     # 옛 폴더 뒤 안 이름: 지금 있는 이름까지, 조사 앞 확장자에서 끊음, 없으면 그대로
        res = res and child_end(ln, 3, "dl/nw") == 8 and child_end(ln, 17, "dl/nw") == 22 and child_end(ln, 27, "dl/nw") == 27 and child_end("old/ 폴더", 3, "dl/nw") == 4
        print(f"  줄 지우기·옛 폴더 안 이름: {'통과' if res else '실패'}"); ok &= res
        bl = ["---", "a: 1", "---", "<!--", "머리 주석", "-->", "대사", "<!-- 한 줄 -->", "대사 둘"]
        res = [i for i in range(1, len(bl) + 1) if body_line("x_ji_01.md", bl, i, lambda f: True, True)] == [7, 9]
        print(f"  Ji 파일 본문 줄(여러 줄 주석 가운데는 본문 아님): {'통과' if res else '실패'}"); ok &= res
        os.makedirs(lc.full("a"), exist_ok=True); [open(lc.full(f"a/{x}.md"), "w", encoding="utf-8", newline="").write("[y](../c/y.md)") for x in "zw"]   # 참조 둘: 둘째도 옮길 자리를 그대로 씀
        mo = move_ops("c/y.md", "e/y.md", "t", context()); res = apply(mo, "run", plan_id(sorted(set(mo))), os.path.join(tmp, "m.zip"))
        res = res and lc.read("a/z.md") == lc.read("a/w.md") == "[y](../e/y.md)" and " | c/y.md | e/y.md | 옮김 | t | 기록 없음 | 기록 없음 |" in lc.read("_vault_setup/이름_장부.md")
        os.makedirs(lc.full("e/k/r"), exist_ok=True); open(lc.full("e/k/s.md"), "w", encoding="utf-8").write("[r](r/t.md)"); open(lc.full("e/k/r/t.md"), "w").write("")
        res = res and not [o for o in move_ops("e/k", "f/k", "t", context()) if o[0] == "edit"]      # 폴더째 옮기면 안의 상대 링크는 그대로
        os.makedirs(lc.full("g/h"), exist_ok=True); open(lc.full("g/h/u.md"), "w", encoding="utf-8").write("[y](<../../e/y.md>)")   # 폴더째 옮기며 안의 파일이 밖을 가리키는 링크도 고친다
        mo2 = move_ops("g/h", "g/i/h", "t", context()); res = res and apply(mo2, "run", plan_id(sorted(set(mo2))), os.path.join(tmp, "m2.zip")) and lc.read("g/i/h/u.md") == "[y](../../../e/y.md)"
        os.makedirs(lc.full("mp"), exist_ok=True); open(lc.full("mp/p.md"), "w", encoding="utf-8").write("`g/i/h/u.md` 그리고 `g/i/h/gone.md`")   # 폴더째 옮길 때 먼저 떠난 파일의 맨글자 경로는 둔다
        res = res and [o[6] for o in move_ops("g/i/h", "g/j", "t", context()) if o[0] == "edit" and o[1] == "mp/p.md"] == ["g/j/u.md"]
        os.makedirs(lc.full("hh"), exist_ok=True); open(lc.full("hh/r.html"), "w", encoding="utf-8").write('<a href="../g/i/h/u.md">u</a>')   # 옮기기도 href는 감싸지 않음
        res = res and [o[6] for o in move_ops("g/i/h", "g/k", "t", context()) if o[0] == "edit" and o[1] == "hh/r.html"] == ["../g/k/u.md"]
        print(f"  move: {'통과' if res else '실패'}"); ok &= res
        L0 = lc.read(lc.LEDGER); open(lc.full(lc.LEDGER), "w", encoding="utf-8", newline="").write("머리 [y](../e/y.md)\n\n" + L0 + "| 2026-12-26 | [y](../e/y.md) | x | 옮김 | t | t | t |\n")   # 장부 머리말 링크는 move가 고치고, 표 행은 두지 않는다
        got = sorted(o[2] for o in move_ops("e/y.md", "e2/y.md", "t", context()) if o[0] == "edit" and o[1] == lc.LEDGER)
        open(lc.full(lc.LEDGER), "w", encoding="utf-8", newline="").write(L0); SEEN.pop(lc.full(lc.LEDGER), None); res = got == [1]
        print(f"  move가 장부 머리말 링크도 고침: {'통과' if res else '실패 ' + str(got)}"); ok &= res
        jf = "j/L_draft_v3_ji_01.md"; os.makedirs(lc.full("j"), exist_ok=True)                 # Ji 파일: frontmatter 링크는 고쳐지고 본문은 막힌다
        open(lc.full(jf), "w", encoding="utf-8", newline="").write('---\n입력:\n  - "[y](../e/y.md)"\n---\n본문\n')
        a = [("edit", jf, 3, 9, 18, None, "<../e/y.md>")]; b = [("edit", jf, 5, 0, 2, None, "바뀐")]
        res = apply(a, "run", plan_id(a), os.path.join(tmp, "j1.zip")) and not apply(b, "run", plan_id(b), os.path.join(tmp, "j2.zip")) and lc.read(jf).endswith("본문\n")
        print(f"  Ji 파일: {'통과' if res else '실패'}"); ok &= res
        OPTS["snap"] = os.path.join(tmp, "snap", "files.json"); mk = lambda q: (os.makedirs(os.path.dirname(lc.full(q)), exist_ok=True), open(lc.full(q), "w").write("x"))
        for q in ("c/l1.md", "q/a.md", "x/p.md", "w/a.md", "w/b.md", "k/o.md"): mk(q)
        res = detect({}) is None                                                        # 처음: 저장만
        for q in ("c/l1.md", "q/a.md"): os.remove(lc.full(q))
        res = res and detect({}) is None                                                # 장부 줄, 장부의 폴더 줄 아래: 조용
        shutil.move(lc.full("x/p.md"), lc.full("z.md")); os.makedirs(lc.full("z"), exist_ok=True); shutil.move(lc.full("z.md"), lc.full("z/p.md"))
        shutil.move(lc.full("w"), lc.full("v/w") if os.makedirs(lc.full("v"), exist_ok=True) is None else ""); os.remove(lc.full("k/o.md"))
        snap0 = open(OPTS["snap"], encoding="utf-8").read()
        res = res and detect({"stop_hook_active": True}) is None and open(OPTS["snap"], encoding="utf-8").read() == snap0   # 이어진 Stop: 안 묻고 저장도 안 함
        msg = detect({}) or ""
        res = res and "x/p.md → 짝 후보 z/p.md" in msg and "w/ (파일 2개) → 짝 후보 v/w/" in msg and "k/o.md → 짝 없음" in msg and msg.count("\n- ") == 3
        res = res and detect({}) is None                                                # 한 번만 묻는다
        ro = record_ops("x/p.md", "z/p.md", "시험", ref="m1", who="Ji") + record_ops("k/o.md", "-", "시험")
        res = res and apply(ro, "run", plan_id(sorted(set(ro))), os.path.join(tmp, "r.zip"))
        led = lc.read("_vault_setup/이름_장부.md")
        res = res and " | x/p.md | z/p.md | 옮김 | 시험 | m1 | Ji |" in led and " | k/o.md | (삭제) | 지움 | 시험 | 기록 없음 | 기록 없음 |" in led
        print(f"  turn 끝 감지·record: {'통과' if res else '실패'}"); ok &= res
        for q in ("fd/a.md", "fd/b.md"): mk(q)
        detect({}); shutil.rmtree(lc.full("fd")); ro = record_ops("fd", "-", "시험")                 # 지운 폴더를 끝 / 없이 주어도 도구가 폴더로 적는다
        res = bool(ro) and " | fd/ | (삭제) | 지움 |" in ro[0][2] and apply(ro, "run", plan_id(ro), os.path.join(tmp, "fd.zip")) and detect({}) is None and "fd" in lc.gone_paths()
        open(lc.full(lc.LEDGER), "a", encoding="utf-8", newline="").write("| 2026-12-25 | _t | (삭제) | 지움 | t | x | Ji |\n")   # 끝 / 없이 적힌 맨 위 폴더 줄도 읽는다(2026-12-25 354행)
        res = res and "_t" in lc.gone_paths() and not record_ops("zz", "-", "모름")                   # 파일인지 폴더인지 모르면 멈춤
        print(f"  record 폴더 / 와 다시 읽기: {'통과' if res else '실패'}"); ok &= res
        lock = ("t/~$b.xlsx", "t/~$c.docx", "t/~$d.pptx", "t/.~lock.e.odt#", "t/f.md.swp", "t/g.md~", "t/h.tmp", "t/real.xlsx")   # 프로그램 잠금·임시 파일(Excel·Word·PowerPoint, LibreOffice, vim, 백업, tmp)
        for q in lock: mk(q)
        detect({}); [os.remove(lc.full(q)) for q in lock]; msg = detect({}) or ""
        res = "t/real.xlsx" in msg and msg.count("\n- ") == 1
        print(f"  turn 끝 감지·잠금 파일은 뺌: {'통과' if res else '실패 ' + msg[:200]}"); ok &= res
    finally: lc.ROOT = real; OPTS.pop("snap", None); shutil.rmtree(tmp, ignore_errors=True)
    tmp = tempfile.mkdtemp(); lc.ROOT = tmp                                       # 고친 뒤 깨진 링크가 늘면 되돌린다, 고쳐서 줄면 적용
    try:
        for p, t in {**BASE, "a/x.md": "글\n[y](../c/y.md)\n"}.items(): os.makedirs(os.path.dirname(lc.full(p)), exist_ok=True); open(lc.full(p), "w", encoding="utf-8", newline="").write(t)
        bad = [("edit", "a/x.md", 2, 4, 13, None, "../c/z.md")]; good = [("edit", "a/x.md", 2, 4, 13, None, "../c/y.md#h")]
        res = not apply(bad, "run", plan_id(bad), os.path.join(tmp, "o.zip")) and lc.read("a/x.md") == "글\n[y](../c/y.md)\n"
        open(lc.full("a/x.md"), "w", encoding="utf-8", newline="").write("글\n[y](../c/zz.md)\n"); fix = [("edit", "a/x.md", 2, 4, 14, None, "../c/y.md")]
        res = res and apply(fix, "run", plan_id(fix), os.path.join(tmp, "f.zip")) and lc.read("a/x.md") == "글\n[y](../c/y.md)\n" and bool(good)
        print(f"  고친 뒤 깨진 링크 늘면 되돌림: {'통과' if res else '실패'}"); ok &= res
        open(lc.full("c/z.md"), "w").write(""); OPTS["same_targets"] = True                  # 모양만 고치는 묶음: 다른 파일을 가리키게 바꾸면 되돌리고, 모양만 바꾸면 적용
        re_t = [("edit", "a/x.md", 2, 4, 13, None, "../c/z.md")]; sh = [("edit", "a/x.md", 2, 4, 13, None, "<../c/y.md>")]
        res = not apply(re_t, "run", plan_id(re_t), os.path.join(tmp, "s1.zip")) and lc.read("a/x.md") == "글\n[y](../c/y.md)\n"
        res = res and apply(sh, "run", plan_id(sh), os.path.join(tmp, "s2.zip")) and lc.read("a/x.md") == "글\n[y](<../c/y.md>)\n"
        OPTS.pop("same_targets"); print(f"  모양만 고치는 묶음은 같은 대상만: {'통과' if res else '실패'}"); ok &= res
        survey(); other = "남이 고침\n" + lc.read("a/x.md"); open(lc.full("a/x.md"), "w", encoding="utf-8", newline="").write(other)   # 조사 뒤 다른 세션이 고친 파일: 쓰지 않고 멈춘다
        sh = [("edit", "a/x.md", 2, 4, 15, None, "../c/y.md")]
        res = not apply(sh, "run", plan_id(sh), os.path.join(tmp, "r.zip")) and lc.read("a/x.md") == other
        print(f"  조사 뒤 바뀐 파일은 쓰지 않음: {'통과' if res else '실패'}"); ok &= res
        au = "02_product/12-21_audit/p.md"; os.makedirs(lc.full(os.path.dirname(au)), exist_ok=True)   # 다리 폴더와 장부 머리말도 링크 모양은 본다. 장부 표 행은 안 본다(행은 덧붙이기만)
        open(lc.full(au), "w", encoding="utf-8", newline="").write("옛 이름 c/l1.md [y](<../../c/y.md>)\n"); L0 = lc.read(lc.LEDGER)
        open(lc.full(lc.LEDGER), "w", encoding="utf-8", newline="").write("머리 [y](<../c/y.md>)\n\n" + L0 + "| 2026-12-25 | [y](<../c/y.md>) | c/y.md | 옮김 | t | t | t |\n")
        got = sorted(x.where for x in survey()[0] if x.cat == "새 모양 아님" and x.where.startswith((au, lc.LEDGER)))
        res = got == [au + ":1", lc.LEDGER + ":1"]
        open(lc.full(lc.LEDGER), "w", encoding="utf-8", newline="").write(L0); os.remove(lc.full(au))
        print(f"  다리 폴더·장부 머리말 링크 모양: {'통과' if res else '실패 ' + str(got)}"); ok &= res
    finally: lc.ROOT = real; shutil.rmtree(tmp, ignore_errors=True)
    tmp = tempfile.mkdtemp(); lc.ROOT = tmp                                       # link: 낸 글자가 그대로 조사를 통과한다(쓰는 쪽과 재는 쪽이 같은 함수)
    try:
        for p, t in {**BASE, "c/h.md": H, "c/sp ace.md": "", "c/f.md": "```\n# 코드 속\n```\n"}.items(): os.makedirs(os.path.dirname(lc.full(p)), exist_ok=True); open(lc.full(p), "w", encoding="utf-8", newline="").write(t)
        got = [link_line(d, x)[0] for d, x in [("a/x.md", "c/h.md#5. 문서 작성 원칙 (Single Source of Truth)"), (".", "c/y.md"), ("a/x.md", "c/sp ace.md"), ("a/x.md", "c/")]]
        want = ["[h.md §5](<../c/h.md#5. 문서 작성 원칙 (Single Source of Truth)>)", "[y.md](c/y.md)", "[sp ace.md](<../c/sp ace.md>)", "[c/](../c/)"]
        os.makedirs(lc.full("a"), exist_ok=True); open(lc.full("a/x.md"), "w", encoding="utf-8", newline="").write("\n".join(got[:1] + got[2:]) + "\n")
        bad = [x for x in survey()[0] if x.cat in ("새 모양 아님", "깨지거나 모양이 틀린 링크", "앵커 깨짐")]
        res = got == want and not bad and link_line("a/x.md", "c/h.md#없는 제목")[0] is None and link_line("a/x.md", "c/f.md#코드 속")[0] is None and link_line("a/x.md", "c/none.md")[0] is None
        print(f"  link 글자와 조사: {'통과' if res else '실패 ' + str((got, [b.where for b in bad]))}"); ok &= res
    finally: lc.ROOT = real; shutil.rmtree(tmp, ignore_errors=True)
    print("self-test " + ("통과" if ok else "실패")); return ok

def main(argv):
    if "--root" in argv: k = argv.index("--root"); lc.ROOT = os.path.abspath(argv[k + 1]); del argv[k:k + 2]
    if "--dead" in argv: OPTS["dead"] = True; argv.remove("--dead")
    if argv[:1] == ["self-test"]: sys.exit(0 if self_test() else 1)
    if argv[:1] == ["where"]: sys.exit(0 if where(argv[1]) else 1)
    if argv[:1] == ["detect"]:                       # Stop hook. 어떤 오류도 turn을 막지 않는다
        try:
            ev = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}"); why = detect(ev if isinstance(ev, dict) else {})
            if why: sys.stdout.buffer.write(json.dumps({"decision": "block", "reason": why}, ensure_ascii=False).encode("utf-8"))
        except Exception: pass
        sys.exit(0)
    ref = who = "기록 없음"
    for k in ("--근거", "--누가"):
        if k in argv: i = argv.index(k); v = argv[i + 1]; del argv[i:i + 2]; ref, who = (v, who) if k == "--근거" else (ref, v)
    kind, date = "옮김", None
    if "--종류" in argv: i = argv.index("--종류"); kind = argv[i + 1]; del argv[i:i + 2]
    if "--날짜" in argv: i = argv.index("--날짜"); date = argv[i + 1]; del argv[i:i + 2]
    if argv[:1] == ["ledger"]:                       # 되채우기: 파일의 장부 줄(7칸) 여러 개를 순서대로 한 번에. dry|diff|run 계획번호 백업.zip
        rows = [ln.rstrip("\r\n") for ln in open(argv[1], encoding="utf-8") if ln.startswith("| ")]
        bad = [x for x in rows if len(x.strip().strip("|").split(" | ")) != 7]
        if bad or not rows: print("멈춤: 7칸이 아닌 줄\n  " + "\n  ".join(bad or ["(줄 없음)"])); sys.exit(2)
        sys.exit(0 if apply([("append", lc.LEDGER, "\n".join(rows))], argv[2] if len(argv) > 2 else "dry", *argv[3:5]) else 2)
    if argv[:1] == ["link"]:                         # link 쓸문서(대화는 .) 대상[#제목] ...: 링크 글자를 한 줄씩. 손으로 짓지 않고 이 글자를 그대로 쓴다
        res = [link_line(argv[1], x) for x in argv[2:]]
        for (t, why), x in zip(res, argv[2:]): print(t or f"멈춤: {why}")
        sys.exit(0 if res and all(t for t, _ in res) else 2)
    if argv[:1] == ["record"]:
        ops = record_ops(argv[1], argv[2], argv[3] if len(argv) > 3 else "기록 없음", kind, ref, who, date)
        if not ops: sys.exit(2)
        print(ops[0][2]); sys.exit(0 if apply(ops, "run", plan_id(sorted(set(ops))), os.path.join(tempfile.gettempdir(), "ledger_record_backup.zip")) else 2)
    if argv[:1] == ["move"]:
        old, new, rest = argv[1].rstrip("/"), argv[2].rstrip("/"), argv[3:]
        note = rest.pop(0) if rest and rest[0] not in ("dry", "diff", "run") else "move"
        ops = move_ops(old, new, note, context(), ref, who); mode = rest[0] if rest else "dry"
        sys.exit(0 if apply(ops, mode, *rest[1:3]) else 2)
    pick = {}
    for k in ("--칸", "--방법", "--방법빼기", "--자리", "--자리빼기"):      # 묶음별로 Ji 확인: 칸(쉼표로 여럿), 방법(→ 앞 글자, 앞부분 일치), 자리(파일:행, Ji가 뺀 곳)
        if k in argv: i = argv.index(k); pick[k] = [x.strip() for x in argv[i + 1].split(",") if x.strip()]; del argv[i:i + 2]
    fs, c = survey()
    meth = lambda x: x.msg.split(" → ")[0]
    sel = [x for x in fs if x.edit and (not pick.get("--칸") or x.cat in pick["--칸"]) and (not pick.get("--방법") or any(meth(x).startswith(m) for m in pick["--방법"]))
           and not any(meth(x).startswith(m) for m in pick.get("--방법빼기", [])) and x.where not in pick.get("--자리빼기", []) and (not pick.get("--자리") or x.where in pick["--자리"])]
    if argv[:1] in (["dry"], ["diff"], ["run"]):
        OPTS["same_targets"] = bool(sel) and all(x.cat == "새 모양 아님" for x in sel)     # 모양만 고치는 묶음이면 고치기 전후 모든 링크가 같은 파일·제목을 가리키는지 run이 확인한다
        ok = apply([x.edit for x in sel], argv[0], *argv[1:3])
        if argv[0] == "run" and ok: fs, c = survey(); report(fs, c)
        sys.exit(0 if ok else 2)
    sys.exit(1 if report(fs, c) else 0)
if __name__ == "__main__": main(sys.argv[1:])
