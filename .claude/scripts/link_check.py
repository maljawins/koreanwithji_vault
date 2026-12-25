"""vault 링크 검사 (2026-12-14, 셀프 지속개선 grilling Round 9 Q2·Round 10 Q2).

살아 있는 문서의 관문이다. 기록(01_raw, brian/raw, _archive, conversation_log, worklog, 지난 보고와 지시서)은 이 검사가 아니라
lesson-link-fix.py가 본다(2026-12-22 링크 점검 기획, Ji 결정 2).
검사 셋:
  1. 깨진 링크 0 (markdown 링크의 대상 파일·폴더가 있어야 함)
  2. inbox를 가리키는 링크는 01_inbox.md와 conversation_log만
  3. 옮김표(_archive/*/옮김표.md 전부)의 옛 경로가 살아 있는 문서에 남지 않음 (백틱, 링크, 맨글자 모두)
  4. 레슨 산출물(production 레슨 폴더의 LESSON_SUBS 가운데 입력 폴더) frontmatter 입력 목록이 있고 링크가 깨지지 않음
     (링크 사슬, dwight_guide §4. 본문은 보지 않는다, 빌드 전 점검 해야 6)
  0. 검사 대상 GLOB이 한 파일과도 맞지 않으면 실패한다(옮긴 자리를 모르고 지나치지 않게). 비어도 되는 GLOB은 OPTIONAL.
2026-12-22 harness 파일정리 4단계: 새 자리(instructions/0*/, production 레슨 폴더)와 frontmatter 입력에 맞춤.
2026-12-22 링크 점검 기획: 아래 "공통 핵심"(건너뛸 곳, 장부 읽기, 링크 해석, 다리 판별, 대상 찾는 사다리)을 여기 한 곳에 두고
lesson-link-fix.py가 불러 쓴다. 검사 0~4의 동작은 그대로다.
쓰는 법: python -I .claude/scripts/link_check.py  (vault 맨 위에서)
"""
import os, re, glob, sys, fnmatch, json
from collections import defaultdict
from urllib.parse import unquote
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
def rel(p): return os.path.relpath(p, ROOT).replace("\\", "/")
def full(r): return os.path.join(ROOT, r)
D = "02_product/02_course_creation"
PROD = D + "/production"
GLOBS = ["AGENTS.md", "CLAUDE.md", "master_index.md", "01_inbox/01_inbox.md", "02_product/02_product.md",
         "03_tech/03_tech.md", "03_tech/tech_expl.md", "04_marketing/04_marketing.md", "05_teaching/05_teaching.md",
         "00_daily_worklog/00_daily_worklog.md", "_about/*.md", "_vault_setup/*.md", D + "/*.md", D + "/instructions/*.md",
         D + "/instructions/0*/*.md", D + "/instructions/05_self-improve/**/*.md", D + "/00_curriculum_and_index/*.md", PROD + "/lesson_plan_input.md",
         ".claude/agents/*.md", ".claude/agent-memory/brian/MEMORY.md", ".claude/agent-memory/brian/brian_guide.md",
         ".claude/agent-memory/dwight/MEMORY.md", ".claude/agent-memory/dwight/dwight_guide.md",
         ".claude/skills/*/SKILL.md", ".agents/skills/*/SKILL.md"]
# 레슨 폴더의 하위 폴더와 몫(production_guide_v3 §5). 행 = 인덱스에 파일마다 행, 입력 = frontmatter 입력 검사, 첨부 = 입력 아님.
# lesson-link-fix.py가 이 표와 §5 폴더 그림이 맞는지 본다.
LESSON_SUBS = {"draft": "행", "outline": "행", "수정기록": "행", "지시서": "입력", "feedback": "입력", "self-check": "입력", "conti": "입력", "display": "첨부"}
ROW_SUBS = tuple(k for k, v in LESSON_SUBS.items() if v == "행")
INPUT_SUBS = tuple(k for k, v in LESSON_SUBS.items() if v != "첨부")
INPUT_GLOBS = [PROD + "/*/*/" + sub + "/*.md" for sub in INPUT_SUBS]
OPTIONAL = {D + "/00_curriculum_and_index/*.md", PROD + "/*/*/conti/*.md"}  # 지금 비어도 되는 자리
def empty_globs():
    return [g for g in GLOBS + INPUT_GLOBS if g not in OPTIONAL and not glob.glob(full(g), recursive=True)]
