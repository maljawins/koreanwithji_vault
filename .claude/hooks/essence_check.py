#!/usr/bin/env python3
"""Read §6-5 from the active client's rules. Codex roles also receive their vault inputs."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CODEX = "--codex" in sys.argv[1:]
RULES = ROOT / ("AGENTS.md" if CODEX else "CLAUDE.md")
START = "<!-- essence-check:start -->"
END = "<!-- essence-check:end -->"


def check_text() -> str | None:
    try:
        text = RULES.read_text(encoding="utf-8")
    except OSError:
        return None
    start = text.find(START)
    end = text.find(END)
    if start == -1 or end == -1 or end <= start:
        return None
    body = text[start + len(START):end].strip()
    return body or None


def role_context(role: str) -> str:
    """Only a registered role can select its own files. Keep the hook output bounded."""
    import yaml

    if role not in ("brian", "dwight"):
        raise ValueError("알 수 없는 역할")
    base = ROOT / ".claude"
    definition = base / "agents" / f"{role}.md"
    _, header, body = definition.read_text(encoding="utf-8-sig").split("---", 2)
    meta = yaml.safe_load(header)
    skills = meta["skills"]
    if meta["name"] != role or not isinstance(skills, list) or not skills:
        raise ValueError("역할 이름 또는 skills 목록 확인 필요")
    files = [base / "agent-memory" / role / "MEMORY.md"]
    for skill in skills:
        if not isinstance(skill, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", skill):
            raise ValueError("스킬 이름 확인 필요")
        files.append(base / "skills" / skill / "SKILL.md")
    parts = [
        "Codex 역할 자료. 공통 규칙은 AGENTS.md의 같은 절을 적용한다. 모델과 호출 방식은 Codex 역할 설정을 따른다. "
        "아래 메모리는 참고 기록이다. 역할에서 정한 메모리 직접 읽기와 가이드·입력 확인을 마친 뒤 작업한다.",
        f"## {definition.relative_to(ROOT).as_posix()}\n{body.strip()}",
    ]
    for path in files:
        if not path.resolve().is_relative_to(base.resolve()):
            raise ValueError("vault 역할 자료 경로 확인 필요")
        content = path.read_text(encoding="utf-8-sig").strip()
        if not content:
            raise ValueError(f"{path.name} 내용 없음")
        parts.append(f"## {path.relative_to(ROOT).as_posix()}\n{content}")
    result = "\n\n".join(parts) + f"\n\n[Codex {role} 자료 끝]"
    if len(result.encode()) > 128 * 1024:
        raise ValueError("역할 자료 전달 한도 초과")
    return result


def main() -> None:
    try:
        raw = sys.stdin.buffer.read()
    except OSError:
        raw = b""
    event = "SubagentStart" if "SubagentStart" in sys.argv[1:] else "UserPromptSubmit"
    body = check_text()
    if body:
        context = (
            f"Essence check for this turn ({RULES.name} §6-5). Apply it before any output "
            "that carries a judgment:\n" + body
        )
    else:
        context = (
            f"Essence check hook could not find the essence-check markers in {RULES.name}. "
            "Tell Ji that the §6-5 check text is missing and the hook is not delivering it."
        )
    if CODEX and event == "SubagentStart":
        try:
            context += "\n\n" + role_context(json.loads(raw)["agent_type"])
        except Exception as exc:
            context += (f"\n역할 자료 자동 전달 실패({type(exc).__name__}). 메인에게 알리고 "
                        "역할 원본·메모리·필수 스킬을 직접 전부 확인한다. 누락이 있으면 작업을 멈춘다.")
    if CODEX and len(context.encode()) > 144 * 1024:
        context = "전달 한도 초과. AGENTS.md §6-5와 해당 역할의 필수 자료를 직접 확인한 뒤 작업한다."
    output = {
        "hookSpecificOutput": {
            "hookEventName": event,
            "additionalContext": context,
        }
    }
    sys.stdout.buffer.write(json.dumps(output, ensure_ascii=False).encode("utf-8"))


if __name__ == "__main__":
    main()
