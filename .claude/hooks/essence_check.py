#!/usr/bin/env python3
"""UserPromptSubmit hook: puts the essence check (CLAUDE.md section 6-5) in front of Claude every turn.
Also used as a SubagentStart hook for the dwight subagent (Ji 2026-12-12): pass the event name
as the first argument, e.g. `essence_check.py SubagentStart`. Default is UserPromptSubmit.

The check text lives only in CLAUDE.md, between the essence-check markers.
This script copies it each turn, so edits to CLAUDE.md take effect on the next turn.
If the markers are missing, it injects a warning instead of failing silently.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLAUDE_MD = ROOT / "CLAUDE.md"
START = "<!-- essence-check:start -->"
END = "<!-- essence-check:end -->"


def check_text() -> str | None:
    try:
        text = CLAUDE_MD.read_text(encoding="utf-8")
    except OSError:
        return None
    start = text.find(START)
    end = text.find(END)
    if start == -1 or end == -1 or end <= start:
        return None
    body = text[start + len(START):end].strip()
    return body or None


def main() -> None:
    try:
        sys.stdin.buffer.read()
    except OSError:
        pass
    event = sys.argv[1] if len(sys.argv) > 1 else "UserPromptSubmit"
    body = check_text()
    if body:
        context = (
            "Essence check for this turn (CLAUDE.md §6-5). Apply it before any output "
            "that carries a judgment:\n" + body
        )
    else:
        context = (
            "Essence check hook could not find the essence-check markers in CLAUDE.md. "
            "Tell Ji that the §6-5 check text is missing and the hook is not delivering it."
        )
    output = {
        "hookSpecificOutput": {
            "hookEventName": event,
            "additionalContext": context,
        }
    }
    sys.stdout.buffer.write(json.dumps(output, ensure_ascii=False).encode("utf-8"))


if __name__ == "__main__":
    main()
