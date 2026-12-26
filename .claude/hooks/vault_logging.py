#!/usr/bin/env python3
"""Claude Code and Codex hooks for the shared vault log and explicit daily close.

UserPromptSubmit: makes a turn ID, stores it per session, tells Claude the marker to write.
Stop: blocks the end of the turn once if the marker is missing from the required files.
Stop also closes the numbers of the drafts written in this turn in 작성log.xlsx
(.claude/scripts/quality-cost-tracking.py) and blocks once for a draft that was written but not recorded.
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo


ROOT = Path(__file__).resolve().parents[2]
CLIENT = "codex" if "--codex" in sys.argv[1:] else "claude"
STATE_DIR = (
    Path(tempfile.gettempdir())
    / f"koreanwithji-{CLIENT}-hooks"
    / hashlib.sha256(str(ROOT).encode("utf-8")).hexdigest()[:16]
)
CONVERSATION_LOG = ROOT / "01_inbox" / "conversation_log" / "conversation_log.md"
DAILY_INDEX = ROOT / "00_daily_worklog" / "00_daily_worklog.md"
COST_SCRIPT = ROOT / ".claude" / "scripts" / "quality-cost-tracking.py"
VENV_PYTHON = ROOT / ".venv" / "Scripts" / "python.exe"  # openpyxl lives here, not in the hook's Python
COST_SECONDS = 7  # the Stop hook itself is stopped at 10
SEOUL = ZoneInfo("Asia/Seoul")
DAY_CLOSE_WORDS = (
    "오늘 마감",
    "하루 마감",
    "일과 마감",
    "작업 마감",
    "작업 로그 정리",
    "daily worklog 작성",
    "worklog 작성",
    "day close",
)


def read_event() -> dict[str, Any]:
    try:
        raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")
        data = json.loads(raw)
    except (json.JSONDecodeError, OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def state_file(session_id: str) -> Path:
    if CLIENT == "codex":
        return STATE_DIR / f"{hashlib.sha256(session_id.encode('utf-8')).hexdigest()}.json"
    return STATE_DIR / "turns.json"


def read_state(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return {"sessions": {}}
    if not isinstance(data, dict) or not isinstance(data.get("sessions"), dict):
        return {"sessions": {}}
    return data


def write_state(path: Path, state: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(temporary, path)


def prune(state: dict[str, Any]) -> None:
    sessions = state["sessions"]
    if len(sessions) <= 50:
        return
    ordered = sorted(sessions.items(), key=lambda item: item[1].get("created_at", ""))
    for session_id, _ in ordered[:-50]:
        del sessions[session_id]


def now() -> datetime:
    return datetime.now(SEOUL)


def is_daily_close(prompt: str) -> bool:
    normalized = " ".join(prompt.lower().split())
    return any(word in normalized for word in DAY_CLOSE_WORDS)


def make_turn_id(session_id: str, created: datetime) -> str:
    return f"{session_id[:8]}-{created.strftime('%y%m%d%H%M%S')}"


def marker(turn_id: str) -> str:
    return f"<!-- {CLIENT}-turn:{turn_id} -->"


def daily_marker(turn_id: str) -> str:
    return f"<!-- {CLIENT}-day-close:{turn_id} -->"


def contains(path: Path, text: str) -> bool:
    try:
        return text in path.read_text(encoding="utf-8")
    except OSError:
        return False


def write_json(data: dict[str, Any]) -> None:
    sys.stdout.buffer.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))


def on_prompt(event: dict[str, Any]) -> None:
    session_id = str(event.get("session_id") or "")
    prompt = str(event.get("prompt") or "")
    if not session_id:
        return

    created = now()
    turn_id = str(event.get("turn_id") or "") if CLIENT == "codex" else make_turn_id(session_id, created)
    if not turn_id:
        return
    path = state_file(session_id)
    state = read_state(path)
    if CLIENT == "codex" and state["sessions"].get(session_id, {}).get("turn_id") == turn_id:
        return
    state["sessions"][session_id] = {
        "turn_id": turn_id,
        "created_at": created.isoformat(),
        "date": created.strftime("%y%m%d"),
        "daily_close": is_daily_close(prompt),
        "status": "pending",
    }
    prune(state)
    write_state(path, state)

    context = (
        f"Vault log requirement for this turn: before your final answer, append one concise "
        f"entry to the end of `01_inbox/conversation_log/conversation_log.md` with Ji's request, your "
        f"understanding, the work done, and this exact marker: `{marker(turn_id)}`. "
        f"Follow the format in `01_inbox/01_inbox.md` (conversation_log.md 작성 규칙): "
        f"a `## YYYY-MM-DD HH:MM 제목` heading, then the items. "
        f"In plan mode, skip it and record it in the next editable turn."
    )
    if state["sessions"][session_id]["daily_close"]:
        context += (
            f" Ji explicitly requested a daily close. Use the `vault-day-close` skill and put "
            f"`{daily_marker(turn_id)}` in the daily log and the daily-worklog index."
        )
    write_json(
        {
            "hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit",
                "additionalContext": context,
            }
        }
    )


def check_log(event: dict[str, Any]) -> dict[str, Any]:
    """Is this turn logged? Returns the hook output ({} = nothing to say)."""
    session_id = str(event.get("session_id") or "")
    path = state_file(session_id)
    state = read_state(path)
    record = state["sessions"].get(session_id)
    if not record or record.get("status") == "complete":
        return {}
    turn_id = str(record["turn_id"])
    if CLIENT == "codex" and event.get("turn_id") != turn_id:
        return {}

    if str(event.get("permission_mode") or "") == "plan":
        record["status"] = "deferred_plan"
        write_state(path, state)
        return {}

    missing = []
    logged = contains(CONVERSATION_LOG, marker(turn_id))
    if record.get("daily_close"):
        date = str(record["date"])
        daily_log = ROOT / "00_daily_worklog" / f"{date}_log" / f"{date}_log.md"
        logged = logged or contains(daily_log, marker(turn_id))
        # `path`는 상태 파일이다. 여기서 같은 이름을 쓰면 아래 write_state가 인덱스를 덮어쓴다(2026-12-26 고침).
        for label, document in (
            ("the daily log", daily_log),
            ("the daily-worklog index", DAILY_INDEX),
        ):
            if not contains(document, daily_marker(turn_id)):
                missing.append(label)
    if not logged:
        missing.append("the conversation_log entry")

    if not missing:
        record["status"] = "complete"
        write_state(path, state)
        return {}

    if event.get("stop_hook_active") or record.get("status") in ("blocked_once", "unresolved"):
        record["status"] = "unresolved"
        write_state(path, state)
        return {
            "systemMessage": "Vault logging still needs attention. The guard will not loop; resolve it in the next editable turn."
        }

    record["status"] = "blocked_once"
    write_state(path, state)
    required_markers = f"Use the exact turn marker {marker(turn_id)}."
    if record.get("daily_close"):
        required_markers += f" Use {daily_marker(turn_id)} in both daily-worklog files."
    return {
        "decision": "block",
        "reason": (
            f"Before ending, complete {', '.join(missing)}. "
            f"{required_markers}"
        ),
    }


def close_costs(event: dict[str, Any]) -> dict[str, Any]:
    """Final numbers of this turn's drafts. A failure here never stops the log check."""
    session_id = str(event.get("session_id") or "")
    if not session_id or str(event.get("permission_mode") or "") == "plan":
        return {}
    command = [str(VENV_PYTHON), "-B", "-I", str(COST_SCRIPT), "finalize", "--client", CLIENT]
    command += ["--session", session_id, "--transcript", str(event.get("transcript_path") or "")]
    try:
        done = subprocess.run(command, capture_output=True, timeout=COST_SECONDS, check=True)
        result = json.loads(done.stdout.decode("utf-8"))
        return {"message": str(result["message"]), "empty": list(result["empty"]), "told": list(result["told"])}
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError) as error:
        return {"message": f"작성log를 이번 답까지 맞추지 못했다({type(error).__name__}). 판을 썼다면 \"작성log 채워\"라고 한다."}