def is_lesson_index(r): return os.path.basename(r) == os.path.basename(os.path.dirname(r)) + ".md"
def live_files():
    fs = set()
    for g in GLOBS: fs.update(rel(f) for f in glob.glob(full(g), recursive=True))
    for d, _, names in os.walk(full(PROD)):
        fs.update(rel(os.path.join(d, n)) for n in names if is_lesson_index(rel(os.path.join(d, n))))
    return sorted(f for f in fs if not under(f, RECORDS))      # 기록은 살아 있는 문서가 아니다(05_self-improve 안 Brian 옛 메모리 보관 포함)
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
def yaml_scalar(v):
    """frontmatter 값 한 줄을 글자로. 따옴표 없음, "...", '...' 셋 다 읽는다(CLAUDE.md §5)."""
    v = v.strip()
    if len(v) > 1 and v[0] == v[-1] == "'": return v[1:-1].replace("''", "'")
    if len(v) > 1 and v[0] == v[-1] == '"':
        try: return json.loads(v)
        except ValueError: return v[1:-1].replace('\\"', '"')
    return v
def input_items(text):
    """frontmatter 입력 목록의 (행 번호, 항목). 목록이 없으면 None."""
    m = FRONTMATTER.match(text.replace("\r\n", "\n"))
    if not m: return None
    items, inside = [], False
    for i, ln in enumerate(m.group(1).split("\n"), 2):
        if re.match(r"^입력\s*:", ln): inside = True; continue
        if inside and ln.startswith("  - "): items.append((i, yaml_scalar(ln[4:])))
        elif inside: break
    return items if inside else None
def input_files():
    fs = set()
    for g in INPUT_GLOBS: fs.update(rel(f) for f in glob.glob(full(g), recursive=True))
    return sorted(fs)

