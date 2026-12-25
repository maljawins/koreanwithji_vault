# Brian walkthrough: Hangul-1 dwight판 수정 지시를 받았을 때

상태: 2026-12-12 메인 세션 작성(Ji 지시). 읽기만 해서 썼다. 이 문서 때문에 고친 파일은 없다.
대상: Ji, 메인 세션. Brian에게 주는 지시가 아니다. Brian MEMORY는 이 문서를 가리키지 않는다(가리킬지는 Ji가 정함).
무엇: Brian이 지금 있는 파일만 들고 수정 지시를 받으면 어느 파일의 어느 줄을 따라 무엇을 하게 되는지 따라가 본다. 길이 끊기거나 서로 다른 말을 하는 곳은 "끊김"으로 표시한다. 이 문서는 내용을 옮기지 않고 위치를 가리킨다(CLAUDE.md §5).
열지 않은 것: `instructions/revision_guide_v1.md`, `self_check_system_v1.md`(세션 지시), [_archive/](../../).

---

## 0. 가정한 부르기

- 위치: vault 맨 위(CLAUDE.md §10).
- 프롬프트: 최소로 "Hangul-1 dwight판 수정을 맡긴다"(D-261212-6의 뜻). 프롬프트에 무엇이 더 들어가야 하는지가 이 문서의 결론이다(§3).
- 부를 때 자동으로 들어가는 것: brian.md 본문, CLAUDE.md 본문, SubagentStart hook의 §6-5 문구(계획서 §4).

## 1. 단계별로 따라가기

