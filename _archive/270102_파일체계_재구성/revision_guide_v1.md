# revision_guide v1 (고치는 법)

> **지금 상태 (2026-12-13, Brian)**
> - 2026-12-24 (Ji): Brian은 dwight판 검토와 수정, Brian판, 보고만 맡는다. 셀프 검토 체계(예측 목록, 판정, 이해도 셈, 지시서 개선 제안)는 spector로 새로 기획한다. §0, §1-1을 맞췄다. §2는 Brian이 해 본 방법의 기록이다.
> - v1 첫 판이다. Brian이 Hangul-1 v2_dwight_02, v2를 실제로 고치면서 재료 파일을 덮어썼다(Ji 2026-12-12, [261212_Hangul전정비_Round1.md](../../02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/grilling/261212_Hangul전정비_Round1.md) Round 3 정정, Round 3 Q3).
> - 본문 §1에는 Ji가 확인한 기준만 둔다(Round 3 Q4). Hangul-1에서 해 본 방법은 Ji 판정 전이라 §2에 따로 두었다. 기준이 아니다. 이 가이드를 고칠 안은 메인 세션이 근거를 붙여 올리고, Ji가 "응"하면 고친다(Ji 2026-12-24). 파일 판 번호는 Ji가 "올려"라고 할 때만 바꾼다(Round 4 Q4).
> - 나눔(Round 4 Q1 (나)): 이 파일은 고치는 법이다(판별, 고치고 두고 올리는 것, 고친 곳 찾기, 주석과 기록 모양. Ji 전 Brian의 dwight판 수정과 Ji 뒤 수정 반영 둘 다). 셀프 검토 체계는 spector로 새로 기획한다(Ji 2026-12-24).
> - 2026-12-15 Brian(Hangul-2 v1_dwight_01 수정, brian_guide B1 하는 것 3): §2에 Hangul-2에서 더한 방법(근거 칸, 렌즈 빔/덧댐, 최고 예 옮김 표시, Ji의 선택과 v4 시험 행), §3 두 줄 닫힘, §1-1 brian_guide 포인터를 지금 절 이름(B1)으로.
> - 2026-12-18 Brian(Hangul-3 v1_dwight_01 수정, brian_guide B1 하는 것 3): §2에 Hangul-3에서 더한 방법(V4-006 미리보기 What, V4-008 placeholder 명시적 연결, V4-009 불필요한 안내 제거 패턴, V4-001 중복 romanization 제거, §5-3 약속 닫기 Summary).
> - 옛 [재료] 절은 지웠다. 원문은 백업 [02_product/02_course_creation/instructions/05_self-improve/재료/revision_guide_v1_재료.md](../../02_product/02_course_creation/instructions/05_self-improve/재료/revision_guide_v1_재료.md)의 [재료] 절에 그대로 있다(예시 1-2 v9, Hangul-6 outline 1차에서 해 본 것, Ji의 영어도 검토하는 풀이 안, 레슨 계획에 미치는 영향, 다른 섹션 결정이 확인된 섹션에 닿을 때, 근거: Ji가 둔 문장과 Ji가 직접 고친 문장).

레슨 제작 중에는 §1 [확정]만 따른다. 좋은 논리와 좋은 대사의 판단 기준은 담지 않는다(outline_guide, 대사_guide_v4, display_guide 소관).

## 0. 맡는 것

- 레슨을 가리지 않는다. 단계는 대사 step부터 쓴다. outline과 conti 수정은 §3 [열림](Round 2 Q4, Round 4 Q3).
- 두 자리를 맡는다(Round 4 Q1 (나)).
  - Ji에게 내기 전: Brian이 대사 agent의 판을 고친다. §1-1.
  - Ji 확인 뒤: Ji의 수정이나 피드백(ji판 포함)을 반영한다. §1-2.

## 1. [확정] Ji가 정한 것: 따른다

### 1-1. Ji에게 내기 전: 대사 agent의 판을 고칠 때