# ---- 공통 핵심 (lesson-link-fix.py가 불러 쓴다) ----
NO_SEARCH = ("02_product/01_raw", ".git", "node_modules", ".venv", "__pycache__")   # 열지도 않는다(01_raw는 Hard Stop 3)
RECORDS = ("_archive", "01_inbox/conversation_log", "00_daily_worklog", "02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit")  # 기록(Brian 옛 메모리 보관은 폴더 전체, Ji 2026-12-24)
LEDGER = "_vault_setup/이름_장부.md"   # 이름 장부: 옮김·이름 바꿈·지움의 한 곳(2026-12-23, 4단계). 칸: 날짜|옛 경로|새 경로|종류|이유|근거|누가
MOVES = (LEDGER, "_archive/*/옮김표.md")   # 옛 옮김표는 머리말과 포인터만 남지만 다리로 둔다
ROOT_NAME = re.compile(r"^[^\s/|()]+$")   # 장부 옛 경로 칸의 vault 맨 위 파일·폴더(CLAUDE.md, _vscode_linktest 등). 설명이 붙은 이름 행은 안 읽는다
KEPT = [         # (파일 glob, 글자, 범위 "줄"=그 글자가 든 줄 / "파일"=그 글자가 든 파일 전체 / "이름"=그 파일에서 그 파일 이름만(후보 칸), 이유, 결정 출처). Ji가 "둠"으로 정한 것만 더한다
    ("*.html", "경로 안내 (2026-12-22)", "파일", "지난 HTML 보고는 본문을 두고 맨 위 경로 안내 표로 옛 경로와 새 경로를 잇는다", "harness 파일정리 grilling Round 10 Q3"),
    ("02_product/02_course_creation/instructions/05_self-improve/ji_intention_근거표.md", "1-1_draft_v7_잠정최종.md](<../../production/Level_1/1_How_Korean_works/draft/1-1_draft_FINAL.md>) → 같은 날 Ji가 다시 FINAL로", "줄", "이름 바꿈 사건을 설명하는 글(옛 이름 글자로 FINAL을 가리킴, Ji 2026-12-24)", "Ji 2026-12-24 8단계 3묶음(Round 16 '옛 이름 규칙을 설명하는 글은 둠'과 같은 종류)"),
    ("_about/Ji_암묵지.html", "같은 날 다시 FINAL로, 지금은 <code>1-1_draft_FINAL.md</code>", "줄", "이름 바꿈 사건을 설명하는 글(시제를 바꿔 둠)", "Ji 2026-12-24 8단계 3묶음 7번"),
    ("_archive/261221_harness정리/01_inbox/handoff_Hangul-3_ji_edit_다음세션.md", "Hangul-3_draft_v1_ji_edit_완성.md", "이름", "계획만 있던 이름(실제 파일로 만든 적 없음)", "Ji 2026-12-23 6단계(Round 16 '계획만 있던 이름은 둠'과 같은 종류)"),
    ("_archive/261221_harness정리/01_inbox/handoff_Hangul-3_ji_edit_다음세션.md", "Hangul-3_draft_v1_ji_edit_v2.md", "이름", "계획만 있던 이름(실제 파일로 만든 적 없음)", "Ji 2026-12-23 6단계(Round 16 '계획만 있던 이름은 둠'과 같은 종류)"),
    ("_archive/261221_harness정리/01_inbox/handoff_Hangul-3_ji_edit_다음세션.md", "Hangul-3_출처표.md", "이름", "계획만 있던 이름(실제는 self-check/261218_Hangul-3_출처표.md)", "Ji 2026-12-23 6단계(Round 16 '계획만 있던 이름은 둠'과 같은 종류)"),
    ("00_daily_worklog/261219_log/261219_log.md", "Hangul-4_working.md", "이름", "scratchpad 작업 사본(vault 밖)", "Ji 2026-12-23 6단계(Round 16 '계획만 있던 이름은 둠'과 같은 종류)"),
    ("02_product/02_course_creation/production/lesson_plan_input.md", "1-3_outline_v2.md", "이름", "형식 예시 이름", "Ji 2026-12-23 6단계(Round 16 '계획만 있던 이름은 둠'과 같은 종류)"),
    ("02_product/02_course_creation/instructions/05_self-improve/*", "1-1_conti.md", "이름", "production 체계 전 옛 conti(규칙상 old-draft), 12-05 Reboot로 vault 밖", "Ji 2026-12-23 6단계(Round 16 '계획만 있던 이름은 둠'과 같은 종류)"),
    ("02_product/02_course_creation/instructions/05_self-improve/*", "1-1_conti_v2.md", "이름", "production 체계 전 옛 conti(규칙상 old-draft), 12-05 Reboot로 vault 밖", "Ji 2026-12-23 6단계(Round 16 '계획만 있던 이름은 둠'과 같은 종류)"),
    ("02_product/02_course_creation/instructions/05_self-improve/*", "1-1_agent_edit_v4tov5.md", "이름", "11월 기록 파일 이름, 그때 폴더 기록 없음(보관본은 1-1_agent_edit_approach_v4tov5.md로 보임)", "Ji 2026-12-23 6단계(Round 16 '계획만 있던 이름은 둠'과 같은 종류)"),
    ('02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/raw/261205_*_production_guide_*_grilling_agent전체.md', '`02_product/lessons/lessons.md`', '줄', 'lessons.md를 만들자는 안과 만든 사건(12-22에 지움)', "Ji 2026-12-24 8단계 5묶음(Round 16 '계획만 있던 이름은 둠')"),
    ('_archive/261205_레슨제작설계_작업문서정리/_삭제할_문서/261205_production_guide_후속_handoff_prompt.md', '`02_product/lessons/lessons.md`', '줄', 'lessons.md를 만들자는 안(12-22에 지움)', "Ji 2026-12-24 8단계 5묶음(Round 16 '계획만 있던 이름은 둠')"),
    ("00_daily_worklog/261117_log/261117_log.md", "2-1_conti_v2.md](<../../02_product/02_course_creation/production/Level_2/1_은는_이가/draft/2-1_draft_ji_01.md>)", "줄", "이름 바꿈 사건 줄(옛 이름 글자로 지금 판을 가리킴. 지금 이름으로 바꾸면 agent가 _ji 파일을 쓴 것처럼 읽힘)", "Ji 2026-12-24 질문 1"),
    ("00_daily_worklog/261126_log/261126_log.md", "2-1_conti_v2.md](<../../02_product/02_course_creation/production/Level_2/1_은는_이가/draft/2-1_draft_ji_01.md>)", "줄", "이름 바꿈 사건 줄(옛 이름 글자로 지금 판을 가리킴. 지금 이름으로 바꾸면 agent가 _ji 파일을 쓴 것처럼 읽힘)", "Ji 2026-12-24 질문 1"),
    ("02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/raw/261208-10_00d76b6e_대사퀄리티_R1-35_agent전체.md", "1-1_draft_v7_FINAL.md](<../../../../production/Level_1/1_How_Korean_works/draft/1-1_draft_FINAL.md>)", "줄", "이름 바꿈 사건 줄(옛 이름 글자로 지금 판을 가리킴. 지금 이름으로 바꾸면 agent가 _ji 파일을 쓴 것처럼 읽힘)", "Ji 2026-12-24 질문 1"),
    ("02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/raw/261208-10_00d76b6e_대사퀄리티_R1-35_agent질문.md", "1-1_draft_v7_FINAL.md](<../../../../production/Level_1/1_How_Korean_works/draft/1-1_draft_FINAL.md>)", "줄", "이름 바꿈 사건 줄(옛 이름 글자로 지금 판을 가리킴. 지금 이름으로 바꾸면 agent가 _ji 파일을 쓴 것처럼 읽힘)", "Ji 2026-12-24 질문 1"),
    ("00_daily_worklog/261127_log/261127_log.md", "`_archive/instruction_old_20261120/`를 실제 폴더명", "줄", "이름 바꿈 사건 줄(옛 폴더 이름을 지금 이름으로 고쳐 달라는 요청. 바꾸면 같은 이름을 같은 이름으로 고친 글이 됨)", "Ji 2026-12-24 옛자료 총점검 질문 2"),
    ("02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/261212_brian_dwight_계획.md", "Brian 작업 폴더는 `.claude/agent-memory/brian/dwight/`", "줄", "이름 바꿈 사건 줄(→ 바뀜이 바로 이 폴더를 옮긴 일. 지금 이름으로 바꾸면 옮기기 전과 뒤가 같아 보임)", "Ji 2026-12-24 옛자료 총점검(질문 2와 같은 종류)"),
    ("02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/261212_brian_dwight_계획.md", "Brian용 dwight index(`.claude/agent-memory/dwight/dwight.md`)는 정의 파일과 이름이 겹치고", "줄", "이름 바꿈 사건 줄(옛 이름 dwight.md가 겹쳤다는 것이 옮긴 까닭)", "Ji 2026-12-24 옛자료 총점검(질문 2와 같은 종류)"),
    ("02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/brian_walkthru_v2.md", "Brian용 index `.claude/agent-memory/dwight/dwight.md`", "줄", "이름 바꿈 사건 줄(이름이 dwight.md인 파일이 둘이었다는 기록)", "Ji 2026-12-24 옛자료 총점검(질문 2와 같은 종류)"),
    ("02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/1213_대사퀄리티 지속개선 grilling.md", "계획서 81행의 `01_inbox/omni_provider.md`는 원래 없는 파일", "줄", "옛 자리에 파일이 없었다는 판단 줄(12-13엔 이미 03_tech로 옮긴 뒤. 지금 이름으로 바꾸면 지금 파일이 없다는 말이 됨)", "Ji 2026-12-24 옛자료 총점검(질문 2와 같은 종류)"),
]
def kept_line(f, ln, txt=None):
    """KEPT "줄"(그 글자가 든 줄)이나 "파일"(그 글자가 든 파일 전체)에 드는가. "이름" 범위는 lesson-link-fix 후보 칸만 쓴다."""
    return any(fnmatch.fnmatch(f, g) and (sc == "줄" and k in ln or sc == "파일" and k in (txt if txt is not None else read(f))) for g, k, sc, *_ in KEPT)
