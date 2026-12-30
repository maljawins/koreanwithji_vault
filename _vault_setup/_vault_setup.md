# _vault_setup 인덱스

vault 운영 도구와 외부 자료를 .md로 변환하는 작업의 지도다.

최종 갱신: 2026-11-12

## 자료 변환

요청에 맞는 트랙의 가이드에서 입력·출력·작성 규칙을 확인한다.

| 트랙 | 규칙서 | 변환 대상 목록 | 실행 도구 |
|---|---|---|---|
| Korean | [korean_yt_md_guide.md](01_md_convert/korean_yt_md_guide.md) | [korean_yt_md_convert.xlsx](01_md_convert/korean_yt_md_convert.xlsx) | [kor_yt_md_pipeline.py](01_md_convert/_scripts/kor_yt_md_pipeline.py) |
| Tech | [tech_yt_md_guide.md](01_md_convert/tech_yt_md_guide.md) | [tech_yt_md_convert.xlsx](01_md_convert/tech_yt_md_convert.xlsx) | [tech_yt_md_pipeline.py](01_md_convert/_scripts/tech_yt_md_pipeline.py) |
| Teaching | [teaching_yt_md_guide.md](01_md_convert/teaching_yt_md_guide.md) | [teaching_yt_md_convert.xlsx](01_md_convert/teaching_yt_md_convert.xlsx) | [teaching_yt_md_pipeline.py](01_md_convert/_scripts/teaching_yt_md_pipeline.py) |

| 위치 | 역할 |
|---|---|
| `01_md_convert/result_check/convert_O/` | 가이드에 지정된 검증 통과 대기 경로. 현재 폴더는 없음 |
| [result_check/convert_F/](01_md_convert/result_check/convert_F/) | 변환 검증 실패 자료 |
| [kor_monitor_server.py](01_md_convert/_scripts/kor_monitor_server.py) | Korean 변환 진행 확인 도구 |
| [tech_monitor_server.py](01_md_convert/_scripts/tech_monitor_server.py) | Tech 변환 진행 확인 도구 |
| [ji_shorts_transcribe.py](01_md_convert/_scripts/ji_shorts_transcribe.py) | Ji Shorts 받아쓰기 도구 |
| [claude_gen/](01_md_convert/_scripts/claude_gen/) | 변환 실행·실패·재개 기록 |

## vault 운영 참고자료

| 문서 | 주제 |
|---|---|
| [Karpathy_LLM_wiki_gist_git.md](02_vault_ops/Karpathy_LLM_wiki_gist_git.md) | LLM Wiki 구조 참고자료 |
| [Obsidian with Claude Code](<02_vault_ops/tech_jaredrhod_How I Set Up Obsidian with Claude Code_260831.md>) | Obsidian과 에이전트 연결 참고자료 |

## 현재 지침·스킬·보관 위치

| 위치 | 역할 |
|---|---|
| [CLAUDE.md](../CLAUDE.md) | Claude 시작 지침과 양쪽의 공통 규칙 원본 |
| [AGENTS.md](../AGENTS.md) | Codex 시작 지침 전문. 여기서 바로 작업별 가이드로 간다 |
| [스킬 원본](../.claude/skills/), [Codex 연결](../.agents/skills/) | 두 환경에서 같은 `SKILL.md` 원본 사용. 스킬을 추가하면 Codex 연결도 한 개 등록 |
| [역할 원본](../.claude/agents/), [Codex 역할 설정](../.codex/agents/) | Brian·Dwight의 정의와 환경별 모델 설정. [역할별 메모리](../.claude/agent-memory/) 공유 |
| [공유 hook](../.claude/hooks/), [Claude 설정](../.claude/settings.json), [Codex 설정](../.codex/hooks.json) | 본질 점검, 대화 기록과 하루 마감 확인, turn 끝에 장부 없이 사라진 파일 감지([lesson-link-fix.py](../.claude/scripts/lesson-link-fix.py) `detect`), 이번 답에서 쓴 판의 비용 확정([quality-cost-tracking](../.claude/skills/quality-cost-tracking/SKILL.md)) |
| [_archive index](../_archive/_archive.md) | 이전 보관 자료의 vault 외부 이관 안내 |
| [이름_장부.md](이름_장부.md) | 파일·폴더를 옮기거나 이름을 바꾸거나 지운 기록(2026-12-23~). 옛 이름을 지금 자리로 찾는 곳 |
| [03_tech index](../03_tech/03_tech.md) | 일반 tech 학습 자료 찾기 |

## Codex 점검

1. 공통 규칙이나 스킬을 고칠 때 [codex_sync.py](../.claude/scripts/codex_sync.py)를 vault 루트에서 `.venv/Scripts/python.exe -B -I -X utf8 .claude/scripts/codex_sync.py`로 실행한다. 기본 실행은 차이와 연결 누락만 보고한다. 새 스킬은 먼저 Codex 연결을 등록한다.
2. 변경 범위를 검토하고 승인된 내용만 있을 때 같은 명령에 `--write`를 붙인다. Claude 원문에서 Codex 시작 지침과 스킬 설명으로만 반영한다. Codex 전용 대응 문구는 이 도구에서 관리한다. 시작 지침에 직접 쓴 변경은 재생성 때 덮어쓰므로 먼저 대조한다. 반영 뒤 차이가 0인지 확인한다.
3. [test_codex.py](../.claude/hooks/test_codex.py)를 `.venv/Scripts/python.exe -B -I -X utf8 .claude/hooks/test_codex.py -v`로 실행한다. 실제 마감 파일은 건드리지 않는다. 마감 등록 절차는 [Codex 마감 스킬](../.agents/skills/vault-day-close/SKILL.md)에 있다.

## Codex hook 승인

Ji만 승인할 수 있다. Codex는 폴더 주소의 글자까지 구별해 승인을 기억한다. VS Code 확장은 `c:\`로, 터미널은 `C:\`로 열려서 한쪽 승인이 다른 쪽에 닿지 않는다(2026-12-26 확인). 그래서 Codex를 쓰는 곳마다 따로 승인하고, [Codex 설정](../.codex/hooks.json)이 바뀌면 쓰는 곳마다 다시 승인한다. 승인 전에는 새 hook과 바뀐 hook이 돌지 않는다.

- VS Code: Codex 설정의 Hooks → From Projects → Trust. "Review hooks" 알림이 뜨면 Allow selected.
- 터미널: Codex를 켜고 `/hooks`에서 승인한다.
- 새 대화에서 [대화 기록](../01_inbox/conversation_log/conversation_log.md)의 `codex-turn` 표식은 기록 장치만 확인한다. 본질 점검은 Codex판 §6-5가 전달됐는지, Brian·Dwight는 각각 시작 자료의 끝 표시와 필수 스킬이 있는지 따로 확인한다.
