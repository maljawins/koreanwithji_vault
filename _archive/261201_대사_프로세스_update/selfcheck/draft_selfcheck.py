#!/usr/bin/env python3
"""레슨 draft 점검 기록 감시 hook. production_guide_v2.md Step 6-4.

UserPromptSubmit: 레슨 draft와 점검 기록(selfcheck)의 부분별 상태를 세션마다 저장한다.
PreToolUse/PostToolUse: 이 세션이 실제로 바꾼 draft만 골라 적어 둔다.
    Write/Edit/MultiEdit는 file_path로, Bash/PowerShell은 실행 전후 draft 비교로 찾는다.
    다른 세션이 바꾼 draft를 이 세션 몫으로 잡지 않기 위해서다.
Stop: 이 세션이 바꾼 draft에서 대사가 바뀐 부분마다 `{L}_vN_selfcheck.md`에 같은 제목의
    섹션이 이번 턴에 생기거나 바뀌었는지 본다. 새로 생긴 draft는 모든 부분을 본다.
    빠진 것이 있으면 답변 종료를 한 번 막는다.

부분: draft의 `#`/`##` 제목 아래에 대사가 있는 단위(예: # Intro, ## 1. ..., # Summary).
대사 비교는 draft_tools.strip_text로 HTML 주석과 화면 지시를 지운 뒤 한다.
`_ji_edit.md`(Ji가 직접 고치는 사본)는 보지 않는다.
이 hook은 기록이 있는지만 본다. humanizer를 실제로 불렀는지, 판단이 좋은지는 보지 못한다.
"""

from __future__ import annotations

import hashlib
import importlib.util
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
    / "draft_selfcheck"
)
DRAFT_NAME = re.compile(r"^(?P<L>\d+-\d+)_draft_v(?P<n>\d+)\.md$")
HEADING = re.compile(r"^(#{1,2})\s+(.+?)\s*$")
CHECK_HEADING = re.compile(r"^(##)\s+(.+?)\s*$")
FILE_TOOLS = {"Write", "Edit", "MultiEdit"}
SHELL_TOOLS = {"Bash", "PowerShell"}