def on_stop(event: dict[str, Any]) -> None:
    costs = close_costs(event)
    output = check_log(event)
    new, told, message = costs.get("empty", []), costs.get("told", []), costs.get("message", "")
    active = bool(event.get("stop_hook_active"))

    if new and not active:
        ask = (
            f"작성log에 안 적은 판: {', '.join(new)}. 이 세션이나 이 세션이 부른 subagent가 쓴 판이면 "
            f"quality-cost-tracking 스킬대로 `.venv/Scripts/python.exe -I .claude/scripts/quality-cost-tracking.py "
            f"record 판이름`을 돌린다(subagent 판은 --agent를 붙인다). 쓰지 않은 판이면 그대로 끝낸다."
        )
        reason = " ".join(filter(None, (output.get("reason"), ask)))
        output = {"decision": "block", "reason": reason}
    elif active and new + told:
        message = " ".join(filter(None, (message, f"작성log에 안 적은 판: {', '.join(new + told)}.")))

    # When the turn goes on, the numbers change again and the next Stop reports them.
    if message and output.get("decision") != "block":
        output["systemMessage"] = " ".join(filter(None, (output.get("systemMessage"), message)))
    if output:
        write_json(output)


def main() -> None:
    event = read_event()
    event_name = event.get("hook_event_name")
    if event_name == "UserPromptSubmit":
        on_prompt(event)
    elif event_name == "Stop":
        on_stop(event)


if __name__ == "__main__":
    main()
