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
| [CLAUDE.md](../CLAUDE.md) | 현재 에이전트 규칙과 업무 기억 관리 기준 |
| [AGENTS.md](../AGENTS.md) | Codex 시작 지침. 공통 규칙서와 기존 파일을 여는 순서 |
| [스킬 원본](../.claude/skills/), [Codex 연결](../.agents/skills/) | 두 환경에서 같은 `SKILL.md` 원본 사용. 스킬을 추가하면 Codex 연결도 한 개 등록 |
| [역할 원본](../.claude/agents/), [Codex 역할 설정](../.codex/agents/) | Brian·Dwight의 정의와 환경별 모델 설정. [역할별 메모리](../.claude/agent-memory/) 공유 |
| [공유 hook](../.claude/hooks/), [Claude 설정](../.claude/settings.json), [Codex 설정](../.codex/hooks.json) | 본질 점검, 대화 기록과 하루 마감 확인, turn 끝에 장부 없이 사라진 파일 감지([lesson-link-fix.py](../.claude/scripts/lesson-link-fix.py) `detect`), 이번 답에서 쓴 판의 비용 확정([quality-cost-tracking](../.claude/skills/quality-cost-tracking/SKILL.md)) |
| [_archive index](../_archive/_archive.md) | 이전 보관 자료의 vault 외부 이관 안내 |
| [이름_장부.md](이름_장부.md) | 파일·폴더를 옮기거나 이름을 바꾸거나 지운 기록(2026-12-23~). 옛 이름을 지금 자리로 찾는 곳 |
| [03_tech index](../03_tech/03_tech.md) | 일반 tech 학습 자료 찾기 |

**Codex hook 승인**(Ji만 할 수 있다): Codex는 폴더 주소의 글자까지 구별해 승인을 기억한다. VS Code 확장은 `c:\`로, 터미널은 `C:\`로 열려서 한쪽 승인이 다른 쪽에 닿지 않는다(2026-12-26 확인). 그래서 Codex를 쓰는 곳마다 따로 승인하고, [Codex 설정](../.codex/hooks.json)이 바뀌면 쓰는 곳마다 다시 승인한다. 승인 전에는 새 hook과 바뀐 hook이 돌지 않는다.

- VS Code: Codex 설정의 Hooks → From Projects → Trust. "Review hooks" 알림이 뜨면 Allow selected.
- 터미널: Codex를 켜고 `/hooks`에서 승인한다.
- 확인: 새 Codex 대화에 한마디 하고, 그 turn의 [conversation_log.md](../01_inbox/conversation_log/conversation_log.md) 항목에 `codex-turn` 표식이 있으면 돈다.
