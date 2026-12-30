"""Render Codex instructions from vault sources. Default is a read-only comparison."""
from __future__ import annotations

import argparse
import difflib
import json
import re
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def instructions(source: str) -> str:
    """Keep shared prose, numbering and history. Stop if an adaptation loses its anchor."""
    text = source.replace("CLAUDE.md", "AGENTS.md")

    def adapt(pattern: str, value: str) -> None:
        nonlocal text
        text, count = re.subn(pattern, lambda _: value, text, flags=re.M)
        if count != 1:
            raise ValueError(f"공통 원문 변경. Codex 대응 문구를 확인한다 ({count}곳): {pattern}")

    adapt(r"^# AGENTS\.md$", "# AGENTS.md · Korean With Ji · Codex")
    adapt(r"^길이 상한 200줄\..*$",
          "길이 상한 200줄. 메인과 서브에이전트는 시작과 대화 요약 뒤 이 문서 전문을 확인하고 §4에서 작업을 시작한다. "
          "공유 문서가 Claude 규칙서를 가리키면 이 문서의 같은 절을 따른다. 경로는 vault 루트 기준이다. "
          "하위 폴더에서는 `git rev-parse --show-toplevel`로 루트를 확인한다. 갱신 직전 최신판을 다시 읽고 다른 세션의 변경을 보존한다.")
    adapt(r"예외: \(a\) 레슨 제작은 §1-1\. \(b\) `auto-accept edits`.*$",
          "레슨 제작은 §1-1, 사전 승인된 기록은 §8을 따른다. Ji가 이미 승인한 범위는 재확인하지 않는다. "
          "Codex의 편집 권한만으로 Ji의 승인을 대신하지 않는다. 계획 모드에서는 파일을 편집하지 않는다.")
    adapt(r"workspace 밖의 자동 메모리.*$",
          "개인 자동 메모리는 생성·누적·사용하지 않는다. Codex 프로젝트에서 `memories = false`를 유지한다. "
          "Ji가 만든 역할의 [메모리](.claude/agent-memory/)만 vault 안에서 직접 읽고 갱신한다(Ji 2026-12-10).")
    adapt(r"전역\(`~/\.claude/skills/`\)에 두지 않는다\.",
          "전역에 두지 않는다. [Codex 스킬 목록](.agents/skills/)에서 해당 원본을 끝까지 읽고 상대 경로는 원본 폴더 기준으로 해석한다.")
    adapt(r"전체 구조는 \[master_index.md\]\(master_index.md\)\.",
          "전체 구조는 [master_index.md](master_index.md). 대사 작성·검토와 대화창 대사 제안에는 `ji-script-writing`과 vault의 `humanizer`를 함께 쓴다. "
          "링크 점검을 요청하면 `lesson-link-fix` 전체를, 이름 변경·이동 뒤에는 그 스킬의 조사 모드만 실행한다.")
    text = text.replace("python -I .claude/scripts/", ".venv/Scripts/python.exe -I .claude/scripts/")
    adapt(r"auto-accept 모드에서도 같다", "Codex 편집 권한이 있어도 같다")
    adapt(r"이 항목은 hook이 매 turn 넣는다.*$",
          "이 항목은 [Codex hooks](.codex/hooks.json)가 매 요청과 Brian·Dwight 시작 때 이 문서에서 읽어 전달한다.")
    adapt(r"^- 답변할 때마다 conversation_log에 기록한다\.",
          "- 메인이 [작성 규칙](01_inbox/01_inbox.md)에 따라 요청마다 한 건을 대화 기록 맨 끝에 붙인다. "
          "표식이 없으면 임의로 만들지 않고 특이사항에 ‘hook 표식 없음’이라고 쓴다.")
    adapt(r"plan mode에서는 다음 편집 가능한 turn에 기록한다\.",
          "계획 모드에서는 기록을 미룬다. 같은 대화의 첫 편집 가능 요청에서 대기 목록의 원래 시각과 표식으로 "
          "요청·결정·이행·중단 여부를 확인하고 누락된 것만 시간순으로 적는다. 과거 지시는 재실행하지 않는다.")
    adapt(r'^- Ji가 "오늘 마감".*$',
          "- Ji의 이번 요청 전체가 지금 마감하라는 뜻일 때만 메인이 [Codex 마감 스킬](.agents/skills/vault-day-close/SKILL.md)을 연다. "
          "금지·인용·사용법 질문·미래 조건은 실행하지 않는다. 명확한 요청에는 재질문 없이 편집 전에 마감 시작을 등록한다. "
          "등록 성공 후에만 두 환경의 해당 날짜 기록을 함께 마감한다. 날짜 worklog와 인덱스에 반환된 `codex-day-close` 표식을 "
          "각각 한 번 넣고 제목·원문·기존 표식을 보존한다. Ji의 요청은 날짜 worklog·인덱스 생성·수정과 옮김을 검증한 항목 삭제를 승인한다.")
    adapt(r"Claude Code에는 PowerShell.*?다\. PowerShell로",
          "Python 도구는 vault의 `.venv/Scripts/python.exe`로 실행한다. draft·conti 판을 저장할 때마다 메인이 sandbox 밖에서 "
          "`record`를 돌린다. 서브에이전트 판은 반환 직후 `--agent 역할명`을 붙인다. 종료 시 `finalize`와 이름 장부 `detect`가 돈다. PowerShell로")
    adapt(r"^- \*\*Brian, dwight.*$",
          "- **Ji가 Brian 또는 Dwight를 부르면** vault 루트에서 해당 [Codex 역할](.codex/agents/)에 Ji의 원문과 필요한 입력 경로를 전달한다. "
          "[Brian](.claude/agents/brian.md)·[Dwight](.claude/agents/dwight.md) 역할과 메모리·가이드·레슨 입력을 확인한다. "
          "역할 선택이 없으면 같은 설정의 모델과 지침으로 독립 위임한다. 모델이나 입력이 없으면 Ji에게 알린다. 보고 원문은 그대로 전달한다.")
    adapt(r"^- \*\*200줄을 넘기지 않는다\.\*\*.*$",
          "- **200줄을 넘기지 않는다.** 공통 규칙 변경은 Claude 원본에서 이 문서로만 반영한다. "
          "작업 시작 때 원본을 다시 열지 않는다. 규칙·스킬 변경 때 [vault 운영 지도](_vault_setup/_vault_setup.md)의 Codex 점검을 실행한다.")
    if len(text.splitlines()) > 200 or text.count("<!-- essence-check:start -->") != 1:
        raise ValueError("Codex 시작 지침의 길이나 본질 점검 표식을 확인한다.")
    return text