| # | Brian이 읽는 것 (보내는 줄) | 하는 일 | 다음 지시가 거기서 닿나 | 끊김 |
|---|---|---|---|---|
| 1 | [.claude/agents/brian.md](../../../.claude/agents/brian.md) 시작 1~3 | MEMORY.md 직접 읽기, MEMORY가 가리킨 파일만 열기, CLAUDE.md 따르기 | 닿음 | 시작 2가 "지금 상태"와 "다음 할 일"을 가리키는데 MEMORY에는 "다음 할 일" 절이 없다. "다음:"은 "지금 상태" 둘째 줄 안에 있다 (끊김 A) |
| 2 | `brian/MEMORY.md` "지금 상태" 1·2줄 | 할 일 파악: Brian 수정본, `revisions/` 기록, 예측 셈 D-261212-5 | 계획서로 닿음(1줄 "흐름과 Ji가 정한 것은 계획서") | 2줄 "다음"에는 메모리 갱신, 예측 목록 먼저, 두 v1 가이드 작성이 없다. 계획서까지 가야 보인다. 3줄 "dwight 맥락 결과 대기"는 끝난 일 (끊김 B) |
| 3 | [261212_brian_dwight_계획.md §2](<../../../02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/261212_brian_dwight_계획.md#2. 단계>) 단계 3, §3 63·64행 | 순서 파악: 메모리 갱신(grilling 결과) → 예측 목록 → 수정본, 수정하며 두 v1 작성. 산출물 자리, 두 v1 경로, 재료, 백업 위치 | 닿음. 64행이 grilling 기록 `brian/grilling/261212_Hangul전정비_Round1.md`를 가리킴 | 없음. 단, 이 길은 MEMORY 1줄의 한 구절에만 걸려 있다 |
| 4 | grilling Round1 기록 Round 2~4 | 정한 것 파악: 재료 규칙(R2 Q3), 대사 step만 먼저(R2 Q4), Ji 확인 기준만(R3 Q4), 예측·판정 자리 `revisions/Hangul-1/`(R3 Q5), 메모리 반영(R3 Q7), 두 가이드 층(R4 Q1), 범위·업그레이드(R4 Q3·Q4) | 닿음 | R4 Q5가 "보류"로 끝난다. 18:26·18:38 Ji 답(v1 파일 = 재료와 같은 내용, Brian이 덮어씀, 링크는 v1로, 머리에 상태)이 없다. 계획서 63행에는 결과가 있어서 둘이 다르게 읽힌다 (끊김 C) |
| 5 | 메모리 갱신: `brian/decisions.md`, MEMORY | grilling 결과를 decisions와 MEMORY에 반영(R3 Q7) | 닿음 | decisions D-261212-1의 17·18행이 옛 이름 `self_check_system.md`, `revision_guide.md`를 적는다(지금은 instructions의 v1 파일, 재료 백업은 `대사_퀄리티_261208/`). D-261212-2 "결과가 나면 여기 단다"는 Round 1 Q2 결과가 안 달렸다. MEMORY "아직 없는 것"의 `revisions/: Hangul-1 ji_edit가 끝난 뒤부터`는 R3 Q5(수정 전에 예측 목록)와 부딪힌다. "있는 것" 표에 grilling Round1 기록과 `raw/261212_Brian_이해보고_revision_guide_v1전.md`가 없다 (끊김 D. Brian이 갱신하며 고칠 몫) |
| 6 | 입력 찾기: [dwight_index_Brian용.md](../../261212_brian_guide개편/dwight_index_Brian용.md)(MEMORY 1줄이 가리킴) | dwight판 위치, 지시서, 가이드 목록 파악 | dwight판 파일, 지시서는 닿음 | Dwight 보고 `dwight/reports/261212_Hangul-1_보고.md`를 아무 곳도 가리키지 않는다. 보고 §5 (a)~(e)와 §7은 수정의 핵심 입력인데 Brian이 못 찾는다 (끊김 E, 가장 큼). index의 "Brian이 고친 기록 `revisions/`"는 R3 Q5의 `revisions/Hangul-1/`과 다르다. index 가이드 목록의 ji_intention 줄은 dwight에게는 v3 뒤(D-261211-6)인데 표시가 없다 (끊김 F) |
| 7 | 기준 읽기: 지시서 §2·§3이 가리킨 것, `대사_guide_v3_초안.md`, 13 결정 셋, 기준 세 편, 실례집, outline v2, 레슨 계획 | dwight판을 같은 기준으로 다시 봄 + Brian 이해도(baseline, decisions, 판정사례표)로 Ji 입맛에 맞춤(D-261212-1) | 닿음. ji_intention은 CLAUDE.md §1-1 2(셀프 검토 자리)로 필요한 항목만 열 수 있다 | 없음 |
| 8 | 예측 목록 | dwight판을 본 뒤, 고치기 전에 `revisions/Hangul-1/`에 남김(D-261212-5, R3 Q5) | 닿음(계획서 단계 3, decisions) | 모양(파일 이름, 칸)은 정한 데가 없다. 이번에 Brian이 정하고 self_check_system_v1에 쓸 몫으로 읽힌다(R4 Q1 "예측 목록"은 self_check_system 층) |
| 9 | 수정본 쓰기 | 새 파일 `draft/Hangul-1_draft_v1_brian.md`, 고친 곳마다 수정 의도 주석. dwight판은 고치지 않음 | 닿음(계획서 §2·§3, D-261212-1). 레슨 폴더 안 새 판 파일은 CLAUDE.md §1-1 3이 승인 | production_guide_v3 92·159행 이름 규칙은 `{L}_draft_vN.md`이고 `_dwight`, `_brian`이 없다. Ji 결정(계획서 §3 62행)이 앞서니 막지는 않는다 (끊김 G, 작음) |
| 10 | 두 v1 가이드 덮어쓰기 | `instructions/revision_guide_v1.md`(고치는 법), `self_check_system_v1.md`(체계), 수정하며 같이 | 닿음(계획서 63행, R3, R4 Q1) | `instructions/`는 CLAUDE.md §1-1 3의 레슨 폴더 밖이다. Ji 승인 기록은 계획서 63행과 grilling R3 Q3뿐이다. Brian이 Hard Stop 1로 멈출 수 있다 (끊김 H) |
| 11 | 셀프 검토 | 두 v1을 쓰기 전까지는 production_guide_v3 §3 118행 잠정 방식(대사_guide대로 됐나 마지막 확인) | 닿음 | 없음 |
| 12 | 보고 | brian.md "Ji와 소통하는 법" 모양으로 메인에 돌려줌. 메인은 원문 그대로 Ji에게 | 닿음 | 이번 단계의 보고에 무엇을 담을지(수정 목록, 예측 목록 위치, 두 v1 요약, Ji에게 올릴 것)는 정한 데가 없다. Dwight 지시서 §5 같은 틀이 Brian에게는 없다 (끊김 I, 작음) |
| 13 | 하지 않는 것 | 레슨 계획 상태 칸에 Ji 확인을 적지 않음(Ji 판정 전), [_archive/261212_Hangul_draft/](../../261212_Hangul_draft/)와 잠정목록을 열지 않음 | 닿음(brian.md 지킬 것, D-261212-3) | 없음 |

## 2. 끊김 정리

| 끊김 | 어디 | 크기 | 누가 고치나 |
|---|---|---|---|
| E | Dwight 보고를 아무 데도 안 가리킴 | 막음 | 부르는 프롬프트, 또는 dwight index에 한 줄 |
| H | instructions 쓰기 승인이 Brian 시작 경로에 없음 | 멈출 수 있음 | 부르는 프롬프트 |
| B | MEMORY "다음"에 단계 3 순서와 두 v1이 없음 | 길이 계획서 한 구절에만 걸림 | 부르는 프롬프트. MEMORY는 Brian이 갱신(R3 Q7) |
| C | grilling 기록 R4 Q5 "보류" | 계획서와 다르게 읽힘 | 메인이 결과 한 줄 더함(그 기록은 메인이 씀) |
| D | decisions 옛 이름, D-261212-2 미기록, MEMORY 낡은 줄 | 작음 | Brian이 메모리 갱신 때(프롬프트에 짚어 줌) |
| F | dwight index revisions 자리, ji_intention 표시 | 작음 | 메인(index는 메인이 씀) |
| A | brian.md "다음 할 일" 절 이름 | 작음 | brian.md는 Ji가 정한 파일이라 Ji 결정 |
| G | production_guide 파일 이름 규칙 | 작음 | v3 확정 때 또는 지금 한 줄 |
| I | Brian 단계 3 보고 틀 없음 | 작음 | 부르는 프롬프트에 몇 줄 |

## 3. 길을 잇는 프롬프트 안 (따라가기에서 나온 것)

```
`.claude/agent-memory/brian/MEMORY.md`부터 읽어라. 이번 일은 `02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/261212_brian_dwight_계획.md` §2 단계 3이다. 정한 것은 `02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/grilling/261212_Hangul전정비_Round1.md` Round 2~4에 있다(Round 4 Q5 결과는 계획서 §3 63행).

순서
1. grilling 결과를 decisions와 MEMORY에 반영한다(Round 3 Q7). decisions D-261212-1의 옛 파일 이름, D-261212-2의 빈 결과, MEMORY "아직 없는 것"의 revisions 줄도 이때 맞춘다.
2. dwight판을 읽고, 고치기 전에 예측 목록을 `02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/self-check/`에 남긴다(D-261212-5).
3. `02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v2_dwight_02.md`는 고치지 않고, 같은 폴더에 `Hangul-1_draft_v3_brian_01.md`를 쓴다. 고친 곳마다 수정 의도 주석.
4. 수정하면서 `02_product/02_course_creation/instructions/04_revision/revision_guide_v1.md`와 `self_check_system_v1.md`를 덮어쓴다. Ji 승인 2026-12-12(grilling Round 3·4).

입력: Dwight 보고 `.claude/agent-memory/dwight/reports/261212_Hangul-1_보고.md`, Dwight 지시서 `02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/지시서/261212_Hangul-1_v2_dwight_02_대사_지시서.md`.

보고: brian.md 방식. 담을 것: 고친 곳 목록, 예측 목록 위치, 두 v1에 무엇을 썼나, Dwight 보고 (a)~(e)를 어떻게 했나, Ji에게 올릴 것.
```

## 4. 판정 데이터 한 줄

- D-261212-5는 Brian 수정본의 고친 곳을 "Ji가 원할 것" 예측으로 센다. Brian판이 나오기 전에 Ji가 dwight판에 의견을 주면 그 의견이 Brian 입력이 되어 예측이 오염된다. Ji 판정은 Brian판이 나온 뒤가 맞다(추정, D-261212-5에서).
