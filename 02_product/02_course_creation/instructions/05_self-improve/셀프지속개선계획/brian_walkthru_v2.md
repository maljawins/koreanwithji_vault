# Brian walkthrough v2: brian_guide 개편 뒤, Hangul-1 dwight판 수정 지시를 받았을 때

상태: 2026-12-12 메인 세션 작성(Ji 지시: "현재 brian의 상태로 [brian_walkthru_v2.md](brian_walkthru_v2.md)와 html"). 읽기만 해서 썼다. 이 문서 때문에 고친 파일은 없다.
대상: Ji, 메인 세션. Brian에게 주는 지시가 아니다.
무엇: [brian_guide.md](../../../../../.claude/agent-memory/brian/brian_guide.md)(SSOT) 개편 뒤의 Brian이, 지금 있는 파일만 들고 수정 지시를 받으면 어느 파일의 어느 줄을 따라 무엇을 하는지 따라가 본다. v1([brian_walkthru.md](../../../../../_archive/261214_세션기록정리/01_inbox/brian_walkthru.md))의 끊김 A~I가 어떻게 됐는지와 새로 보인 것을 적는다. 내용은 옮기지 않고 위치를 가리킨다([CLAUDE.md §5](<../../../../../CLAUDE.md#5. 문서 작성 원칙 (Single Source of Truth)>)).
시점: dwight 개편(질문 1)과 계획서 반영(질문 2) 전. 그 둘이 바꾸는 곳은 §3에 적었다.
열지 않은 것: [02_product/02_course_creation/instructions/04_revision/revision_guide_v1.md](../../04_revision/revision_guide_v1.md), [self_check_system_v1.md](../self_check_system_v1.md)(세션 지시), [_archive/](../../../../../_archive/).

---

## 0. 가정한 부르기

- 위치: vault 맨 위([CLAUDE.md §10](<../../../../../CLAUDE.md#10. Known Gotchas>)).
- 프롬프트: 최소로 "Hangul-1 dwight판 수정을 맡긴다". v1 결론(프롬프트로 길을 메움)은 쓰지 않는다. 길은 brian_guide가 맡는다.
- 자동으로 들어가는 것: [brian.md](../../../../../.claude/agents/brian.md) 본문, [CLAUDE.md](../../../../../CLAUDE.md) 본문, SubagentStart hook의 §6-5 문구.

## 1. 단계별로 따라가기

| # | Brian이 읽는 것 (보내는 줄) | 하는 일 | 닿나 | 남은 것 |
|---|---|---|---|---|
| 1 | [.claude/agents/brian.md](../../../../../.claude/agents/brian.md) 시작 1 | MEMORY.md 직접 읽기 | 닿음 | 없음 |
| 2 | [brian.md](../../../../../.claude/agents/brian.md) 시작 2 (+ MEMORY "지금 상태" 첫 줄) | 레슨 작업이라 [.claude/agent-memory/brian/brian_guide.md](../../../../../.claude/agent-memory/brian/brian_guide.md)를 끝까지 읽음 | 닿음 | 없음(v1 A 풀림: "다음 할 일" 절을 더는 가리키지 않음) |
| 3 | brian_guide §0, §1 | 맥락: [CLAUDE.md](../../../../../CLAUDE.md), production_guide_v3 전체, 계획서, glossary. 문서마다 읽는 법 | 닿음 | 없음 |
| 4 | brian_guide §2 | 역할 넷(지시서, 수정과 셀프 검토, dwight판 평가와 가이드 개선, 판정 뒤). dwight 일하는 방식: [.claude/agents/dwight.md](../../../../../.claude/agents/dwight.md), dwight MEMORY, 지시서 | 닿음 | dwight가 레슨과 상관없이 따르는 읽기 체계가 dwight MEMORY "맥락" 절과 지시서 §1~§5에 흩어져 있다. Brian이 "dwight가 어떤 길로 일했나"를 보려면 세 곳을 맞춰 읽어야 한다 (새 J) |
| 5 | brian_guide §3-1 | 공통: MEMORY, 이 문서, production_guide_v3, 레슨 계획 머리와 Hangul-1 항목 | 닿음 | 없음 |
| 6 | brian_guide §3-2 | 대사 기준: Hangul-1 지시서 §2 입력, §3 기준을 dwight가 읽은 그대로 | 닿음 | 없음 |
| 7 | brian_guide §3-4 1 | 메모리 갱신: grilling 결과를 decisions·MEMORY에 반영(R3 Q7) | 닿음 | 갱신할 낡은 줄이 그대로다: decisions D-261212-1 옛 이름, D-261212-2 빈 결과, MEMORY "아직 없는 것" revisions 줄, "dwight 맥락 결과 대기", "다음" 줄. Brian 갱신 몫이고 brian_guide가 앞선다 (v1 D 남음, 작음) |
| 8 | brian_guide §3-4 2 | 입력: dwight판, dwight 보고 [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_v2_dwight_02_보고.md](../../../production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_v2_dwight_02_보고.md) (§5, §7 항목마다) | 닿음 | 없음(v1 E 풀림) |
| 9 | brian_guide §3-4 3, 4 | 이해도(baseline, decisions, 판정 데이터, 빗나간 방향), ji_intention은 필요할 때 항목만 | 닿음 | 없음 |
| 10 | brian_guide §3-4 5 | 예측 목록 `revisions/Hangul-1/` | 닿음 | 폴더는 아직 없다(Brian이 만듦). 모양은 self_check_system_v1을 쓰며 정한다(열림, 정상) |
| 11 | brian_guide §3-4 6 | 수정본 [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v3_brian_01.md](../../../production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v3_brian_01.md), 고친 곳마다 수정 의도 주석 | 닿음 | 없음(v1 G는 §4에 "Ji 결정이 앞선다"로 적힘) |
| 12 | brian_guide §3-4 7 | 두 v1 덮어쓰기. 승인(R3 Q3, R4 Q1, 계획서 §3), 재료, 범위가 한 자리에 | 닿음 | 없음(v1 H 풀림). grilling 기록 R4 Q5 "보류"는 남았지만 v1 상태를 파일 머리와 계획서에서 읽게 해서 무해 (v1 C 남음, 무해) |
| 13 | brian_guide §3-4 8 | 가이드 개선 안: 같은 기준으로 dwight판을 평가해 dwight가 쓸 가이드를 고칠 안(Ji 2026-12-12) | 닿음 | 없음 |
| 14 | brian_guide §3-4 9, 10 | 셀프 검토(잠정 방식), 보고(담을 것 목록) | 닿음 | 없음(v1 I 풀림) |
| 15 | brian_guide §5 | 열지 않는 것: 대사 판단은 dwight와 같은 길, 두 v1은 설계 세션 규칙(Hangul_draft, 잠정목록 빼고) | 닿음 | 없음 |

## 2. v1 끊김이 어떻게 됐나

| v1 | 무엇 | 지금 |
|---|---|---|
| E | Dwight 보고를 아무 데도 안 가리킴 | 풀림: brian_guide §3-4 2, dwight index 행 |
| H | instructions 쓰기 승인이 시작 경로에 없음 | 풀림: brian_guide §3-4 7 |
| B | MEMORY "다음"에 단계 3 순서와 두 v1 없음 | 풀림: 순서는 brian_guide §3-4. MEMORY "다음" 줄 자체는 Brian이 갱신 |
| A | [brian.md](../../../../../.claude/agents/brian.md) "다음 할 일" 절 이름 | 풀림: [brian.md](../../../../../.claude/agents/brian.md) 시작 2를 바꿈 |
| F | dwight index revisions 자리, ji_intention 표시 | 풀림: index 행을 `revisions/{L}/`로, 문서 목록은 brian_guide §3-3(ji_intention은 넣지 않음) |
| I | Brian 단계 3 보고 틀 없음 | 풀림: brian_guide §3-4 10 |
| G | production_guide 파일 이름 규칙 | 적힘: brian_guide §4 |
| C | grilling 기록 R4 Q5 "보류" | 남음, 무해 |
| D | decisions 옛 이름 등 낡은 줄 | 남음, Brian 메모리 갱신 몫 |

## 3. 새로 보인 것

| | 무엇 | 크기 | 풀리는 곳 |
|---|---|---|---|
| J | dwight의 레슨 공통 읽기 체계가 dwight MEMORY "맥락"과 지시서 §1~§5에 흩어짐. Brian이 dwight의 길을 한 곳에서 못 봄 | 중간 | 질문 1([dwight_guide.md](../../../../../.claude/agent-memory/dwight/dwight_guide.md)) |
| K | 이름이 [dwight.md](<../../../../../.claude/agents/dwight.md>)인 파일이 둘: 정의 [.claude/agents/dwight.md](<../../../../../.claude/agents/dwight.md>), Brian용 index `.claude/agent-memory/dwight/dwight.md`. index 내용은 brian_guide와 겹침 | 작음 | 질문 1(index를 brian_guide로 합침) |
| L | 계획서 §3에 오늘 Ji 결정(brian_guide SSOT, 평가와 가이드 개선 보고, Brian의 dwight 접근)이 없음 | 작음 | 질문 2(계획서에 반영) |
| M | [brian.md](../../../../../.claude/agents/brian.md) "메모리에 쌓는 것" 표와 brian_guide §4 트리가 Brian 폴더를 둘 다 적음. 표는 무엇을 쌓나(Ji 결정), 트리는 레슨 작업에서 어디에 쓰나로 목적이 달라 지금은 둠 | 작음 | 겹침이 어긋나기 시작하면 표를 트리 포인터로 |

## 4. 결론

- Brian은 최소 프롬프트로 [brian.md](../../../../../.claude/agents/brian.md) → brian_guide 한 문서를 따라 수정 일을 끝까지 할 수 있다. 막는 끊김은 없다.
- 남은 것은 dwight 쪽 구조(J, K)와 계획서(L)이고, 질문 1·2가 맡는다.