# These skills have a narrower audience or explicit-only policy in this vault.
SCOPE = {
    "get-to-the-point-skill": "Ji에게 직접 답하거나 보고할 때만 결론부터 간결하게 쓴다. 학생용 대사와 주석에는 쓰지 않는다.",
    "i-have-adhd": "Ji에게 직접 보고하거나 질문할 때 읽기 쉽게 정리한다. 학생용 대사와 주석에는 쓰지 않는다.",
    "grilling": "Ji가 grilling을 부를 때만 여러 결정의 관계를 짚고 질문을 묶어 진행한다.",
    "interview-me": "Ji가 interview-me를 부를 때만 한 번에 하나씩 질문해 의도를 확인한다.",
    "vault-day-close": "Ji가 지금 하루 마감이나 날짜 worklog 작성을 명시적으로 요청할 때만 사용한다. ‘오늘 마감’, ‘오늘은 마감해 줘’, ‘작업 로그 정리’ 등. 금지·인용·설명·미래 조건은 제외한다. 실행 전에 Codex 마감 시작을 등록한다.",
}


def targets(root: Path) -> dict[Path, str]:
    rules = instructions(read(root / "CLAUDE.md"))
    config = tomllib.loads(read(root / ".codex/config.toml"))
    if len(rules.encode()) > config.get("project_doc_max_bytes", 32768):
        raise ValueError("Codex 시작 지침 읽기 한도 초과")
    expected = {root / "AGENTS.md": rules}
    original = root / ".claude/skills"
    local = root / ".agents/skills"
    sources = {p.parent.name: p for p in original.glob("*/SKILL.md")}
    registered = {p.parent.name for p in local.glob("*/SKILL.md")}
    if sources.keys() != registered or not SCOPE.keys() <= registered:
        raise ValueError(f"스킬 연결 확인: 누락 {sources.keys()-registered}, 원본 없음 {registered-sources.keys()}")
    for name, source in sources.items():
        path = local / name / "SKILL.md"
        meta = yaml.safe_load(read(source).split("---", 2)[1])
        header, body = read(path).split("\n---\n", 1)
        if meta["name"] != name or yaml.safe_load(header)["name"] != name:
            raise ValueError(f"스킬 이름 불일치: {name}")
        if f"](../../../.claude/skills/{name}/SKILL.md)" not in body:
            raise ValueError(f"원본 연결 확인: {name}")
        if name in ("grilling", "interview-me"):
            policy = yaml.safe_load(read(path.parent / "agents/openai.yaml"))
            if policy["policy"]["allow_implicit_invocation"] is not False:
                raise ValueError(f"명시 호출 전용 설정 확인: {name}")
        desc = SCOPE.get(name, meta["description"].strip()).replace("CLAUDE.md", "AGENTS.md")
        if name == "humanizer":
            desc = "Ji의 레슨 대사 작성·검토와 문체 점검에 vault 원본을 사용한다. " + desc
        if not desc or len(desc) > 1024:
            raise ValueError(f"스킬 설명 길이 확인: {name}")
        # Preserve any additional frontmatter, local steps and reference links.
        if yaml.safe_load(header)["description"] != desc:
            header, count = re.subn("^description: .*$", lambda _: "description: " + json.dumps(desc, ensure_ascii=False),
                                    header, flags=re.M)
            if count != 1 or yaml.safe_load(header)["description"] != desc:
                raise ValueError(f"스킬 설명 형식 확인: {name}")
        expected[path] = header + "\n---\n" + body
    return expected


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="review the default diff first")
    args = parser.parse_args()
    expected = targets(ROOT)
    changes = [(path, read(path), text) for path, text in expected.items() if read(path) != text]
    for path, old, new in changes:
        label = path.relative_to(ROOT).as_posix()
        if not args.write:
            print("".join(difflib.unified_diff(old.splitlines(True), new.splitlines(True), label, label, n=1)))
        else:
            if path.resolve() != path or read(path) != old:
                raise ValueError(f"경로 변경 또는 동시 편집: {label}")
            path.write_text(new, encoding="utf-8", newline="\n")
            print("반영", label)
    print(f"Codex 지침 1개와 스킬 {len(expected)-1}개, 차이 {len(changes)}개")
    return int(bool(changes) and not args.write)


if __name__ == "__main__":
    raise SystemExit(main())