def is_moves(f): return any(fnmatch.fnmatch(f, g) for g in MOVES)
# 다리: 옛 이름을 일부러 남기는 자리. 규칙 문장은 이름_장부.md 머리말에 있고 여기는 그것을 코드로 옮긴 것이다.
BRIDGE_DIRS = ("02_product/12-21_audit",)
BRIDGE_LINE = re.compile(r"옛\s?이름|처음 이름")       # 레슨 인덱스 행과 frontmatter 메모의 "옛이름/처음 이름" 칸에서만 다리(장부 머리말)
NAME_NOTE = BRIDGE_LINE   # 다리 밖에서 이 낱말이 든 줄은 이름이 바뀐 일을 적은 글: 옛 이름은 두고(흔적으로 고치지 않음) 링크 모양만 고친다(장부 머리말)
QUOTE_BRIDGE = re.compile(r"^(?:\.md)?`?\s?\[= ")                    # Ji 원문 인용 뒤 " [= 지금 이름]"
GENERIC_MIN = 3        # 이 수 이상 같은 이름이 있으면(SKILL.md 같은) 부모 폴더가 맞아야 그 파일로 본다
def under(r, prefixes): return any(r == p or r.startswith(p + "/") for p in prefixes)
def walk(skip=NO_SEARCH, exts=None):
    """vault 파일의 상대 경로. skip 아래 폴더는 들어가지 않는다."""
    for d, dirs, names in os.walk(ROOT):
        dirs[:] = sorted(x for x in dirs if not under(rel(os.path.join(d, x)), skip))
        for n in sorted(names):
            if exts is None or n.endswith(exts): yield rel(os.path.join(d, n))
