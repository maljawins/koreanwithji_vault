"""vault 링크 검사 (2026-12-14, 셀프 지속개선 grilling Round 9 Q2·Round 10 Q2).

살아 있는 문서만 본다. 기록(01_raw, brian/raw, _archive, conversation_log, worklog, 지난 보고와 지시서)은 보지 않는다.
검사 셋:
  1. 깨진 링크 0 (markdown 링크의 대상 파일·폴더가 있어야 함)
  2. inbox를 가리키는 링크는 01_inbox.md와 conversation_log만
  3. 옮김표의 옛 경로가 살아 있는 문서에 남지 않음 (백틱, 링크, 맨글자 모두)
  4. 레슨 산출물(draft, 지시서, 예측 목록, 협업 보고) 머리의 "입력:" 줄 링크가 깨지지 않음
     (링크 사슬, dwight_guide §4. 본문은 보지 않는다, 빌드 전 점검 해야 6)
쓰는 법: python -I .claude/scripts/link_check.py  (vault 맨 위에서)
"""
import os, re, glob, sys
from urllib.parse import unquote
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
def rel(p): return os.path.relpath(p, ROOT).replace("\\", "/")
D = "02_product/02_course_creation"; S = "02_product/셀프지속개선계획"
GLOBS = ["CLAUDE.md", "master_index.md", "01_inbox/01_inbox.md", "02_product/02_product.md", "02_product/lessons/lessons.md",
         "03_tech/03_tech.md", "03_tech/tech_expl.md", "04_marketing/04_marketing.md", "05_teaching/05_teaching.md",
         "00_daily_worklog/00_daily_worklog.md", "_about/*.md", "_vault_setup/*.md", D + "/*.md", D + "/instructions/*.md",
         D + "/instructions/재료/*.md", D + "/00_curriculum_and_index/*.md", D + "/production/lesson_plan_input.md", S + "/*.md",
         ".claude/agents/*.md", ".claude/agent-memory/brian/MEMORY.md", ".claude/agent-memory/brian/brian_guide.md",
         ".claude/agent-memory/brian/decisions.md", ".claude/agent-memory/brian/16_handoff_Brian_세션.md", ".claude/agent-memory/dwight/MEMORY.md", ".claude/agent-memory/dwight/dwight_guide.md",
         ".claude/skills/ji-script-writing/SKILL.md", ".claude/skills/ji-system-design/SKILL.md", ".claude/skills/grilling/SKILL.md",
         ".claude/skills/vault-day-close/SKILL.md", ".claude/skills/curriculum-update/SKILL.md"]
def live_files():
    fs = set()
    for g in GLOBS: fs.update(rel(f) for f in glob.glob(os.path.join(ROOT, g)))
    for d, _, names in os.walk(os.path.join(ROOT, D, "production")):
        for n in names:
            if n == os.path.basename(d) + ".md": fs.add(rel(os.path.join(d, n)))
    return sorted(fs)
INPUT_GLOBS = [D + "/production/*/*/draft/*.md", D + "/production/*/*/outline/*.md", ".claude/agent-memory/dwight/for_dwight/*.md",
               ".claude/agent-memory/brian/revisions/*/*.md", ".claude/agent-memory/brian/reports/*.md",
               ".claude/agent-memory/dwight/reports/*.md"]
INPUT_LINE = re.compile(r"^\W*입력\W*:")
def input_files():
    fs = set()
    for g in INPUT_GLOBS: fs.update(rel(f) for f in glob.glob(os.path.join(ROOT, g)))
    return sorted(fs)
def old_paths():
    t = open(os.path.join(ROOT, "_archive/261214_세션기록정리/옮김표.md"), encoding="utf-8").read()
    return [m.group(1).strip() for m in re.finditer(r"^\| ([^|]+?) \| [^|]+ \| [^|]+ \|$", t, re.M) if "/" in m.group(1)]
MDL = re.compile(r"\[[^\]\n]*\]\((<[^>\n]+>|[^)\s\n]+)\)")
INBOX_OK = ("01_inbox/01_inbox.md", "01_inbox/conversation_log", "01_inbox/")
def main():
    broken, inbox, stale = [], [], []
    olds = old_paths()
    for f in live_files():
        txt = open(os.path.join(ROOT, f), encoding="utf-8").read()
        body = re.sub(r"```.*?```", "", txt, flags=re.S)
        for i, ln in enumerate(body.split("\n"), 1):
            code_free = re.sub(r"`[^`\n]*`(?!\]\()", "", ln)
            for m in MDL.finditer(code_free):
                p = m.group(1).strip("<>").split("#")[0]
                if not p or p.startswith(("http", "mailto")): continue
                tgt = os.path.normpath(os.path.join(ROOT, os.path.dirname(f), unquote(p)))
                if not os.path.exists(tgt): broken.append(f"{f}:{i}  {p}")
                r = rel(tgt)
                if r.startswith("01_inbox") and not (r == "01_inbox" or r.startswith(INBOX_OK[:2])): inbox.append(f"{f}:{i}  {p}")
            for o in olds:
                if re.search(r"(?<![\w/])" + re.escape(o), ln): stale.append(f"{f}:{i}  {o}")
    inputs = []
    for f in input_files():
        for i, ln in enumerate(open(os.path.join(ROOT, f), encoding="utf-8").read().split("\n")[:30], 1):
            if not INPUT_LINE.match(ln): continue
            for m in MDL.finditer(re.sub(r"`[^`\n]*`(?!\]\()", "", ln)):
                p = m.group(1).strip("<>").split("#")[0]
                if p and not p.startswith(("http", "mailto")) and not os.path.exists(os.path.normpath(os.path.join(ROOT, os.path.dirname(f), unquote(p)))):
                    inputs.append(f"{f}:{i}  {p}")
    for name, items in (("1. 깨진 링크", broken), ("2. inbox 안 파일을 가리키는 링크", inbox), ("3. 옛 경로가 남은 곳", stale), ("4. 깨진 입력 링크", inputs)):
        print(f"{name}: {len(items)}")
        for it in items[:60]: print("   ", it)
    print(f"살아 있는 문서 {len(live_files())}개를 봤다.")
    sys.exit(1 if (broken or inbox or stale or inputs) else 0)
if __name__ == "__main__": main()
