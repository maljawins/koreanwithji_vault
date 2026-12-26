# harness 총plan

> **이 문서**: 2026-12-21에 시작한 "체계 audit 및 streamline: 대사 작성 harness"의 전체 계획이다. 무엇을 왜 어떤 순서로 하는지 본다.
> **진행 상태는 여기 없다.** 지금 어디까지 왔는지, Ji가 정할 것, 위험은 [harness_진행현황_261226.html](harness_진행현황_261226.html)에만 적는다. 이 문서는 계획이 바뀔 때만 고친다(Ji 2026-12-26).
> 폴더 안 파일의 역할은 [12-21_audit.md](12-21_audit.md).

## 1. 왜: 판별 기준 넷

작업 하나가 맞는지는 이 넷으로 가린다. 전부 Ji가 정했다.

1. **한 표시 한 뜻**: 한 이름은 한 뜻만 가진다(Round 15 Q3).
2. **처음부터 지금 양식이었던 것처럼**: 옛 이름을 다리 표기로 버티지 않는다. 기록과 _archive까지 맞춘다(Round 12 Q7, Round 13 Q4).
3. **agent가 길을 잃지 않는다**: 어느 세션이 어느 문서를 읽든 링크를 따라 바로 그 파일, 그 절에 닿는다(Ji 2026-12-23).
4. **땜질 금지**: 새 표기나 짐작을 만들지 않는다. 정한 규칙(장부, 링크 방식, CLAUDE.md §5)으로만 고치고, 안 풀리면 Ji에게 묻는다(Ji 2026-12-24).

## 2. 전체 계획 한눈에

```mermaid
flowchart LR
  A["항목 1 · Track A<br/>대사 작성 파일 체계<br/>5단계"] --> B["항목 1 · Track B<br/>링크·이름 체계<br/>13단계"]
  B --> C["항목 2<br/>작성log"]
  C --> D["항목 3<br/>spector 셀프 개선"]
  D --> E["마무리<br/>vault에 반영하고<br/>이 폴더는 _archive로"]
```