def read(r): return open(full(r), encoding="utf-8", errors="replace", newline="").read()
def ledger_row(ln):
    """장부(7칸)·옛 옮김표(3칸) 한 줄 → (옛 경로, 새 경로, 이유) 또는 None. 쓰는 쪽(record, move)도 쓰기 전에 이것으로 다시 읽어 본다."""
    c = [x.strip() for x in ln.strip().strip("|").split(" | ")] if ln.startswith("| ") and ln.rstrip().endswith("|") else []
    old, new, why = (c[1], c[2], c[4]) if len(c) == 7 else (c[0], c[1], c[2]) if len(c) == 3 else ("", "", "")
    return (old, new, why) if ("/" in old or ROOT_NAME.match(old)) and old != "옛 경로" else None
def moves():
    """장부(7칸)와 옛 옮김표(3칸) 행 [(옛 경로, 새 경로, 이유)]. 지움은 새 경로 칸이 "("로 시작. 새 경로의 {레슨}은 그대로 둔다."""
    return [r for p in [x for g in MOVES for x in sorted(glob.glob(full(g)))] for ln in open(p, encoding="utf-8").read().split("\n") for r in [ledger_row(ln)] if r]
def old_paths(): return [o for o, _, _ in moves()]
def gone_paths(): return [o.rstrip("/") for o, n, _ in moves() if n.startswith("(")]   # 새 경로 칸이 "(삭제 ..." 인 행
def moved_to(tgt, mv):
    """대상이 옮김표의 옛 경로(파일 또는 폴더 아래)면 새 자리."""
    for old, new, _ in mv:
        o, n = old.rstrip("/"), new.split(" ")[0].rstrip("/")
        if new.startswith("("): continue
        if tgt == o: return n
        if old.endswith("/") and tgt.startswith(o + "/"): return n + "/" + tgt[len(o) + 1:]
    return None
def moved_from(p, mv, depth=6):
    """지금 경로 p가 장부에서 거쳐 온 옛 자리들(가까운 것부터). 폴더째 옮긴 행도 따라간다."""
    out, frontier = [], [p]
    for _ in range(depth):
        nxt = []
        for q in frontier:
            for old, new, _ in mv:
                if new.startswith("("): continue
                o, n = old.rstrip("/"), new.split(" ")[0].rstrip("/")
                if q == n: nxt.append(o)
                elif old.endswith("/") and q.startswith(n + "/"): nxt.append(o + "/" + q[len(n) + 1:])
        frontier = [x for x in dict.fromkeys(nxt) if x not in out and x != p]; out += frontier
        if not frontier: break
    return out
def old_names():
    """옛 이름 → 지금 이름. paths: 옛 경로 → 새 경로, names: 옛 파일 이름 → 새 파일 이름. 장부(옛 옮김표 포함)에서만 읽는다(frontmatter 옛이름은 2026-12-23 장부로 옮기고 없앰)."""
    paths, names, seen = {}, {}, {}
    for old, new, _ in moves():
        n = new.split(" ")[0].rstrip("/")
        if new.startswith("("): continue
        paths[old.rstrip("/")] = n
        bo, bn = os.path.basename(old.rstrip("/")), os.path.basename(n)
        if old.endswith("/") or bo == bn or "{" in bn: continue    # 폴더 이름(after_대사_guide 등)은 흔해서 이름 대응을 만들지 않는다. 경로 대응(paths)만
        seen.setdefault(bo, set()).add(bn); names.setdefault(bo, bn)
    return paths, {k: v for k, v in names.items() if len(seen[k]) == 1}   # 한 이름이 둘 이상으로 갔으면 이름만으로는 못 정한다