- Brian이 할 일은 dwight판 검토와 수정, Brian판, 보고다(Ji 2026-12-24, [02_product/02_course_creation/instructions/05_self-improve/decisions.md](../../02_product/02_course_creation/instructions/05_self-improve/decisions.md) D-261224-1).
- 대사 agent(dwight)와 Brian은 따로 일한다. Brian은 dwight판을 고치지 않고 Brian 수정본을 따로 내며, Ji가 두 판을 함께 본다(D-261212-6, [02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/261212_brian_dwight_계획.md §3](<../../02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/261212_brian_dwight_계획.md#3. Ji가 정한 것 (2026-12-12)>)). 고친 곳마다 수정 의도를 주석으로 단다(같은 계획서, [.claude/agent-memory/brian/brian_guide.md §3](<../../.claude/agent-memory/brian/brian_guide.md#3. 작업 카드>) B1).
- Brian은 대사 agent의 지시서를 쓰지도 직접 고치지도 않는다. 지시서는 메인 세션이 쓴다(D-261212-7).
- 무엇을 어떤 순서로 읽고 어디에 쓰는지는 [brian_guide.md §3](<../../.claude/agent-memory/brian/brian_guide.md#3. 작업 카드>) 작업 카드가 정한다(Ji 2026-12-12).
- 평가 기준은 최신 기준이다(Ji 2026-12-13). 대사 agent가 쓴 뒤 기준이 바뀐 자리는 원인 칸에 그렇게 적는다. 무엇을 어떤 기준으로 평가하는지는 [brian_guide.md §3-2](<../../.claude/agent-memory/brian/brian_guide.md#3-2. 평가 기준과 dwight가 받은 기준 (Ji 2026-12-12, 2026-12-13)>)다.

### 1-2. Ji 확인 뒤: Ji의 수정과 피드백을 반영할 때

(재료 파일의 [확정] 줄을 그대로 옮겼다. 줄 안의 "→ 닫힘", "→ 방향 바뀜" 표시도 그대로다.)

- 판별 질문 문구는 아직 하나도 확정되지 않았다. 아래 흐름이 확정이어도 그 안의 판별 질문 문구는 초안이다. 이 가이드를 작업하면서 정한다(Ji 2026-12-02).
- **계기**: 옛 판 실패가 가장 많이 몰린 곳이 수정 단계다(방식-1-03: "이유 빈칸은 하나씩 묻는다"로 Ji 몫 빈칸 43개, 방식-2: 짚은 것만 고치는 땜질, 방식-3: Ji가 둔 문장을 Agent가 고치거나 재검토를 요청한 Ji 문장을 그대로 둠). 수정은 outline에도 대사에도 걸쳐 있어 한쪽 가이드에 넣으면 다른 쪽이 빈다.
- **맡는 일**(Ji 2026-12-02): 이미 Ji에게 낸 산출물(outline, 대사, conti)에 Ji의 수정이나 피드백이 들어왔을 때. 1) 수정된 내용의 판별 기준과 수정 작업의 정확한 절차·원칙, 2) 논리 영역이면 outline_guide를 따르게 함, 3) 영어 대사 영역이면 대사_guide를 따르게 함. 화면 영역이면 display_guide(판별과 흐름은 아래). 끝에 근거표 갱신 제안(옛 Step 9, [ji_intention.md §4](<../../02_product/02_course_creation/instructions/05_self-improve/ji_intention.md#4. 이 문서를 고치는 법>) 방식. Agent가 제안하고 Ji가 "응"하면 넣는다). 좋은 논리와 좋은 대사의 판단 기준은 담지 않는다(각 가이드 소관). 셀프 검토에서 나온 수정까지 다룰지는 셀프 점검 체계를 정할 때 정한다. (→ 닫힘: 다룬다, Round 4 Q1 (나), 위 §0.) Ji는 이 가이드가 레슨 계획, outline, 대사, conti까지 모든 수정에 관한 지침을 다룬다고 했다(2026-12-03).
- **이미 정한 것**
  - 수정을 논리와 대사로 가른다(Ji 2026-12-02). 판별 질문 초안: 고친 이유가 주장, 순서, 연결이 틀려서인가(논리), 뜻은 맞는데 원어민이 그 자리에서 할 말이 아니라서인가(대사)?(ji_intention §0)
  - outline, draft 모두 수정기록을 거쳐 다음 판으로 간다. outline은 판마다 파일 하나다(production_guide_v3 §5. 1차·2차는 2026-12-08 대사 퀄리티 Round 32 Q1로 없어짐). outline의 다음 판은 Ji가 그 outline 판을 보고 준 피드백으로 만든다. ji판과 ji_edit판은 draft에만 있다(Ji 2026-12-02).
  - edit_log "Ji 의도 칸"은 없앤다(Ji 2026-12-02).
  - Ji가 피드백을 목록 파일로 주는 방식(1-2 v8 "수정제안")은 여기서 Ji 검수 형식으로 다룬다(Ji 2026-12-02).
- **draft ji판의 수정이 레슨 논리에 영향을 줄 때**(Ji 2026-12-02, 안의 판별 질문 문구는 초안)
  - 왜: 대사 step의 입력은 확정된 outline 2차뿐이다. (→ 닫힘, 2026-12-08 대사 퀄리티 Round 29 Q2·Round 32 Q1: outline은 한 번이고, 입력에 raw와 앞 레슨 대사가 더해졌다. 논리의 정본은 Ji가 확인한 outline이라는 아래 이유는 그대로다. production_guide_v3 §0·§4.) draft에서 바뀐 논리가 outline에 들어가지 않으면 다음 수정이나 셀프 검토가 옛 논리를 기준으로 돌아, Ji가 새로 짠 논리를 Agent가 옛 논리로 되돌릴 수 있다(재료 파일 [재료] "근거: Ji가 둔 문장과 Ji가 직접 고친 문장"의 문제 1: 1-1 v5에서 Agent가 v3 문장을 되살림). 그래서 outline을 논리의 정본으로 계속 맞춰 둔다.
  - 흐름
    1. 판별 질문으로 ji판 수정을 논리와 대사로 나눈다.
    2. 나단계 판(Ji와 메인 세션이 쓰며 판 규칙은 [production_guide_v3](../../02_product/02_course_creation/instructions/production_guide_v3.md) step 3)을 먼저 쓴다. Ji의 수정이 들어간 ji_edit이 Ji의 최신 결정이고, outline보다 앞선다(Ji 2026-12-13, [Hangul-1 ji_01 grilling](../../02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/grilling/261213_Hangul-1_ji_01_grilling.md) Round 3 Q4-1·Q4-4, Round 4 Q4, 과정_기록 #86).
    3. 논리 수정은 FINAL 뒤 outline 새 판에 한 번에 옮긴다(Ji 2027-01-01, production_guide_v3 §2 step 3 잠정 체계. 그 전에는 나단계 판마다 옮겼다). 수정기록의 계기는 FINAL 링크로 적는다. "outline의 다음 판은 Ji가 그 outline 판을 보고 준 피드백으로 만든다"는 규칙의 유일한 예외다(ji판 자체가 Ji의 피드백이다).
    4. 같은 자리에서 Agent가 영향 범위를 찾는다. 바뀐 논리와 부딪히는 다른 문단과 부분, 빠진 정보가 다른 부분에서 필요한지. Ji 논리 자체에 허점이 보이면 고치지 않고 짚어서 묻는다.
    5. 나단계 판의 Ji 보고 맨 위에 논리가 어떻게 바뀌었는지, Agent가 다른 자리를 어디 고쳤는지 묶어 둔다. (→ 바뀜 2026-12-15 총점검: 옛 4 "outline 1차가 바뀌는지로 길을 가른다(1차까지 바뀌면 outline부터 Ji 확인)"는 outline이 한 번이 되고(Round 32 Q1) ji_edit 먼저(#86)가 되어 없앰. Hangul-1이 이 순서였다.)
    6. 영어만 고친 수정은 바로 대사_guide로 간다.
- **Ji가 화면 지시를 고쳤을 때**(Ji 2026-12-02, 판별 질문 문구는 초안): 판별을 논리, 대사, 화면 셋으로 나눈다. 화면 수정은 화면이 맡는 일이 바뀌었는지, 보여 주는 방식만 바뀌었는지로 가른다. 판별 질문 초안: "화면이 맡는 일(무엇을 화면이 보여 주고 무엇을 대사가 말하나)이 바뀌었나, 보여 주는 방식(배치, 타이밍, 화면 글자, 효과)만 바뀌었나?"
  - 방식만 바뀜: display_guide를 따라 conti 다음 판을 만든다.
  - 맡는 일이 바뀜: 화면 역할은 논리다. draft 새 판에서 화면 메모와 그에 걸린 대사를 고친다(화면 메모는 대사 step에서 단다, Ji 2026-12-08). Ji가 고른 화면 재료가 바뀌면 outline 새 판에도 맞춘다. 화면이 새로 맡은 것을 대사가 다시 말하면 줄이고, 화면에서 빠진 것을 대사가 맡아야 하면 대사를 고친다(대사_guide). draft 새 판과 conti 새 판을 같이 내고 Ji 확인은 한 번이다. outline 논리까지 바뀌면 outline 새 판도 같이 내고 Ji 확인은 그대로 한 번이다(§1-2 흐름 5. 2026-12-15 총점검에서 바뀜, 옛: "outline 1차까지 바뀌면 outline 새 판부터 Ji 확인").
  - outline의 화면 재료(Ji가 고른 것)에 준 Ji 피드백은 다른 outline 피드백과 같다. 대사 확인에서 화면 메모에 준 피드백은 대사 피드백과 같이 다룬다.
- **피드백을 규칙으로 만들지 않는다**(대사_guide_v1 §8, Ji 2026-12-04 outline_guide grilling에서 이 가이드 몫으로 정함): Ji의 수정은 그 문장, 그 자리에서 내린 판단이다. 언제나 맞는 규칙으로 일반화하면 Agent가 규칙을 지키느라 학생을 보지 못한다. 반영할 때는 그 이유가 어느 원칙에서 나왔는지 보고, 같은 원칙이 걸리는 다른 자리도 그 원칙으로 판단하되 Ji의 표현을 복사하지 않는다. outline_guide §0이 같은 방향으로 쓴다.
- **Ji가 ji판이나 대사 수정 피드백에서 그 자리에 들어갈 내용을 한국어로 썼을 때**(Ji 2026-12-12, `대사_guide_v3` grilling Round 2 Q5): Ji의 첫 작업 지시를 따른다. 한국어로 쓴 대사의 느낌, 메시지, 뉘앙스를 100% 영어로 살린다. 한국어 문장의 순서를 억지로 유지할 필요 없고, 필요하면 순서를 바꾼다. 그대로 직역하는 게 어색하면 의역한다([_archive/261205_lessons정리/Level_1/1_How_Korean_works/before_대사_guide_v1/_edit/01_ji/1-1_draft_v2_ji_01.md](../261205_lessons정리/Level_1/1_How_Korean_works/before_대사_guide_v1/_edit/01_ji/1-1_draft_v2_ji_01.md) 26~29행, ji_intention 대사-1). 처음부터 쓰는 대사 작업에는 해당하지 않는다. Ji가 영어로 쓴 문장을 다듬는 법은 대사_guide(생각 순서, 리듬, 강조는 둔다, Round 31 Q2).

## 2. Ji 판정 전: Hangul-1에서 해 본 것 (기준이 아니다)

Brian이 2026-12-13 Hangul-1 `v2_dwight_02`, `v4_dwight_03`을 고치며 쓴 방법이다. §1로 올릴 안은 메인 세션이 낸다(Ji 2026-12-24). 이 절에서 예측 목록, 판정, 셈, 개선 안 재료에 닿는 줄은 Brian이 셀프 체크를 맡던 때의 기록이고, 지금 Brian의 일이 아니다. 실물: [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v6_brian_03.md](../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v6_brian_03.md), [Hangul-1_draft_v5_brian_02.md](../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v5_brian_02.md), 예측 목록 [261213_Hangul-1_v2_dwight_02_예측.md](../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/self-check/261213_Hangul-1_v2_dwight_02_예측.md), [261213_Hangul-1_v4_dwight_03_예측.md](../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/self-check/261213_Hangul-1_v4_dwight_03_예측.md).

- **판별 하나: 기준 줄을 댈 수 있는가.** 고칠 곳마다 대사_guide_v4의 절, outline의 칸, 레슨 계획의 행 가운데 하나를 댄다. 대지 못하면 고치지 않고 "두고 본 곳"에 이유를 적거나 Ji에게 올린다. 취향으로 고치면 Ji 판정에서 Brian 이해도와 취향이 섞인다.
- **최소 수정.** 대사 agent의 판을 Brian이 처음부터 쓴 판으로 갈아 끼우지 않는다. 대사 agent의 문장이 기준에 맞으면 Brian 판과 달라도 둔다. 여러 판에 같은 문제가 있으면 같은 결정과 같은 문구로 다룬다.
- **고친 뒤 흐름 다시 듣기.** 주석, 제목, 화면 메모를 뺀 대사만 이어 읽는다. 고친 문장이 앞 문장과 겹치거나, 옮긴 문장의 연결어와 지시어가 새 자리에서 닿지 않는 곳이 여기서 나왔다(Hangul-1 V1-02, V1-08, V1-12와 V2-06의 문구).
- **주석 모양.** 고친 곳 바로 뒤에 `<!-- Brian 수정 V{판}-NN: 전 "..." / 이유: ... / 기준: ... / 원인: ... / 출처: ... -->`. ID 하나에 이유 하나. 같은 ID를 예측 목록, 수정본 주석, 보고 표에서 1:1로 쓴다. 대사 agent의 의도 주석은 데이터라 그대로 두고, 수정으로 맞지 않게 된 것은 Brian 주석에서 짚는다. 수정본 머리에 원본 이름, 평가 기준, 예측 목록 위치를 적는다.
- **원인 갈래.** 고친 곳마다 왜 생겼는지 하나를 고른다. 지시서 개선 제안과 가이드 개선 안의 재료다.
  - 실행: 받은 기준에 있는데 못 지킴.
  - 기준이 새로 생김: 평가 기준이 쓴 때의 기준보다 새것이라 생김(Hangul-1 v1은 대사_guide_v3_초안으로 썼고 v3로 평가함). 대사 agent 탓이 아니다.
  - 기준 빈 곳: 지금 기준으로도 판단이 바로 서지 않음.
  - 대사 agent의 길: 정의, dwight_guide, 지시서, 맥락이 준 길 때문에 생김. Hangul-1 두 판의 고친 곳에는 이 갈래가 없었다. 길에서 생긴 일(예: v2 지시서가 Read 행 범위를 주지 않아 허용 밖을 읽음, 대사에는 쓰지 않음)은 지시서 개선 제안으로 올렸다.

Hangul-2 `v1_dwight_01`(2026-12-15)에서 더한 것. 실물: [02_product/02_course_creation/production/02_Hangul/2_Consonants/draft/Hangul-2_draft_v2_brian_01.md](../../02_product/02_course_creation/production/02_Hangul/2_Consonants/draft/Hangul-2_draft_v2_brian_01.md), 예측 목록 [261215_Hangul-2_v1_dwight_01_예측.md](../../02_product/02_course_creation/production/02_Hangul/2_Consonants/self-check/261215_Hangul-2_v1_dwight_01_예측.md).

- **근거 칸**: 위 "기준 줄"을 가이드 절만이 아니라 프로필, 실례집 §11-4, v4 재료 행까지 넓혀 적는다(Hangul-2 바퀴 grilling Round 2 Q3). 레슨이 쌓이면 어느 근거로 고친 곳이 Ji에게 받아들여지는지 근거별로 셀 수 있게 하려는 것이다(brian_guide B3 기준별 표).
- **렌즈 칸(V4-007 시험 중)**: 고친 곳이 4MAT·CLEAR 렌즈에 걸리면 빔(설명 기능이 비어 학생이 왜, 어디에 붙여, 무엇을 남길지 놓침) / 덧댐(렌즈를 채우려고 물음, 다시 짚기, 맺음, 안내를 더함)을 가르고, 걸리지 않으면 "걸리지 않음"으로 적는다. 일은 필요한데 안내 모양으로 한 자리는 "덧댐(모양)"으로 적고 내용만 남겼다(Hangul-2 V1-03).
- **최고 예 옮김 표시**: 대사 agent 문장이 실례집 §11-4 예의 낱말과 문장 틀을 옮겼으면 예측 목록에 따로 적었다. Hangul-2에서는 첫 문장이 H1 L152 맺음 문구를 옮겼다.
- **Ji의 선택과 v4 시험 행이 부딪히는 듯할 때**: outline "Ji의 선택"에 적힌 말을 v4 시험 행이나 outline의 (Agent) 줄을 근거로 빼지 않는다. Ji의 선택은 Ji가 확인한 outline의 결정이고, v4 시험 행은 대사_guide_v4보다 뒤에 서는 시험 원리다(v4 재료 머리). 판별: "이 문장을 빼는 근거가 시험 행이나 (Agent) 줄인데, Ji의 선택이 그 말을 적었는가? 그러면 말은 남기고 모양만 고친다." Hangul-2 V1-01(지난 레슨 짚기), V1-04(ㄹ은 R도 L도 아님)가 여기서 나왔다. Ji 판정 전이다.
- **고친 문장 수**: dwight판 문장은 [판정사례표_셈.py](../../02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/grilling/판정사례표_셈.py) `sentences()`로 나누고, Brian판의 어느 문장과도 difflib 유사도 0.9 미만이면 "고친 문장"으로 센다(brian_guide B2 운명 표와 같은 문턱). 0.9 이상이지만 손댄 문장(연결어 하나 등)은 따로 적는다.

## 3. [열림] 아직 정하지 않은 것

- 판별 기준과 절차·원칙 본문, Ji가 둔 문장과 Ji가 손대지 않은 문장 다루는 법, 수정기록 형식(바뀐 문장을 전부 적을지 포함), Ji 검수 형식(수정제안 목록, conti 수정 형식 포함), 화면 수정 흐름의 본문, 근거표 갱신 제안 방식.
- 재료 파일 [재료] "레슨 계획에 미치는 영향": 수정 고리 끝에 경우를 어떻게 가려 갱신안을 낼지, outline 결과 확인을 누가 언제 하는지. 그때 input_guide §6, 레슨 계획 머리 "고칠 때", production_guide_v3 §4의 그 줄을 함께 맞춘다. 레슨 계획 갱신 규칙을 어느 문서에 둘지(Ji 의견은 revision_guide, log 2026-12-03 16:06).
- 재료 파일 [재료] "다른 섹션 결정이 확인된 섹션에 닿을 때": 재검토 필요가 붙은 레슨의 산출물을 어떤 수정 고리로 다시 열지, "레슨 계획에 미치는 영향" 표와 어떻게 합칠지.
- Ji의 직접 수정 기준 문제 3: 기준이 없어 Ji의 판단이 판마다 바뀌어 기록됐다(문제 1·2는 재료 파일 [재료] "근거: Ji가 둔 문장과 Ji가 직접 고친 문장").
- 수정기록을 나중에 셀프 점검 체계가 분석할 수 있는 모양으로 남기기(2026-12-04 문서 정리. [self_check_system](../../02_product/02_course_creation/instructions/05_self-improve/self_check_system_v1.md)은 feedback 기록을 분석해 만든다). Hangul-1에서 해 본 모양은 §2 "주석 모양"과 "원인 갈래".
- ji_intention 방식-2·3의 "원칙 위치: (작성 후 연결)"을 이 가이드를 쓰면서 연결한다.
- **논리와 대사를 가르는 판별 질문을 다시 본다**(Ji 2026-12-07, 대사_guide_v2 세션): 문장과 문장 사이의 논리는 대사 Agent가 만든다. 지금 판별 질문 초안(위 §1-2, ji_intention §0)은 "주장, 순서, 연결이 틀려서" 고쳤으면 논리로 보내서, Ji가 ji판에서 문장 둘의 연결만 고쳐도 outline 새 판으로 간다(production_guide_v3 §4). 안: 레슨과 문단의 논리(무엇을 어떤 순서로 이해시키나)가 바뀌었으면 outline으로, 문장 사이 연결만 바뀌었으면 대사로 다룬다. 이 가이드를 쓸 때 정한다.
- **이 가이드를 쓸 때 함께 볼 것: production_guide_v3 §4와의 관계**(2026-12-05 production_guide 검토에서 나옴). 확정된 수정 지침이 아니다. 이 가이드를 쓰는 세션에서 Ji와 Agent가 수정 때 생길 변수와 시나리오를 전체로 짚을 때 같이 볼 고려사항이다(Ji 2026-12-05).
  - §4 첫 문단은 "revision_guide를 따른다. revision_guide는 수정을 논리, 대사, 화면으로 나누고..."라고, 완성된 가이드가 있는 것처럼 적었다. 지금은 production_guide_v3 §0의 "작성 전 가이드는 맥락 절의 [확정]만 따른다" 덕에 Agent가 [확정]으로 간다.
  - §4 "되돌아가는 길"과 위 §1-2의 "draft ji판의 수정이 레슨 논리에 영향을 줄 때", "Ji가 화면 지시를 고쳤을 때"가 같은 흐름을 두 곳에 적었다.
  - 그래서 정할 것: 어느 문서가 무엇을 맡을지. 하나의 안: 어느 산출물의 새 판으로 돌아가고 Ji 확인을 몇 번 받는지(지도)는 production_guide §4, 판별 질문과 절차는 이 가이드. 시나리오를 다 짚은 뒤 정하고, 정하면 §4 첫 문단과 중복을 맞춘다.
- (2026-12-13 더함) **Brian 수정본 이름.** Hangul-1은 `_vN_dwight_brian수정`(D-261212-9), Hangul-2는 `{L}_draft_vN_brian.md`를 썼다. 두 환경이 만드는 새 파일의 이름은 [production_guide_v3 §5](<../../02_product/02_course_creation/instructions/production_guide_v3.md#5. 판, 폴더, 파일>)를 따른다.
- (2026-12-13 더함) **dwight판과 Brian판의 차이를 재는 법.** 완료 조건 B는 그 차이가 레슨마다 줄어드는지 본다(D-261212-4). 무엇으로 셀지(고친 곳 수, 원인 갈래별 수, 단어 수) 정하지 않았다. Hangul-1 수는 보고 [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261213_Hangul-1_v5_v6_brian_보고.html](../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261213_Hangul-1_v5_v6_brian_보고.html). → 닫힘(2026-12-15, Hangul-2 바퀴 grilling Round 2 Q3): Brian이 고친 dwight 문장 수와 비율(§2 "고친 문장 수"). 레슨 지표표 칸은 brian_guide B4. Hangul-2 v1: 74문장 중 6(8.1%).
- (2026-12-13 더함) **기준 빈 곳으로 나온 것을 어디로 올리나.** Hangul-1에서는 "아직 글자 이름을 모르는 학생에게 자모 이름을 말로 읽게 되는 자리"가 대사_guide_v3에 없었다(V1-12, V2-06). 대사_guide나 실례집으로 올릴 안을 Ji 판정 뒤에 낸다.