| 묶음 | 무엇을 이루나 | 자세한 문서 |
|---|---|---|
| Track A (항목 1) | 한 레슨에 쓰는 파일이 레슨 폴더 하나에 모이고, 이름만 보고 누가 쓴 몇 번째 판인지 안다 | [harness_대사작성파일체계_261226.html](harness_대사작성파일체계_261226.html) |
| Track B (항목 1에서 커짐) | 파일을 옮기거나 이름을 바꿔도 링크와 작업 맥락이 끊기지 않는다 | [link-fix-system_261226.html](link-fix-system/link-fix-system_261226.html) |
| 항목 2 | 판마다 든 시간과 비용을 손으로 옮겨 적지 않고 한 표에서 본다 | 이 문서 [§5](<harness_총plan_261226.md#5. 항목 2: 작성log>) |
| 항목 3 | dwight와 Brian이 지난 레슨의 피드백과 FINAL에서 배운다 | 이 문서 [§6](<harness_총plan_261226.md#6. 항목 3: spector>) |
| 마무리 | audit에서 정한 것이 vault의 정본 문서에만 남는다 | 이 문서 [§7](<harness_총plan_261226.md#7. 마무리>) |

## 3. Track A: 대사 작성 파일 체계

레슨 산출물이 다섯 곳에 흩어져 있던 것을 레슨 폴더 하나로 모은다.

1. 체계안 확정
2. 파일 옮기기, 보관, 삭제
3. 지난 레슨 draft를 새 이름으로: `{L}_draft_v{N}_{담당}_{NN}.md`
4. vault 전체의 링크, 이름, 규칙 문장, 스크립트를 한 번에 맞춤
5. 세 환경(Claude, Codex, Omni)에서 도는지 확인

규칙의 정본은 [production_guide_v3.md §5](<../02_course_creation/instructions/production_guide_v3.md#5. 판, 폴더, 파일>)다.

## 4. Track B: 링크·이름 체계

파일을 옮기는 순간 맥락을 장부에 적고, 링크는 그 기록과 실제 파일로 고친다. 기준은 VS Code와 파일 그 자체다(Ji 2026-12-25).

| 단계 | 무엇 |
|---|---|
| 1~2 | 링크 규칙과 계획 |
| 3~5 | 도구와 시험, [이름_장부.md](../../_vault_setup/이름_장부.md), turn 끝 감지(`detect`) |
| 6~9 | 옛 이동 기록 되채우기, 문서 맞추기, 기존 링크 변환 |
| 10~12 | VS Code 기준으로 시험, 도구, 지침을 다시 맞춤 |
| 13 | Codex 감지 켜기, GitHub 백업 |

규칙의 정본은 [CLAUDE.md §5](<../../CLAUDE.md#5. 문서 작성 원칙 (Single Source of Truth)>), 도구는 [lesson-link-fix SKILL](../../.claude/skills/lesson-link-fix/SKILL.md)이다.

## 5. 항목 2: 작성log

- **정해진 것**(Round 9 Q1~Q4): draft 맨 위 frontmatter가 원본이고 [작성log.xlsx](../02_course_creation/작성log.xlsx)는 그것을 모은 표다. frontmatter로 xlsx를 채우는 스크립트를 만든다. 점수와 토큰소모율은 Ji가 xlsx에만 넣는다.
- **만드는 방법**(Ji 2026-12-26): [quality-cost-tracking](../../.claude/skills/quality-cost-tracking/SKILL.md) 스킬. draft나 conti를 쓰면 Ji가 말하지 않아도 같이 열리고, 실제 토큰 기록에서 세어 머리 칸과 시트를 채운다. 작업 하나는 그 지시의 답이 끝날 때까지다. 금액은 작성log.xlsx의 `token단가` 시트로 계산한다. turn 끝 hook이 마지막 답까지 더해 확정한다. 옛 행도 같은 기준으로 다시 세어 넣었다.

## 6. 항목 3: spector

```mermaid
flowchart LR
  W1["지시서<br/>메인 세션"] --> W2["V1<br/>dwight"] --> W3["V2<br/>brian 수정"] --> W4["ji판 ⇄ ji_edit판<br/>Ji · Ji+세션"] --> W5["FINAL<br/>Ji 확정"]
  W2 -. "Ji 맘에 안 들면 재작성" .-> W2
  W3 -. "Ji 맘에 안 들면 재작성" .-> W3
  W5 -.-> S["spector<br/>피드백과 FINAL을 데이터로"]
```

Ji가 시작하라고 할 때 기획한다. 기획에서 정할 것은 다섯이다.

1. 셀프체크 데이터의 자리와 분류. 레슨 폴더 `self-check/`의 체계와 `05_self-improve/data/`를 만들지(잠정)
2. 보관해 둔 재료 [261224_brian-memory_before_audit/](../02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/)를 어떻게 쓸지. 옛 Brian 메모리와 2026-12-24 손보기 전 Brian·dwight 문서 원문이 들어 있다
3. `05_self-improve/` 폴더 재정리
4. self_check B2 자리(잠정, Round 13 Q7)와 옛 파일 안 Ji 결정의 쓰임(잠정, Round 14 Q1)
5. 링크 조사에서 "사람이 가름"으로 남긴 3곳

## 7. 마무리

1. 항목 1~3에서 정한 규칙이 정본 문서(CLAUDE.md, production_guide_v3, glossary, 스킬)에 다 들어갔는지 확인한다.
2. 이 폴더에만 있는 규칙이 있으면 정본으로 옮긴다.
3. 이 폴더를 `_archive`로 옮긴다(Ji 2026-12-26).

## 8. 결정의 근거

| 알고 싶은 것 | 열 문서 |
|---|---|
| Ji가 왜 그렇게 정했나 | [grilling 기록](../02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/grilling/261221_harness_파일정리_grilling.md) Round 1~16, [conversation_log](../../01_inbox/conversation_log/conversation_log.md) 2026-12-21 21:04부터 |
| 옛 이름이 지금 어디 있나 | [이름_장부.md](../../_vault_setup/이름_장부.md), 또는 vault 맨 위에서 `python -I .claude/scripts/lesson-link-fix.py where 이름` |
| 옛 기록의 "dwight v1" 같은 말이 어느 판인가 | [harness_대사작성파일체계_261226.html](harness_대사작성파일체계_261226.html) 부록 A |