def chain(key, d, mv=()):
    """옛 → 새 → 더 새를 끝까지 따라간 이름. mv(옮김표 행)를 주면 폴더째 옮긴 행도 따라간다. 표에 없으면 None."""
    seen, k = set(), key
    while k not in seen:
        seen.add(k); n = d.get(k) or (moved_to(k, mv) if mv else None)
        if not n or "{" in n: break
        k = n
    return None if k == key else k
def drop_anchor(base, p):
    """#뒤는 앞 안 링크로 본다. 단 파일 이름에 #이 든 경우(예: "Part#1.md")는 그대로 둔다."""
    if "#" in p and not os.path.exists(os.path.normpath(os.path.join(base, unquote(p)))): p = p.split("#")[0]
    return p
ABS = re.compile(r"^/?[A-Za-z]:/|^/")
def target(src, raw):
    """링크에 적힌 글 → (vault 상대 대상, 꼬리, 모양). 꼬리 = ':NN' 또는 '#앵커', 모양 = '' / 'abs'(절대경로). 바깥 링크는 None."""
    p = unquote(raw.strip().strip("<>")).replace("\\", "/")
    if not p or re.match(r"^[a-z][a-z0-9+.-]*:(?!/)|^(https?|mailto|file):", p, re.I) and not ABS.match(p): return None
    tail, kind = "", ""
    m = re.match(r"^(.*\.\w+):(\d+)$", p)
    if m: p, tail = m.group(1), ":" + m.group(2)
    if ABS.match(p):
        r = ROOT.replace("\\", "/").rstrip("/") + "/"
        if not p.lower().lstrip("/").startswith(r.lower()): return None
        p, kind = p.lstrip("/")[len(r):], "abs"
        base = ROOT
    else: base = full(os.path.dirname(src))
    q = drop_anchor(base, p)
    tail = p[len(q):] + tail
    if not q: return None
    return rel(os.path.normpath(os.path.join(base, q))), tail, kind
def name_index(skip=NO_SEARCH):
    """파일·폴더 이름 -> 지금 있는 곳들."""
    idx = defaultdict(list)
    for d, dirs, names in os.walk(ROOT):
        dirs[:] = [x for x in dirs if not under(rel(os.path.join(d, x)), skip)]
        for n in names + dirs: idx[n].append(rel(os.path.join(d, n)))
    return idx
def find_target(tgt, written, idx, olds, mv, src=None):
    """깨진 대상의 지금 자리: (경로 또는 None, 방법, 후보들).
    사다리: 옛 이름 사슬(장부) → 링크를 쓴 파일의 옮기기 전 자리, vault 맨 위 기준으로 다시 읽기(그대로 있거나 장부 사슬) → 적힌 경로의 꼬리 일치(깊이) → 이름 하나 → 이름 여럿 점수 → 없음."""
    paths, names = olds
    via = chain(tgt, paths, mv)
    if via and "{" not in via and os.path.exists(full(via)): return via, "옛 이름", [via]
    w = written.replace("\\", "/")
    alts = [(os.path.normpath(os.path.join(os.path.dirname(o), w)).replace("\\", "/"), "옮기기 전 자리") for o in (moved_from(src, mv) if src else [])]
    if not w.startswith(("../", "/")) and not ABS.match(w): alts.append((re.sub(r"^\./", "", w).rstrip("/"), "맨 위 기준"))
    for a, how in alts:
        if a.startswith("..") or a == tgt: continue
        if os.path.exists(full(a)): return a, how, [a]
        v = chain(a, paths, mv)
        if v and "{" not in v and os.path.exists(full(v)): return v, how + "·옛 이름", [v]
    b = os.path.basename(tgt); nb = chain(b, names) or b
    cands = [c for c in idx.get(nb, []) if os.path.exists(full(c))]
    if nb != b and len(cands) == 1: return cands[0], "옛 이름", cands
    s = re.sub(r"^(\.\./)+|^\./", "", written.replace("\\", "/")).rstrip("/")
    if nb != b: s = s[:-len(b)] + nb if s.endswith(b) else s
    tail = [c for c in cands if c == s or c.endswith("/" + s)]
    if len(tail) == 1: return tail[0], "깊이", cands
    generic = len(cands) >= GENERIC_MIN
    if len(cands) == 1 and not generic: return cands[0], "이름 하나", cands
    par, segs = (s.split("/")[-2:-1] or [""])[0], set(s.split("/"))
    score = lambda c: (bool(par) and c.split("/")[-2:-1] == [par], len(segs & set(c.split("/"))), not under(c, RECORDS))
    ranked = sorted(cands, key=score, reverse=True)
    if len(ranked) > 1 and score(ranked[0]) > score(ranked[1]) and (score(ranked[0])[0] or not generic):
        return ranked[0], "이름 점수", cands
    for ns in NO_SEARCH:      # 01_raw 등은 목록을 찾지 않고, 적힌 꼬리가 그 아래 한 경로로 있는지만 본다
        for cand in (s, (os.path.dirname(ns) + "/" + s).lstrip("/")):
            if under(cand, (ns,)) and os.path.exists(full(cand)): return cand, "깊이", []
    return None, "애매" if cands else "없음", cands
