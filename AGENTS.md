# Korean With Ji · Codex

## 시작

- 이 vault의 공통 규칙 원본은 [CLAUDE.md](CLAUDE.md)다. 메인과 서브에이전트 모두 첫 판단 전에 전문을 끝까지 읽고 따른다. 대화 요약 뒤에도 다시 확인한다. 아래는 Codex에서 같은 규칙을 실행하는 방법이다.
- 경로는 vault 루트 기준이다. 하위 폴더에서 시작했으면 `git rev-parse --show-toplevel`로 루트를 확인한다. 한글은 UTF-8로 읽고 쓴다. 메인은 §8에 따라 [대화 기록](01_inbox/conversation_log/conversation_log.md)의 최근 항목을 확인한다.
- Claude 전용 단축키·권한 모드는 Claude Code에서만 적용한다. Codex는 §2·§6의 Ji 승인 범위와 현재 세션의 편집 권한을 함께 따른다. 계획 모드의 기록은 다음 편집 가능한 차례로 넘긴다.

## 같은 원본 사용

- [스킬 원본](.claude/skills/)을 함께 쓴다. [Codex 스킬 목록](.agents/skills/)은 원본을 여는 입구다. 호출한 스킬의 원본 SKILL.md 전문을 읽고 상대 경로는 그 원본 폴더에서 해석한다. 같은 이름이면 vault 원본을 고른다.
- Ji에게 답하거나 보고할 때 `get-to-the-point-skill`과 `i-have-adhd`를 쓴다. 학생용 Draft, 대사 제안, HTML 주석에는 적용하지 않는다. 체계 설계·점검은 `ji-system-design`, 레슨 대사 작성·검토는 `ji-script-writing`과 vault의 `humanizer`를 쓴다.
- draft나 conti 판을 쓰면 `quality-cost-tracking`을 항상 같이 쓴다. 판을 저장할 때마다 `record`를 sandbox 밖에서 돌린다(Ji 2026-12-26).
- `grilling`, `interview-me`는 Ji가 해당 스킬을 부를 때만 쓴다. 하루 마감은 Ji의 명시 요청에 따라 `vault-day-close`를 쓴다. 링크 조사는 `lesson-link-fix`: Ji가 명시하면 전체, 파일을 옮기거나 이름을 바꾼 turn 끝과 Ji가 이름을 바꿨다고 할 때는 조사 모드만 돌려 보고한다.
- Ji가 Brian 또는 Dwight를 부르면 해당 [Codex 역할](.codex/agents/)로 위임한다. Ji의 지시 원문과 필요한 입력 경로를 전달한다. 역할 선택 기능이 없는 환경에서는 같은 설정 파일의 모델을 지정한 독립 서브에이전트에 그 파일의 지침을 전달한다. 지정 모델을 쓸 수 없으면 Ji에게 알린다.
- 역할의 원본은 [Brian](.claude/agents/brian.md)과 [Dwight](.claude/agents/dwight.md)다. Claude 전용 model·memory·skills 설정은 Codex 역할 파일이 연결한다. [메모리](.claude/agent-memory/)과 기존 가이드, 레슨 폴더(지시서/, feedback/ 포함)를 그대로 사용한다. 같은 파일을 갱신하기 직전에 최신판을 다시 읽고 다른 세션의 변경을 보존한다.

## 자동 점검과 기록

- [Codex hooks](.codex/hooks.json)가 §6-5 본질 점검, §8의 기록 확인, turn 끝에 장부 없이 사라진 파일 감지(lesson-link-fix.py `detect`), 이번 답에서 쓴 판의 비용 확정(quality-cost-tracking.py `finalize`, vault_logging.py가 부름)을 연결한다. hook이 전달한 표식을 그대로 쓴다. Codex는 `codex-turn`과 `codex-day-close`, Claude Code는 `claude-turn`과 `claude-day-close`다.
- 메인이 한 요청에 한 항목을 남긴다. 양식은 [01_inbox.md](01_inbox/01_inbox.md)의 "conversation_log.md 작성 규칙"을 따르고, 항목은 [대화 기록](01_inbox/conversation_log/conversation_log.md) 맨 끝에 붙인다. 표식은 hook이 준 것만 그대로 쓴다. hook이 표식을 주지 않았으면 표식을 만들지 않고, 특이사항에 "hook 표식 없음"이라고 적는다. 마감 때는 두 환경의 해당 날짜 기록을 함께 정리한다. 기록 제목과 원문, 기존 표식을 보존한다.
- Python 도구는 vault의 `.venv/Scripts/python.exe`를 사용한다. Excel을 읽는 도구에는 이 환경의 openpyxl이 필요하다. 자동 점검의 연결과 검증 방법은 [vault 운영 지도](_vault_setup/_vault_setup.md)에 있다.
