"""레슨 draft 작업 도구. production_guide_v2.md Step 5, Step 6에서 쓴다.

strip: 청자 Agent에게 넘길 사본을 만든다. HTML 주석(작업 메모)과 화면 지시 블록을 지운다.
       화면 텍스트 블록과 # 제목은 남긴다(학생에게 보이는 것).
diff:  두 판의 대사를 문단과 문장 단위로 비교한다. --log를 주면 바뀐 문장 중
       edit_log에 없는 것을 찾아 알린다.
curriculum: 청자에게 넘길 레슨 주제 시트 사본을 만든다. Curriculum Map V8의
       lesson_topic_agent 시트에서 이 레슨과 바로 앞뒤 레슨은 A~F열, 나머지 레슨은
       A~D열(번호와 제목)만 뽑는다(production_guide_v2 Step 5-1, 2026-11-27 Ji 결정).
       <레슨>은 "레벨-레슨" 형식이다(예: 1-2).

사용:
  py -3 .claude/scripts/draft_tools.py strip <draft.md> <출력.md>
  py -3 .claude/scripts/draft_tools.py diff <앞 판.md> <새 판.md> [--log <edit_log.md>]
  py -3 .claude/scripts/draft_tools.py curriculum <레슨> <출력.md>
"""

import difflib
import re
import sys
from pathlib import Path

CURRICULUM_XLSX = Path(__file__).resolve().parents[2] / "02_product/02_course_creation/00_curriculum_and_index/Korean Course Curriculum Map_V8.xlsx"
TOPIC_SHEET = "lesson_topic_agent"
FOCUS_COLUMNS = "ABCDEF"
LIST_COLUMNS = "ABCD"

COMMENT = re.compile(r"<!--.*?-->", re.S)
SENTENCE_END = re.compile(r"(?:(?<=[.!?])|(?<=[.!?][\"']))\s+(?=\S)")


def read(path):
    return Path(path).read_text(encoding="utf-8")


def strip_text(text):
    text = COMMENT.sub("", text)
    out, block = [], []

    def flush():
        if block and "화면 지시" not in block[0]:
            out.extend(block)
        block.clear()

    for line in text.splitlines():
        if line.lstrip().startswith(">"):
            block.append(line)
            continue
        flush()
        out.append(line.rstrip())
    flush()
    result = "\n".join(out)
    result = re.sub(r"\n{3,}", "\n\n", result).strip() + "\n"
    return result


def paragraphs(text):
    """대사 문단만 뽑는다. 제목, 화면 텍스트 블록, 빈 줄은 뺀다."""
    paras = []
    for chunk in re.split(r"\n\s*\n", strip_text(text)):
        chunk = chunk.strip()
        if not chunk or chunk.startswith("#") or chunk.startswith(">"):
            continue
        paras.append(" ".join(chunk.split()))
    return paras


def sentences(para):
    return [s.strip() for s in SENTENCE_END.split(para) if s.strip()]


def norm(s):
    s = s.replace("’", "'").replace("“", '"').replace("”", '"')
    return " ".join(s.split()).lower()


def diff(old_path, new_path, log_path=None):
    old_s = [s for p in paragraphs(read(old_path)) for s in sentences(p)]
    new_s = [s for p in paragraphs(read(new_path)) for s in sentences(p)]
    matcher = difflib.SequenceMatcher(a=[norm(s) for s in old_s], b=[norm(s) for s in new_s], autojunk=False)
    changes = []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        changes.append((tag, old_s[i1:i2], new_s[j1:j2]))

    log = norm(read(log_path)) if log_path else None
    missing = 0
    for n, (tag, olds, news) in enumerate(changes, 1):
        label = {"replace": "바뀜", "delete": "삭제", "insert": "추가"}[tag]
        print(f"\n[{n}] {label}")
        for s in olds:
            print(f"  - {s}")
        for s in news:
            print(f"  + {s}")
        if log is not None:
            for s in olds + news:
                probe = norm(s)[:60]
                if probe and probe not in log:
                    missing += 1
                    print(f"  ! edit_log에 없음: {s[:80]}")
    print(f"\n바뀐 곳 {len(changes)}개 (앞 판 문장 {len(old_s)}개, 새 판 문장 {len(new_s)}개)")
    if log is not None:
        print(f"edit_log에 없는 문장 {missing}개")
    return missing


def _cell_text(v):
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v)


def _sheet_rows(xlsx_path, sheet_name):
    """xlsx 시트의 행을 {열 문자: 값} 목록으로 읽는다. 빈 칸은 ""다.
    엑셀 표준 읽기 도구 openpyxl을 쓴다(2026-12-03 Ji 승인). 전에 쓰던 직접 만든 파서는 빈 칸에 다음 칸 값을 넣는 버그가 있었다."""
    from openpyxl import load_workbook
    from openpyxl.utils import get_column_letter
    wb = load_workbook(xlsx_path, read_only=True, data_only=True)
    try:
        return [{get_column_letter(i + 1): _cell_text(v) for i, v in enumerate(row)}
                for row in wb[sheet_name].iter_rows(values_only=True)]
    finally:
        wb.close()


def curriculum(lesson, out_path):
    rows = _sheet_rows(CURRICULUM_XLSX, TOPIC_SHEET)

    def cell(r, c):
        return " ".join(r.get(c, "").replace("|", "/").split())

    header = rows[0]
    lessons = [r for r in rows[1:] if any(cell(r, c) for c in LIST_COLUMNS)]
    level, num = lesson.split("-", 1)
    idx = [i for i, r in enumerate(lessons) if cell(r, "B") == level and cell(r, "C") == num]
    if len(idx) != 1:
        print(f"레슨 {lesson}을(를) 시트 B·C열에서 하나로 찾지 못했다({len(idx)}개).")
        return 1
    i = idx[0]
    focus = lessons[max(i - 1, 0): i + 2]

    def table(rs, cols):
        out = ["| " + " | ".join(cell(header, c) for c in cols) + " |", "|" + "---|" * len(cols)]
        out += ["| " + " | ".join(cell(r, c) for c in cols) + " |" for r in rs]
        return out

    lines = ["# Course curriculum", "",
             f"## This lesson ({lesson}) and the lessons right before and after it", ""]
    lines += table(focus, FOCUS_COLUMNS)
    lines += ["", "## All lessons in order", ""]
    lines += table(lessons, LIST_COLUMNS)
    Path(out_path).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"저장: {out_path} (앞뒤 포함 {len(focus)}행 A~F, 전체 {len(lessons)}행 A~D)")
    return 0


def main(argv):
    if len(argv) >= 3 and argv[0] == "curriculum":
        return curriculum(argv[1], argv[2])
    if len(argv) >= 3 and argv[0] == "strip":
        Path(argv[2]).write_text(strip_text(read(argv[1])), encoding="utf-8")
        print(f"저장: {argv[2]}")
        return 0
    if len(argv) >= 3 and argv[0] == "diff":
        log = argv[argv.index("--log") + 1] if "--log" in argv else None
        missing = diff(argv[1], argv[2], log)
        return 1 if missing else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
