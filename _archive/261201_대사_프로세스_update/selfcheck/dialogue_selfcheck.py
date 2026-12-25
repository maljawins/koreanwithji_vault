#!/usr/bin/env python3
"""대화창 대사 제안의 셀프 검증 감시 hook. production_guide_v2.md Step 7.

왜: Ji가 ji_edit를 고치며 대화창에서 수정안을 요청할 때, 쓴 Agent가 대사_guide 순서
    (§0 이 자리의 일 → §1 문장별 의도 → 표현 → §9 앞뒤 이어 듣기)를 건너뛰고 표현부터 고친
    제안이 Ji에게 나갔다(01_inbox/대사_실수기록_261128.md). draft_selfcheck.py는
    `_draft_vN.md` 파일 수정만 보고 대화창 제안과 `_ji_edit.md`는 보지 않는다.

UserPromptSubmit: 세션 상태를 비우고, 프롬프트에 대사 작업 신호가 있으면 검증 형식을 알린다.
PreToolUse: 대사 작업 신호가 있는 턴에 humanizer를 표시 전용 지시(MARK_ONLY) 없이 부르면 막는다.
    humanizer 스킬 본문은 표시 → 고친 초안 → 최종본까지 시킨다. 고친 문장이 만들어지면
    대사_guide로 판정하기 전에 그쪽으로 끌려가므로, 고친 문장이 생기기 전에 막는다.
PostToolUse: 이번 턴에 Read한 레슨 파일, Write/Edit한 draft·ji_edit, 표시 전용으로 부른 humanizer를 적어 둔다.
Stop: 마지막 답변(last_assistant_message)에 대사 제안이 있으면 `## 셀프 검증` 섹션을 본다.
    1. 여덟 칸이 다 있는가
    2. "읽은 판"이 이번 턴에 실제로 Read한 파일인가(Ji가 실시간으로 고치는 파일이라)
    3. 제안 문장의 작은 말(연결어·한정어·지시어, 대사_guide §4)이 "작은 말" 칸에 전부 있는가
    4. humanizer 스킬을 이번 턴에 표시 전용으로 실제로 불렀는가. "humanizer" 칸에서 표시(humanizer §N)마다
       "의도 대조"(이 표시대로 바꾸면 "문장별 의도" 칸에 적은 의도가 더 잘 이뤄지나, 깨지나)와
       대사_guide § 판정이 붙었는가, 표시가 없으면 "표시 없음"이라고 적었는가.
       판정의 잣대가 humanizer가 아니라 앞에서 먼저 정한 문장의 의도(대사_guide §1)가 되게 하려는 것이다.
       humanizer는 표시까지만 쓰는 수단이다. 판정과 수정은 대사_guide로 한다
       (대사_guide §0 셋째 항목과 §3 humanizer 항목, production_guide_v2 Step 6-4).
       그래서 humanizer 칸은 앞 단계 칸들 뒤, 마지막 칸 바로 앞에 둔다.
    빠진 것이 있으면 답변 종료를 한 번 막고, 두 번째는 경고만 한다.

대사 제안으로 보는 것: 섹션 밖, 코드 블록 밖의 `>` 인용 줄 중 영어 단어 5개 이상,
    또는 따옴표 안 영어 8단어 이상. 이번 턴에 draft·ji_edit를 고쳤으면 섹션을 요구한다.
    원문 인용일 뿐이면 섹션에 그 문장과 "원문 인용, 제안 아님"을 한 줄로 적으면 빠진다.

한계(2026-11-28 Ji 결정, 독립 검토자 없이 셀프 검증): 이 hook은 점검을 했는지, 작은 말을
    빠뜨리지 않았는지만 본다. 판단이 맞았는지는 못 본다(대사_guide §9 마지막 항목 참조).
SMALL_WORDS는 쓰기 규칙이 아니라 점검 대상을 찾는 그물이다(대사_guide §8).
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
LESSONS = ROOT / "02_product" / "lessons"
STATE_DIR = (
    Path(tempfile.gettempdir())
    / "koreanwithji-claude-hooks"
    / hashlib.sha256(str(ROOT).encode("utf-8")).hexdigest()[:16]
    / "dialogue_selfcheck"
)
EDIT_NAME = re.compile(r"^\d+-\d+_draft_v\d+(_ji_edit)?\.md$")
READ_TOOLS = {"Read"}
EDIT_TOOLS = {"Write", "Edit", "MultiEdit"}
SKILL_TOOLS = {"Skill"}

SECTION = re.compile(r"^#{2,3}\s*셀프 검증", re.M)
FIELDS = ["읽은 판", "이 자리의 일", "문장별 의도", "작은 말", "앞뒤 이어 듣기", "파급", "humanizer", "점검으로 바꾼 것"]
EXEMPT = "원문 인용, 제안 아님"
HUMANIZER_FLAG = re.compile(r"humanizer\s*§\s*\d+", re.I)
GUIDE_JUDGMENT = re.compile(r"대사_guide\s*§\s*\d")
INTENT_CHECK = "의도 대조"
NO_FLAG = "표시 없음"
MARK_ONLY_KEY = "표시 전용"
MARK_ONLY = (
    "표시 전용: How to work 1번(Mark the tells)만 한다. 걸린 말과 패턴 번호(§N)만 돌려준다. "
    "2~4번(draft, check, final)은 하지 않고 고친 문장은 하나도 만들지 않는다. 대상 문장: "
)

# 대사_guide §4와 lesson-listener 렌즈 3에서 가져옴. (이름, 제안 문장에서 찾는 패턴)
SMALL_WORDS: list[tuple[str, str]] = [
    ("that's why", r"\bthat's why\b"),
    ("that means", r"\bthat means\b"),
    ("like I said", r"\blike I said\b"),
    ("as I said", r"\bas I said\b"),
    ("as I mentioned", r"\bas I mentioned\b"),
    ("the one", r"\bthe one\b"),
    ("so", r"\bso\b"),
    ("because", r"\bbecause\b"),
    ("since", r"\bsince\b"),
    ("but", r"\bbut\b"),
    ("though", r"\bthough\b"),
    ("although", r"\balthough\b"),
    ("however", r"\bhowever\b"),
    ("which", r"\bwhich\b"),
    ("still", r"\bstill\b"),
    ("also", r"\balso\b"),
    ("even", r"\beven\b"),
    ("instead", r"\binstead\b"),
    ("earlier", r"\bearlier\b"),
    ("again", r"\bagain\b"),
    ("always", r"\balways\b"),
    ("never", r"\bnever\b"),
    ("only", r"\bonly\b"),
    ("every", r"\bevery\b"),
    ("all", r"\ball\b"),
    ("just", r"\bjust\b"),
    ("completely", r"\bcompletely\b"),
]
# 문장 첫머리 지시어만 본다(관계대명사 that까지 잡지 않으려고).
POINTERS = re.compile(r"(?:^|[.!?]\s+|[\"“]\s*)(this|that|these|those)\b", re.I)
EN_WORD = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")
QUOTED = re.compile(r"[\"“]([^\"”\n]+)[\"”]")
PROMPT_SIGNAL = re.compile(
    r"대사|ji_edit|draft|드래프트|\d+\s*(?:~\s*\d+\s*)?행|문장|수정|제안|영어|다듬|고쳐|revision", re.I
)

TEMPLATE = (
    "## 셀프 검증 (대사_guide)\n"
    "- 읽은 판: <이번 턴에 Read한 draft 또는 ji_edit 파일 이름>\n"
    "- 이 자리의 일(§0): 레슨 핵심을 향해 맡는 것 / 앞에서 이어받는 것 / 뒤로 넘기는 것\n"
    "- 문장별 의도(§1): \"문장\" / 의도·목적 / 핵심 의미\n"
    "- 작은 말(§4): 말마다 한 줄. 말 / 주장 / 전제 위치(L행 \"원문\") / 판정\n"
    "- 앞뒤 이어 듣기(§9): L앞 문장 + 제안 + L뒤 문장 / 걸린 곳\n"
    "- 파급: 이 수정으로 가리킬 대상이 사라지거나 바뀌는 다른 줄\n"
    "- humanizer: 앞 칸을 다 채운 뒤 humanizer 스킬을 args \"" + MARK_ONLY + "<제안 문장>\"으로 불러 표시만 받는다. "
    "표시마다 한 줄: \"표시된 말\" / humanizer §N / 의도 대조: 이대로 바꾸면 '문장별 의도' 칸의 의도가 "
    "더 잘 이뤄지나, 깨지나 / 대사_guide §N 판정(고침 또는 유지와 이유). 표시가 없으면 \"표시 없음\"\n"
    "- 점검으로 바꾼 것(§9): 바꾼 것. 없으면 무엇을 다시 들었는지"
)


def norm(text: str) -> str:
    return text.replace("’", "'").replace("‘", "'")


def session_dir(session_id: str) -> Path:
    return STATE_DIR / re.sub(r"[^A-Za-z0-9_-]", "_", session_id)


def write_json_file(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, path)


def read_json_file(path: Path, default: Any) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return default


def append_line(path: Path, line: str) -> None:
    if not path.parent.exists():
        return
    with path.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def read_lines(path: Path) -> list[str]:
    try:
        return [l.strip() for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    except OSError:
        return []


def prune() -> None:
    if not STATE_DIR.exists():
        return
    dirs = sorted((d for d in STATE_DIR.iterdir() if d.is_dir()), key=lambda d: d.stat().st_mtime)
    for d in dirs[:-50]:
        shutil.rmtree(d, ignore_errors=True)


def read_event() -> dict[str, Any]:
    try:
        data = json.loads(sys.stdin.buffer.read().decode("utf-8", errors="replace"))
    except (json.JSONDecodeError, OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def write_out(data: dict[str, Any]) -> None:
    sys.stdout.buffer.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))


def in_lessons(path: Path) -> bool:
    try:
        path.resolve().relative_to(LESSONS.resolve())
        return True
    except (ValueError, OSError):
        return False


def is_humanizer(event: dict[str, Any]) -> bool:
    skill = str((event.get("tool_input") or {}).get("skill") or "")
    return skill.split(":")[-1].strip("/") == "humanizer"


def mark_only(event: dict[str, Any]) -> bool:
    return MARK_ONLY_KEY in str((event.get("tool_input") or {}).get("args") or "")


def on_prompt(sdir: Path, event: dict[str, Any]) -> None:
    shutil.rmtree(sdir, ignore_errors=True)
    signal = bool(PROMPT_SIGNAL.search(str(event.get("prompt") or "")))
    write_json_file(sdir / "status.json", {"status": "pending"})
    write_json_file(sdir / "signal.json", {"dialogue": signal})
    prune()
    if not signal:
        return
    write_out(
        {
            "hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit",
                "additionalContext": (
                    "Dialogue self-check (dialogue_selfcheck hook): if this answer proposes or revises "
                    "student-facing lines, first Read the current draft/ji_edit file this turn, put each "
                    "proposed line in a `>` blockquote, and before answering fill this section in the answer "
                    "(every connector/qualifier/pointer word in the proposal gets its own line under 작은 말). "
                    "Invoke the humanizer skill only after the earlier fields are done, with args starting "
                    "with the mark-only instruction below (a call without it is denied), and judge every flag "
                    "against the intent you already wrote under 문장별 의도, by 대사_guide:\n"
                    + TEMPLATE
                ),
            }
        }
    )


def on_post_tool(sdir: Path, event: dict[str, Any]) -> None:
    tool = event.get("tool_name")
    if tool in SKILL_TOOLS:
        if is_humanizer(event) and mark_only(event):
            append_line(sdir / "skills.txt", "humanizer")
        return
    if tool not in READ_TOOLS | EDIT_TOOLS:
        return
    raw = (event.get("tool_input") or {}).get("file_path")
    if not raw:
        return
    path = Path(raw)
    if not path.is_absolute():
        path = Path(str(event.get("cwd") or ROOT)) / path
    if not in_lessons(path):
        return
    if tool in READ_TOOLS:
        append_line(sdir / "read.txt", str(path.resolve()))
    elif EDIT_NAME.match(path.name):
        append_line(sdir / "edited.txt", str(path.resolve()))


def on_pre_tool(sdir: Path, event: dict[str, Any]) -> None:
    if event.get("tool_name") not in SKILL_TOOLS or not is_humanizer(event) or mark_only(event):
        return
    if not read_json_file(sdir / "signal.json", {}).get("dialogue"):
        return
    write_out(
        {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": (
                    "대사 작업 턴에서는 humanizer를 표시 전용으로만 부른다(dialogue_selfcheck hook, "
                    "대사_guide §0 셋째 항목과 §3 humanizer 항목). args를 다음으로 시작해 다시 불러라: " + MARK_ONLY
                ),
            }
        }
    )


def split_section(message: str) -> tuple[str, str]:
    m = SECTION.search(message)
    if not m:
        return message, ""
    rest = message[m.end():]
    nxt = re.search(r"^#{1,3}\s", rest, re.M)
    section = rest[: nxt.start()] if nxt else rest
    outside = message[: m.start()] + (rest[nxt.start():] if nxt else "")
    return outside, section


def strip_code(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.S)


def proposals(outside: str) -> list[str]:
    found: list[str] = []
    for line in strip_code(outside).splitlines():
        s = line.strip()
        if s.startswith(">"):
            body = s.lstrip("> ").strip()
            if len(EN_WORD.findall(body)) >= 5:
                found.append(body)
            continue
        for q in QUOTED.findall(s):
            if len(EN_WORD.findall(q)) >= 8:
                found.append(q)
    return found


def field_blocks(section: str) -> dict[str, str]:
    """`- 칸이름` 줄부터 다음 `- 칸이름` 줄 전까지를 그 칸의 내용으로 본다."""
    blocks: dict[str, list[str]] = {}
    current = None
    for line in section.splitlines():
        s = line.strip()
        label = next((f for f in FIELDS if s.startswith(f"- {f}") or s.startswith(f"- **{f}")), None)
        if label and not line.startswith((" ", "\t")):
            current = label
            blocks.setdefault(current, [])
        if current:
            blocks[current].append(line)
    return {k: "\n".join(v) for k, v in blocks.items()}


def small_words(text: str) -> list[str]:
    t = norm(text)
    hits = [name for name, pat in SMALL_WORDS if re.search(pat, t, re.I)]
    # that's why, that means 안의 that은 지시어로 따로 세지 않는다
    t = re.sub(r"\bthat(?:'s why| means)\b", "", t, flags=re.I)
    for m in POINTERS.finditer(t):
        word = m.group(1).lower()
        if word not in hits:
            hits.append(word)
    return hits


def mentions(block: str, word: str) -> bool:
    return re.search(r"(?<![A-Za-z])" + re.escape(word) + r"(?![A-Za-z])", norm(block), re.I) is not None


def check(sdir: Path, message: str) -> list[str]:
    outside, section = split_section(message)
    props = proposals(outside)
    edited = read_lines(sdir / "edited.txt")
    if not props and not edited:
        return []

    if not section:
        what = f"대사 제안 {len(props)}줄" if props else "이번 턴의 draft·ji_edit 수정"
        return [f"{what}이 있는데 `## 셀프 검증` 섹션이 없다"]

    exempt_text = norm(" ".join(l for l in section.splitlines() if EXEMPT in l))
    props = [p for p in props if norm(p)[:40] not in exempt_text]

    problems: list[str] = []
    blocks = field_blocks(section)
    missing_fields = [f for f in FIELDS if f not in blocks]
    if missing_fields:
        problems.append("빠진 칸: " + ", ".join(missing_fields))

    read_names = {Path(p).name for p in read_lines(sdir / "read.txt")}
    read_block = blocks.get("읽은 판", "")
    if not any(name in read_block for name in read_names):
        problems.append(
            "\"읽은 판\"에 적힌 파일을 이번 턴에 Read하지 않았다(Ji가 고치는 중인 현재 상태를 다시 읽어라)"
        )

    words: list[str] = []
    for p in props:
        for w in small_words(p):
            if w not in words:
                words.append(w)
    small_block = blocks.get("작은 말", "")
    lacking = [w for w in words if not mentions(small_block, w)]
    if lacking:
        problems.append("\"작은 말\" 칸에 없는 말: " + ", ".join(lacking))

    if "humanizer" not in read_lines(sdir / "skills.txt"):
        problems.append("이번 턴에 humanizer 스킬을 표시 전용으로 부르지 않았다")
    human_block = blocks.get("humanizer", "")
    flags = [l.strip() for l in human_block.splitlines() if HUMANIZER_FLAG.search(l)]
    unjudged = [l for l in flags if not GUIDE_JUDGMENT.search(l)]
    if unjudged:
        problems.append(
            "humanizer 표시에 대사_guide § 판정이 없다(humanizer는 표시까지만): " + " | ".join(unjudged)
        )
    no_intent = [l for l in flags if INTENT_CHECK not in l]
    if no_intent:
        problems.append(
            "humanizer 표시에 \"의도 대조\"(이대로 바꾸면 '문장별 의도' 칸의 의도가 더 잘 이뤄지나, 깨지나)가 없다: "
            + " | ".join(no_intent)
        )
    if "humanizer" in blocks and not flags and NO_FLAG not in human_block:
        problems.append("\"humanizer\" 칸에 표시(humanizer §N)도 \"표시 없음\"도 없다")
    return problems


def on_stop(sdir: Path, event: dict[str, Any]) -> None:
    status_file = sdir / "status.json"
    status = read_json_file(status_file, {}).get("status")
    if status in (None, "complete", "unresolved"):
        return
    if str(event.get("permission_mode") or "") == "plan":
        return

    problems = check(sdir, str(event.get("last_assistant_message") or ""))
    if not problems:
        write_json_file(status_file, {"status": "complete"})
        return

    if event.get("stop_hook_active") or status == "blocked_once":
        write_json_file(status_file, {"status": "unresolved"})
        write_out({"systemMessage": "대사 셀프 검증이 아직 빠져 있다: " + " / ".join(problems)})
        return

    write_json_file(status_file, {"status": "blocked_once"})
    write_out(
        {
            "decision": "block",
            "reason": (
                "이 답변의 대사 제안이 셀프 검증을 거치지 않았다(dialogue_selfcheck hook). "
                "작업 중인 draft 또는 ji_edit를 지금 다시 Read하고, 대사_guide §0 순서대로 "
                "이 자리의 일과 문장별 의도를 먼저 정한 뒤, 제안 문장의 작은 말마다 그 말이 주장하는 것과 "
                "전제가 실제로 놓인 행을 맞대라. 그다음에 humanizer 스킬을 표시 전용 args로 불러 표시만 받고, "
                "표시마다 '문장별 의도' 칸에 적은 의도와 맞대어 대사_guide로 판정하라. "
                "걸린 곳은 고친 뒤, 고친 제안 전체를 `>` 인용으로 다시 내고 "
                "그 아래 섹션을 채워 답하라. 빠진 것: " + " / ".join(problems) + "\n\n" + TEMPLATE
            ),
        }
    )


def main() -> None:
    event = read_event()
    session_id = str(event.get("session_id") or "")
    if not session_id:
        return
    sdir = session_dir(session_id)
    name = event.get("hook_event_name")
    if name == "UserPromptSubmit":
        on_prompt(sdir, event)
    elif name == "PreToolUse":
        on_pre_tool(sdir, event)
    elif name == "PostToolUse":
        on_post_tool(sdir, event)
    elif name == "Stop":
        on_stop(sdir, event)


if __name__ == "__main__":
    main()