def load_strip():
    path = ROOT / ".claude" / "scripts" / "draft_tools.py"
    spec = importlib.util.spec_from_file_location("draft_tools", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.strip_text


strip_text = load_strip()


def digest(text: str) -> str:
    return hashlib.sha256(" ".join(text.split()).encode("utf-8")).hexdigest()[:16]


def sections(text: str, heading: re.Pattern[str]) -> dict[str, str]:
    """제목별 본문 해시. 본문이 빈 제목은 넣지 않는다."""
    result: dict[str, str] = {}
    title, body = None, []

    def flush():
        if title is not None and "".join(body).strip():
            result[title] = digest("\n".join(body))

    for line in text.splitlines():
        match = heading.match(line)
        if match:
            flush()
            title, body = match.group(2), []
        elif title is not None:
            body.append(line)
    flush()
    return result


def is_draft(path: Path) -> bool:
    try:
        path.resolve().relative_to(LESSONS.resolve())
    except (ValueError, OSError):
        return False
    return bool(DRAFT_NAME.match(path.name))


def draft_parts(path: Path) -> dict[str, str]:
    return sections(strip_text(path.read_text(encoding="utf-8")), HEADING)


def selfcheck_path(draft: Path) -> Path:
    m = DRAFT_NAME.match(draft.name)
    return draft.with_name(f"{m.group('L')}_v{m.group('n')}_selfcheck.md")


def selfcheck_sections(path: Path) -> dict[str, str]:
    try:
        return sections(path.read_text(encoding="utf-8"), CHECK_HEADING)
    except OSError:
        return {}


def drafts() -> list[Path]:
    if not LESSONS.exists():
        return []
    return [p for p in LESSONS.rglob("*_draft_v*.md") if DRAFT_NAME.match(p.name)]


def key(path: Path) -> str:
    return str(path.resolve())


def snapshot() -> dict[str, Any]:
    snap: dict[str, Any] = {}
    for draft in drafts():
        try:
            snap[key(draft)] = {
                "parts": draft_parts(draft),
                "selfcheck": selfcheck_sections(selfcheck_path(draft)),
            }
        except OSError:
            continue
    return snap


def light_snapshot() -> dict[str, str]:
    """셸 명령 전후 비교용. draft마다 대사 전체의 해시만 둔다."""
    snap: dict[str, str] = {}
    for draft in drafts():
        try:
            snap[key(draft)] = digest(strip_text(draft.read_text(encoding="utf-8")))
        except OSError:
            continue
    return snap


# 세션 상태: 세션마다 폴더 하나. 여러 hook이 동시에 돌아도 서로 덮어쓰지 않게 파일을 나눈다.
def session_dir(session_id: str) -> Path:
    safe = re.sub(r"[^A-Za-z0-9_-]", "_", session_id)
    return STATE_DIR / safe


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


def add_touched(sdir: Path, paths: list[str]) -> None:
    if not paths or not sdir.exists():
        return
    with (sdir / "touched.txt").open("a", encoding="utf-8") as f:
        for p in paths:
            f.write(p + "\n")


def read_touched(sdir: Path) -> set[str]:
    try:
        return {line.strip() for line in (sdir / "touched.txt").read_text(encoding="utf-8").splitlines() if line.strip()}
    except OSError:
        return set()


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


def on_prompt(sdir: Path) -> None:
    shutil.rmtree(sdir, ignore_errors=True)
    write_json_file(sdir / "snapshot.json", snapshot())
    write_json_file(sdir / "status.json", {"status": "pending"})
    prune()


def on_pre_tool(sdir: Path, event: dict[str, Any]) -> None:
    if event.get("tool_name") in SHELL_TOOLS and sdir.exists():
        tid = re.sub(r"[^A-Za-z0-9_-]", "_", str(event.get("tool_use_id") or "last"))
        write_json_file(sdir / f"pre_{tid}.json", light_snapshot())


def on_post_tool(sdir: Path, event: dict[str, Any]) -> None:
    tool = event.get("tool_name")
    if tool in FILE_TOOLS:
        raw = (event.get("tool_input") or {}).get("file_path")
        if raw:
            path = Path(raw)
            if not path.is_absolute():
                path = Path(str(event.get("cwd") or ROOT)) / path
            if is_draft(path):
                add_touched(sdir, [key(path)])
    elif tool in SHELL_TOOLS:
        tid = re.sub(r"[^A-Za-z0-9_-]", "_", str(event.get("tool_use_id") or "last"))
        pre_file = sdir / f"pre_{tid}.json"
        before = read_json_file(pre_file, None)
        if before is None:
            return
        after = light_snapshot()
        add_touched(sdir, [p for p, h in after.items() if before.get(p) != h])
        try:
            pre_file.unlink()
        except OSError:
            pass


def missing_checks(sdir: Path) -> list[str]:
    before = read_json_file(sdir / "snapshot.json", {})
    problems = []
    for raw in sorted(read_touched(sdir)):
        draft = Path(raw)
        if not draft.exists():
            continue
        try:
            now_parts = draft_parts(draft)
        except OSError:
            continue
        old = before.get(raw)
        old_parts = old["parts"] if old else {}
        changed = [t for t, h in now_parts.items() if old is None or old_parts.get(t) != h]
        if not changed:
            continue
        check = selfcheck_path(draft)
        now_sc = selfcheck_sections(check)
        old_sc = old["selfcheck"] if old else {}
        lacking = [t for t in changed if t not in now_sc or now_sc[t] == old_sc.get(t)]
        if lacking:
            try:
                rel = check.resolve().relative_to(ROOT.resolve()).as_posix()
            except ValueError:
                rel = str(check)
            problems.append(f"{rel}: " + ", ".join(lacking))
    return problems


def on_stop(sdir: Path, event: dict[str, Any]) -> None:
    status_file = sdir / "status.json"
    status = read_json_file(status_file, {}).get("status")
    if status in (None, "complete", "unresolved"):
        return
    if str(event.get("permission_mode") or "") == "plan":
        return

    problems = missing_checks(sdir)
    if not problems:
        write_json_file(status_file, {"status": "complete"})
        return

    if event.get("stop_hook_active") or status == "blocked_once":
        write_json_file(status_file, {"status": "unresolved"})
        write_out({"systemMessage": "draft 점검 기록이 아직 빠져 있다: " + " / ".join(problems)})
        return

    write_json_file(status_file, {"status": "blocked_once"})
    write_out(
        {
            "decision": "block",
            "reason": (
                "이번 턴에 대사가 바뀐 부분의 점검 기록이 없다(production_guide_v2 Step 6-4). "
                "부분마다 humanizer를 실제로 호출해 걸린 곳을 표시하고 대사_guide §9로 앞뒤와 이어 들은 뒤, "
                "selfcheck 파일의 같은 제목 `## ` 섹션에 걸린 곳과 처리(고침은 edit_log 행, 유지는 대사_guide § 이유)를 적어라. "
                "빠진 부분: " + " / ".join(problems)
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
        on_prompt(sdir)
    elif name == "PreToolUse":
        on_pre_tool(sdir, event)
    elif name == "PostToolUse":
        on_post_tool(sdir, event)
    elif name == "Stop":
        on_stop(sdir, event)


if __name__ == "__main__":
    main()