_FM = {}
def fm_lines(f):
    """그 파일 frontmatter 안의 줄들(파일이 바뀌면 다시 읽는다)."""
    try: st = os.stat(full(f))
    except OSError: return frozenset()
    k = (full(f), st.st_mtime_ns, st.st_size)
    if k not in _FM:
        m = FRONTMATTER.match(read(f).replace("\r\n", "\n")); _FM[k] = frozenset(m.group(1).split("\n")) if m else frozenset()
    return _FM[k]
def is_bridge(f, line, end=None):
    """다리면 True: 다리 폴더, 옮김표 파일, 레슨 인덱스와 frontmatter의 "옛이름/처음 이름" 칸, 이름 바로 뒤 " [= ]"(장부 머리말). 다른 글의 "옛 이름" 낱말은 다리가 아니다."""
    if under(f, BRIDGE_DIRS) or is_moves(f): return True
    if BRIDGE_LINE.search(line) and ((f.startswith(PROD + "/") and is_lesson_index(f)) or line.rstrip("\r") in fm_lines(f)): return True
    return end is not None and bool(QUOTE_BRIDGE.match(line[end:end + 40]))

MDL = re.compile(r"\[((?:[^\[\]\n]|\[[^\[\]\n]*\])*)\]\((<[^>\n]+>|(?!<)(?:[^\s()\\]|\\.|\((?:[^\s()\\]|\\.)*\))+)\)")   # 마크다운 링크: 1 글자(짝 맞는 [ ]는 한 겹까지, "[= [x](y)]"의 안쪽만 링크), 2 대상
def needs_wrap(t):
    """VS Code needsAngleBracketLink(vscode-markdown-languageservice src/util/mdLinks.ts)와 같은 판정: < 로 시작, 공백·제어 문자, 짝 안 맞는 괄호."""
    if t.startswith("<") or re.search(r"[\s\x00-\x1f\x7f]", t): return True
    n = 0
    for i, ch in enumerate(t):
        if ch in "()" and (i == 0 or t[i - 1] != "\\"):
            n += 1 if ch == "(" else -1
            if n < 0: return True
    return n != 0
def dest(path, src_dir, tail=""):
    """링크 쓰는 법 하나(Ji 2026-12-25): vault 경로 path를 src_dir 안 문서에서 가리키는 링크 대상 글자.
    VS Code가 파일을 옮길 때 쓰는 글자(rename.ts getLinkRenameEdit, path.ts computeRelativePath)와 같다: 상대 경로, 한글과 제목 글자 그대로, ./ 없음,
    needs_wrap이면 감쌈. 다른 점 둘: 파일 이름의 #은 %23(그대로 쓰면 앵커로 잘린다), 폴더는 끝에 /(장부와 같게. VS Code는 폴더를 옮길 때 끝 / 없이 쓰고, 그 폴더 안 ../ 링크는 %로 바꿔 쓴다: fileRename.ts). tail = '#제목 글자' 또는 ':NN'."""
    p = os.path.relpath(full(path), full(src_dir)).replace("\\", "/").replace("#", "%23") + ("/" if os.path.isdir(full(path)) and not tail.startswith("/") else "") + tail
    return "<" + re.sub(r"([<>])", r"\\\1", p) + ">" if needs_wrap(p) else p
CODE = re.compile(r"`[^`\n]*`")
def md_lines(txt):
    """울타리 코드(```)를 같은 길이 빈칸으로 가린 줄 목록. 줄 번호와 자리가 그대로다."""
    return re.sub(r"```.*?```", lambda m: re.sub(r"[^\n]", " ", m.group(0)), txt, flags=re.S).split("\n")
def code_free(mk):
    """백틱 코드를 앞에서부터 짝지어 같은 길이 빈칸으로. 자리는 그대로라, 글자는 늘 원래 줄에서 같은 자리로 읽는다(가린 글을 쓰면 글이 지워진다: 2026-12-24 04_marketing 47행)."""
    return CODE.sub(lambda m: " " * len(m.group(0)), mk)
def md_links(txt):
    """마크다운 링크 읽기 하나: link_check와 lesson-link-fix가 이것으로 읽는다(2026-12-24 근본 원인 (2)). (행, 원래 줄, MDL match) 목록.
    match는 코드 가린 줄에서 찾은 것이라 자리만 쓰고, 글자는 원래 줄[m.start(k):m.end(k)]로 읽는다."""
    raw = txt.split("\n")
    return [(i, raw[i - 1], m) for i, mk in enumerate(md_lines(txt), 1) for m in MDL.finditer(code_free(mk))]
def grp(ln, m, k=0): return ln[m.start(k):m.end(k)]
INBOX_OK = ("01_inbox/01_inbox.md", "01_inbox/conversation_log", "01_inbox/")
def main():
    broken, inbox, stale = [], [], []
    olds = old_paths()
    for f in live_files():
        txt = open(full(f), encoding="utf-8").read()
        found = {}
        for i, raw, m in md_links(txt): found.setdefault(i, []).append(grp(raw, m, 2))
        for i, ln in enumerate(md_lines(txt), 1):      # 울타리 코드 안은 빈칸(옛 경로도 안 찾는다)
            for tg in found.get(i, ()):
                p = drop_anchor(full(os.path.dirname(f)), tg.strip("<>"))
                if not p or p.startswith(("http", "mailto")): continue
                tgt = os.path.normpath(os.path.join(ROOT, os.path.dirname(f), unquote(p)))
                if not os.path.exists(tgt): broken.append(f"{f}:{i}  {p}")
                r = rel(tgt)
                if r.startswith("01_inbox") and not (r == "01_inbox" or r.startswith(INBOX_OK[:2])): inbox.append(f"{f}:{i}  {p}")
            for o in (() if is_moves(f) or kept_line(f, ln, txt) else olds):   # 장부는 옛 경로를 적는 곳, KEPT 줄은 Ji가 둔 곳
                if re.search(r"(?<![\w/])" + re.escape(o), ln): stale.append(f"{f}:{i}  {o}")
    inputs = []
    for f in input_files():
        items = input_items(open(full(f), encoding="utf-8").read())
        if items is None: inputs.append(f"{f}:1  frontmatter 입력 목록 없음"); continue
        for i, ln in items:
            for m in MDL.finditer(ln):
                p = drop_anchor(full(os.path.dirname(f)), m.group(2).strip("<>"))
                if p and not p.startswith(("http", "mailto")) and not os.path.exists(os.path.normpath(os.path.join(ROOT, os.path.dirname(f), unquote(p)))):
                    inputs.append(f"{f}:{i}  {p}")
    empty = empty_globs()
    for name, items in (("0. 한 파일과도 맞지 않는 GLOB", empty), ("1. 깨진 링크", broken), ("2. inbox 안 파일을 가리키는 링크", inbox), ("3. 옛 경로가 남은 곳", stale), ("4. 깨진 입력 링크", inputs)):
        print(f"{name}: {len(items)}")
        for it in items[:60]: print("   ", it)
    print(f"살아 있는 문서 {len(live_files())}개를 봤다.")
    sys.exit(1 if (empty or broken or inbox or stale or inputs) else 0)
if __name__ == "__main__": main()
