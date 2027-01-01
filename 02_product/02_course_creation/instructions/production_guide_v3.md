# production_guide v3

상태: 2026-12-02 작성. 지도의 뼈대(step 구성, Ji 확인 자리, 수정 고리, 판·폴더·파일 규칙)는 확정이다. step별 목적과 판별 질문은 그 step의 가이드에만 둔다. 가이드가 아직 없는 step만 여기 잠정 문구를 두고, 가이드를 쓰면 그리로 옮긴 뒤 여기에는 가리키는 줄만 남긴다(Ji 확정 2026-12-03). 2026-12-03 input_guide 세션(Ji 확정): step 0을 레벨 단위 레슨 계획으로 바꾸고 `{L}_input.md`를 없앰, Ji 확인 다섯 곳, 문서마다 읽는 Agent. 2026-12-04 outline_guide grilling(Ji 확정): outline 1차와 2차는 step과 Ji 확인은 따로, 파일은 하나. 셀프 검토 잠정 방식(§3). 2026-12-05 "검토할 것" grilling(Ji 확정): §0 목표, step 1·2 목적과 판별 질문을 outline_guide로 옮김, 가이드 표에 self_check_system, 1-2 폴더 이름 통일. 2026-12-05 후속 세션(Ji 확정): Ji가 lessons를 재료(outline_ji, 레슨별 마지막 판, 첨부)만 남기고 나머지를 [_archive/261205_lessons정리/](../../../_archive/261205_lessons정리/)로 옮김, §0 정해진 길 밖의 자료, §3 열람 승인 요청, §5 lessons.md 포인터. 같은 세션: §3 "넷뿐"을 판별 질문으로(Ji에게 올리는 것), 올리는 때(쓰기 전·쓴 뒤). 2026-12-08 대사 퀄리티 grilling Round 12(Ji 확정): 화면 기획을 outline 2차에서 대사 step으로 옮김. outline에는 Ji가 고른 화면 재료만 두고, 대사 Agent가 대사를 쓰며 화면이 맡을 것을 짧은 메모로 달고, conti에서 그 메모를 제작용 화면 지시로 바꾼다(§1, §2 step 2~4, §4). 2026-12-13 Hangul-1 ji_01 grilling(Ji 확정, Round 2 Q1·Round 3 Q1~Q3): §0 전 판 정의와 예, §5 레슨 폴더 인덱스. 2026-12-15 시스템 총점검(Ji 확정): Ji가 outline_guide_v3_초안 파일명에서 "_초안"을 떼고 이 문서를 outline_guide_v3에 맞추게 함. outline은 step 1 한 번과 Ji 확인 한 번(step 2 없음), Ji 확인 넷, 셀프 검토 셋, 1차·2차 줄과 "방향 바뀜" 덧칠을 지금 상태로 정리. §4 수정 고리는 v9_ji_edit_01 먼저(과정_기록 #86). 그 전 판은 git 커밋 24ea7340. 2026-12-17 가·나·다 단계(빌드설계안_단계별출처표_261217, Ji "설계안 전부 Yes"와 질문 2 답): step 3 흐름(판정 안을 FINAL 뒤로, 판정은 FINAL 기준), 완성본을 ji_edit판으로(Ji와 메인 세션이 씀), §1·§4·§5 맞춤. 2026-12-22 harness 파일정리 4단계(grilling Round 3~9): §5 판 번호·파일명 표·담당·frontmatter·폴더 트리(지시서/, feedback/, self-check/), step 3 흐름의 ji판·ji_edit판, 옛 ji_edit 뜻을 ji판으로. 2026-12-22 lessons 폐지(grilling Round 11·12): 레슨 재료를 레슨 폴더로(outline/outline_ji/, display/, outline/old-outline/, draft/old-draft/), §0 정해진 길 밖, §5 트리·파일명·인덱스. 2026-12-24 Brian 역할 축소(Ji): Brian은 dwight판 검토와 수정, Brian판, 보고만 맡는다. 셀프 체크와 셀프 개선(예측 목록, 판정, 출처표, 지표, 협업 보고, 지시서 개선 제안)은 spector로 새로 기획한다. 가이드 표, step 3 흐름, §3 셀프 검토, §5 트리를 맞춤. 2027-01-01 잠정 체계(작업 방식 잠정 확정 grilling, Ji 2027-01-01): §1, §2 step 1·3, §3, §4. Ji의 첫 확인을 outline에서 v1으로, outline 맞추기는 FINAL 뒤 한 번.
대상: 레슨을 만드는 Agent.

---

## 0. 이 문서가 하는 일

**목표**(Ji 2026-12-01, 2026-12-05): Agent의 reasoning과 설계 능력을 살려 작업의 자율성을 높이되, Ji가 원하는 퀄리티의 레슨이 나오게 해서 레슨 제작이 효율적으로 돌아가게 한다. Ji의 검수에는 Ji만 판단할 수 있는 것만 남긴다. 이 체계의 가이드는 모두 이 목표를 위해 있다.

- 강의 하나가 만들어지는 전체 지도다. 지금 어느 step인지, 그 step이 무엇을 하는지, 어느 가이드를 따르는지, 어디서 Ji 확인을 받는지, 수정이 나오면 어디로 돌아가는지 알려 준다.
- step 안에서 어떻게 하는지는 쓰지 않는다. 각 가이드가 맡는다. 가이드의 내용을 여기에 옮겨 적지 않는다([CLAUDE.md §5](<../../../CLAUDE.md#5. 문서 작성 원칙 (Single Source of Truth)>)).
- step이 끝났는지는 산출물 파일을 채웠는지가 아니라 그 step의 목적이 이뤄졌는지로 판단한다([CLAUDE.md §6](<../../../CLAUDE.md#6. 작업 원칙>)). 옛 production_guide_v2는 step을 "무엇을 만드는가(파일)"로 정의해서, 파일을 채우면 step이 끝난 것이 됐다.
- 가이드마다 아직 정하지 않은 것과 재료는 그 가이드의 맥락 절(작성 전 가이드)이나 '정리에서 옮겨 온 것' 절(초안 가이드), `outline_guide_v3`는 맨 끝 "작성 기록"의 "Hangul-1 뒤 볼 것", `revision_guide_v1`은 §3 [열림](재료는 그 파일 머리가 가리키는 재료 파일)에 있다. 작업 구조를 바꾼 경위는 [과정_기록.md](05_self-improve/과정_기록.md)에 있다.

**가이드**

| 가이드 | 맡는 일 | 상태 |
|---|---|---|
| [input_guide](01_input/input_guide.md) | step 0. 레슨 계획을 만드는 법: 출처(Ji의 판단이 남는 모양, 출처 확인, 위계), 칸 채우기, 여러 레슨에 걸리는 결정, Ji 레벨 확인, Curriculum Map과의 경계. 레슨 계획을 만드는 Agent만 읽는다. 칸과 구분의 뜻과 고치는 모양은 레슨 계획 머리에 있다 | 초안(2026-12-04), Ji 확인 전 |
| [outline_guide_v3](02_outline/outline_guide_v3.md) | step 1. 레슨 논리와 흐름, Ji가 고른 설명 수단. 레슨 계획을 읽는 법, 넣을 것과 범위, 학생 위치. outline은 한국어 한 파일이고 영어 대사를 넣지 않는다. Ji 확인은 FINAL 뒤 맞춘 판에서 받는다(outline_guide_v3 §6) | v3(2026-12-08 초안으로 씀, 2026-12-15 Ji가 파일명에서 "_초안"을 뗌) |
| [display_guide](06_display/display_guide.md) | 대사 step에서 대사와 함께 정하는 화면 메모(Show, don't tell), conti의 화면 지시(메모를 제작용으로) | 작성 전 |
| [대사_guide_v4](03_draft/대사_guide_v4.md) | outline 뒤 영어 대사와 화면 메모 | v4(2026-12-30, Ji OK). 그 전 v3(2026-12-12)는 쓰지 않음. 옛 초안(2026-12-08)은 _archive |
| [revision_guide](04_revision/revision_guide_v1.md) | Ji 확인에서 나온 수정과 피드백을 다루는 법. Brian이 dwight판을 고칠 때도 이 가이드로 고친다(§1-1) | v1(2026-12-13). §1 [확정]만 따른다. §2(Hangul-1에서 해 본 것)는 Ji 판정 전이라 기준이 아니다 |
| [self_check_system](05_self-improve/self_check_system_v1.md) | Brian이 셀프 체크를 맡던 때의 셀프 검토 체계 | v1(2026-12-13). → 닫힘(Ji 2026-12-24): 따르지 않는다. 셀프 체크와 셀프 개선은 spector로 새로 기획하고, 이 문서는 그 재료다 |

가이드 표의 옛 행(2026-12-08 대사 퀄리티 Round 33 Q1에 바꿈): [outline_guide_v2](../../../_archive/261214_셀프지속개선_옛가이드/outline_guide_v2.md)(초안 2026-12-04) → 닫힘(Round 13): 고치지 않고 v3를 새로 씀. [대사_guide_v2](../../../_archive/261214_셀프지속개선_옛가이드/대사_guide_v2.md)(초안 2026-12-07) → 닫힘(Round 11): 쓰지 않음. 지금은 outline_guide_v3와 대사_guide_v4를 쓴다.

작성 전이거나 Ji 판정 전인 가이드가 맡는 step을 해야 하면, 그 가이드의 [확정](작성 전 가이드는 맥락 절, revision_guide_v1은 §1)만 따르고 정해지지 않은 것은 Ji에게 묻는다(Hard Stop 2).

**읽는 것**: 모든 step의 Agent는 이 문서와 그 step의 가이드를 읽는다. 레슨 내용의 기본 입력은 레슨 계획([production/lesson_plan_input.md](../production/lesson_plan_input.md))이다. 칸마다의 정의는 그 파일 머리에 한 번만 둔다. 레슨 계획이 가리키는 출처(Curriculum Map, outline_ji, raw 등)와 앞선 레슨의 Ji 확인을 받은 산출물은 그 step 가이드가 정한 때 연다.

**정해진 길 밖의 자료**(Ji 2026-12-05, 2026-12-22): 레슨 폴더의 `outline/outline_ji/`(Ji가 직접 쓴 outline)는 레슨 계획이 자료 메모로 가리킨 것을 그 step 가이드가 정한 판단에 연다. `display/`(영상 편집 때 붙일 영상·이미지)는 입력이 아니다. `outline/old-outline/`과 `draft/old-draft/`(production 체계 전에 만든 옛 outline, draft, conti)는 제작 과정에서 읽지 않는다. 새 결과물과 섞이지 않게 하려는 것이다(Ji 2026-12-22, harness 파일정리 grilling Round 12). 그 밖의 자료([_archive/](../../../_archive/)의 옛 판과 작업 과정, 같은 레슨의 전 판, lesson_topic_agent 시트)는 열람 사유를 붙여 Ji 승인을 받고 연다(요청하는 때와 모양은 §3). 막는 이유는 결과물 퀄리티의 오염이다: 같은 종류의 옛 산출물에 끌려감, 옛 방식을 지시로 읽음, 바뀐 Ji 결정을 지금 결정으로 읽음, 한 자리의 수정을 규칙으로 일반화함.
- 판별 질문: 내가 이 자료로 내리려는 판단에 이 자료를 쓰라고 가이드나 레슨 계획이 정해 두었는가?
- **전 판**(Ji 2026-12-13): 같은 레슨의 판 가운데 지금 작업하는 판의 입력이 아닌 판이다. 지금 쓰는 입력은 Brian이 고칠 Dwight판, 나단계 작업의 바탕인 ji판이나 직전 ji_edit판 등이다. 전 판은 Ji가 열라고 할 때만 연다. 열 때는 레슨 폴더 인덱스(§5)로 그 판이 무엇이고 어떤 맥락에서 나왔는지 알고 읽는다.
- 예: Hangul-1의 옛 draft(v1_dwight_01, ji판 등)는 2026-12-12 [_archive/261212_Hangul_draft/](../../../_archive/261212_Hangul_draft/)로 옮겼다가 Ji가 2026-12-13 레슨 폴더 `draft/`로 다시 꺼냈다(그 archive 폴더는 비었다). 판마다의 맥락은 레슨 폴더 인덱스 [production/02_Hangul/1_Introduction_to_Hangul/1_Introduction_to_Hangul.md](../production/02_Hangul/1_Introduction_to_Hangul/1_Introduction_to_Hangul.md)에 있다.
- 예: 대사 Agent에게 outline_ji는 정해진 길 밖이다. 대사 입력은 Ji가 확인한 outline뿐이고, outline은 outline_ji와 다른 흐름을 골라 Ji 확인을 받았을 수 있다. → 닫힘(2026-12-08 대사 퀄리티 Round 29 Q2): 대사 입력은 Ji가 확인한 outline, 레슨 계획, 레슨 계획이 가리킨 raw, outline이 가리킨 연관 레슨(바로 앞 레슨이 아니라 레슨 계획에서 찾은 연관 레슨, Ji 2026-12-11·12-12)의 Ji 확인 대사(잠정, Round 33 Q3)다. raw 읽는 법은 대사_guide_v4 §2. outline_ji는 대사 Agent에게 여전히 길 밖이다(Ji의 선택은 outline에 옮겨 온다).
- 예: [_archive/261208_Hangul-6_초기화/](../../../_archive/261208_Hangul-6_초기화/)(Hangul-6의 옛 outline과 draft v1~v4)는 폐기한 산출물이다. 그것으로 나온 대사가 쓰레기여서, 앞으로 나올 결과물이 오염되지 않게 Ji가 폐기했다(Ji 2026-12-08). 그 안의 outline은 Ji 확인을 받았어도 출발점이나 참고로 쓰지 않는다. Hangul-6를 새로 만들 때도 열지 않는다. 실패 사례를 분석하는 용도로만, 열람 사유를 붙여 Ji 승인을 받고 연다.

---

## 1. 흐름

```
step 0 레슨 계획 (input_guide): 레벨마다 한 번, 그 레벨 제작 전 → Ji 확인(레벨 묶음)

레슨마다
step 1 outline (outline_guide_v3) → 셀프 검토
→ step 3 영어 대사 v1 + 화면 메모 (대사_guide_v4, display_guide) → 셀프 검토 → Ji 확인(첫 확인 자리) → FINAL
→ outline 새 판과 레슨 계획을 FINAL에 한 번 맞춤
→ step 4 conti (display_guide) → 셀프 검토 → Ji 확인 = 최종 conti

Ji 확인에서 수정이 나오면 수정 고리(§4, revision_guide)
  draft ji판에서 논리가 바뀌면 나단계 판을 쓴다. 그 논리는 FINAL 뒤 outline 새 판에 한 번에 옮긴다
```

step 2는 없다. outline을 1차·2차로 나누던 것을 2026-12-08에 한 번으로 합쳤다(대사 퀄리티 Round 32 Q1). step 3·4 번호는 다른 문서가 가리키고 있어 그대로 둔다.

---

## 2. step

step마다 여섯 줄이다. 목적과 판별 질문 두 줄은 가이드가 생기면 "목적과 판별 질문: 그 가이드의 절" 한 줄로 바뀐다(상태 줄). step 4의 문구는 가이드가 아직 없어서 여기 둔 잠정 문구다.

**step 0 레슨 계획 (레벨 단위)**
- 하는 일: 그 레벨 제작 전에 레슨마다 Ji가 이미 내린 판단을 출처와 함께 레슨 계획에 모으고 Ji 확인을 받는다.
- 목적과 판별 질문: [input_guide.md §1](<01_input/input_guide.md#1. 목적과 판별 질문>)
- 누가: Agent → Ji 확인(그 레벨 레슨을 묶어서 한 번). Ji가 아무것도 쓰지 않은 레슨도 칸을 다 채워 확인받는다.
- 입력: Ji의 판단이 있는 출처(어느 것을 어떻게 읽는지는 input_guide). 실제 폴더와 파일이 index 엑셀보다 우선한다([CLAUDE.md §10](<../../../CLAUDE.md#10. Known Gotchas>)). raw는 읽기 전용이다.
- 산출물: [lesson_plan_input.md](../production/lesson_plan_input.md)의 그 레벨 레슨 항목. 레슨 폴더에는 input 파일을 두지 않는다.
- 가이드: input_guide

**step 1 outline**
- 목적과 판별 질문: [outline_guide_v3.md §0](<02_outline/outline_guide_v3.md#0. 완료 기준>)·[§7](<02_outline/outline_guide_v3.md#7. 내기 전 점검>)
- 누가: Agent → 셀프 검토 → 바로 step 3. Ji 확인은 기다리지 않는다(잠정 체계, 아래 step 3)
- 입력: 레슨 계획(읽는 법과 출처를 여는 때는 outline_guide_v3 §4 1)), 이 레슨 개념과 관련 있는 앞선 레슨의 Ji 확인을 받은 산출물(어느 레슨을 볼지는 outline_guide_v3 §4 2))
- 산출물: `outline/`의 outline 판. 작성자 표시와 판 번호는 §5.
- 가이드: outline_guide_v3. 화면은 Ji가 고른 화면 재료(사진, 캡처, 클립 등)만 적는다. 화면 기획은 step 3에서 한다(Ji 2026-12-08)

**step 3 영어 대사 + 화면 메모**
- 목적과 판별 질문: [대사_guide_v4.md §0](<03_draft/대사_guide_v4.md#0. 완료 기준>)·[§1](<03_draft/대사_guide_v4.md#1. 대사의 자리와 목적>)
- **지금 쓰는 흐름: 잠정 체계**(작업 방식 잠정 확정 grilling, Ji 2027-01-01, Round 1 Q2·Q3, Round 2 Q1, Round 3 Q1~Q3). Numbers-4부터 쓴다. 잠정으로 확정했고, 이 체계를 바탕으로 레슨마다 점진적으로 개선해 나간다. 바꾸는 것은 Ji가 "응"한 것만이다.
  1. **outline**: agent가 레슨 계획과 raw로 쓴다. 한국어로 논리만 정리하고 영어 대사는 넣지 않는다. Ji 확인을 기다리지 않는다. 쓰기 전에 Ji에게 묻는 것은 자료끼리 서로 다른 말을 하거나 내용이 한 레슨에 다 들어가지 않을 때뿐이다.
  2. **v1**: 메인 세션이 지시서를 쓰고, 새 Opus agent가 레슨 전체를 한 번에 쓴다. Ji에게 낼 때 agent가 Ji 말이나 자료의 근거 없이 고른 것(outline의 (Agent) 표시) 가운데 큰 것 3~5개를 짚는다.
  3. **Ji 첫 번째(ji판)**: Ji의 첫 확인 자리다. v1을 끝까지 읽고 한국어 메모를 단다. 문장만 걸리면 바로 영어를 고친다.
  4. **다시 쓰기(ji_edit판)**: 메인 세션이 레슨 전체를 다시 읽고, 메모로 흐름이 바뀌는 문단을 통째로 다시 쓴다. 걸리지 않은 문단은 그대로 둔다.
  5. **Ji 두 번째(ji판)**: Ji가 영어를 한 번 고치고 확정하면 FINAL이다. 모자라면 4와 5를 되풀이한다.
  6. **맞추기**: outline 새 판과 레슨 계획을 FINAL 뒤에 한 번만 맞춘다. 다른 레슨으로 넘기는 결정은 나온 그 자리에서 레슨 계획 갱신안으로 올린다.
  - 합격선: 이미 말한 지적이 또 나온 수 0, Ji가 손대는 판 2번.
  - 세션: 레슨 하나에 새 세션 하나. 레슨 폴더 인덱스부터 읽는다. 대화가 요약된 뒤에는 그 step의 기준 문서를 다시 읽는다.
  - 왜: Numbers-1·2의 첫 ji판에서 Ji가 처음 말한 11건 가운데 9건은 Ji가 확인한 outline에 이미 있었다. Ji의 판단은 이어진 대사를 읽을 때 나온다(추정). 근거는 [과정_기록.md](05_self-improve/과정_기록.md) #106.
  - 정하는 중: FINAL 뒤에 수정과 그 배경을 모아 다음 대사에 쓰는 법.
- **아래 Dwight → Brian 흐름은 지금 쓰지 않는다**(Ji "일단은 OK" 2026-12-30). 지우지 않고 둔다. 메인 세션 몫 가운데 비용 기록, 지시서, 나단계, 확정은 잠정 체계에서도 그대로 한다.
- 누가와 흐름: 메인 세션 지시서 → Dwight판 → Brian 검토와 Brian판 → 가단계: Ji의 ji판 → 나단계: Ji와 메인 세션이 만든 ji_edit판 → 다단계: Ji 확정, FINAL. FINAL 뒤 셀프 체크와 셀프 개선(출처표, 판정, 지표)은 spector로 새로 기획하고, 그 전까지 하지 않는다(Ji 2026-12-24). 일마다 여는 것과 쓰는 것(작업 카드)은 Dwight는 [dwight_guide §3](<../../../.claude/agent-memory/dwight/dwight_guide.md#3. 읽는 것과 읽는 법>) D1, Brian은 [brian_guide §3](<../../../.claude/agent-memory/brian/brian_guide.md#3. 작업 카드>)에 있다. Dwight와 Brian은 Ji가 메인 세션에서 부른다. FINAL 뒤 step 4 conti는 메인 세션이 한다.
- Codex와 Claude Code의 Brian·Dwight는 이 흐름에서 같은 역할을 맡는다. 역할마다 지침·메모리·피드백을 함께 쓰고, frontmatter의 환경·모델 칸과 입력 링크로 어떤 환경의 판을 썼는지 남긴다(§5).
- 메인 세션 몫:
  - 비용 기록: 판(Dwight판, Brian판, ji판, ji_edit판, FINAL)이 저장될 때마다 바로 [quality-cost-tracking](../../../.claude/skills/quality-cost-tracking/SKILL.md) 스킬의 `record`를 돌린다. subagent가 쓴 판도 부른 세션이 돌린다(Ji 2026-12-26).
  - 지시서: [dwight_guide §7](<../../../.claude/agent-memory/dwight/dwight_guide.md#7. 지시서 칸 (메인 세션이 레슨마다 채운다, Ji 2026-12-12)>)대로 쓴다.
  - dwight와 Brian은 보고를 그 레슨 폴더 `feedback/`에 같은 형식으로 직접 쓴다(Ji 2026-12-15, 자리는 2026-12-21 레슨 폴더로)([dwight_guide §5](<../../../.claude/agent-memory/dwight/dwight_guide.md#5. 보고 (dwight와 Brian이 같은 파일 형식으로 쓴다, 대사퀄리티 지속개선 grilling Round 15 Q2, Ji 2026-12-14)>), Ji 2026-12-14). 메인 세션은 그 답을 Ji에게 전한다.
  - ji판 사본(가단계): Ji가 고를 Brian판을 복사해 다음 판 번호의 `{L}_draft_v{N}_ji_{NN}.md`로 저장한다. frontmatter 입력에 바로 그 Brian판을 링크한다. Ji가 직접 고치는 사본 표시는 `ji`다.
  - 나단계: Ji가 ji판을 메인 세션과 손본 판은 `{L}_draft_v{N}_ji_edit_{NN}.md`로 저장한다. frontmatter에 작성담당 "세션"과 직전 판을 가리키는 입력을 둔다. Ji가 직접 손보는 사본은 `_ji_{NN}`으로 구분한다. Ji 한국어 메모를 영어로 살리는 법은 [revision_guide_v1 §1](<04_revision/revision_guide_v1.md#1. [확정] Ji가 정한 것: 따른다>). ji판과 ji_edit판의 본문은 agent가 고치지 않는다(다음 판은 새 파일로 만든다). frontmatter와 주석의 링크는 고칠 수 있고, lesson-link-fix가 고칠 때 본문이 그대로인지 스스로 확인한다(Ji 2026-12-23, ji_edit_guard.py는 없앰). 세션은 작업용 사본에서 쓰고 셀프 점검을 마친 뒤 새 판으로 저장한다.
  - Ji가 "확정"하면(다단계) `{L}_draft_FINAL.md`로 저장하고, 레슨 계획 상태 칸(§3)과 레슨 폴더 인덱스 행(§5)을 적는다.
  - 출처표, 판정, 레슨 지표표는 셀프 체크 일이라 spector 기획에서 정한다(Ji 2026-12-24). 그 전 방법(출처표.py, 판정은 FINAL 기준, Ji 2026-12-16)은 [261224_brian-memory_before_audit/](05_self-improve/261224_brian-memory_before_audit/)에 있다.
- 입력(2026-12-08 대사 퀄리티 Round 29 Q2, Round 33 Q3): 이 레슨의 outline(잠정 체계에서는 Ji 확인 전), 가이드, 레슨 계획, 레슨 계획이 가리킨 raw, outline이 가리킨 연관 레슨(레슨 계획에서 찾은 연관 레슨, Ji 2026-12-11·12-12)의 Ji 확인 대사(잠정). 앞선 대화 맥락은 근거가 아니다.
- 산출물: `draft/`의 Dwight판과 Brian판(§5). 화면이 맡을 것은 대사 사이에 짧은 메모로 단다(무엇을 보여 주는지만).
- 가이드: 대사_guide_v4. 대사를 쓰면서 무엇을 말로 하고 무엇을 화면에 맡길지 같이 정한다(Ji 2026-12-08). 이유: 말과 화면을 가르는 판단은 흐름을 쓰는 쪽만 제대로 할 수 있다. 대사 뒤에 다른 단계가 화면을 붙이면 화면이 할 일을 대사가 이미 말해 버리고(과정_기록 #8), 화면을 먼저 정하면 대사가 화면 칸에 끌려간다. 대사가 설명을 화면으로 떠넘겨 말을 줄이지 않았는지는 Ji의 대사 확인에서도 본다. 원칙은 display_guide

**step 4 conti**
- 목적: 확정된 대사의 화면 메모를 제작용 화면 지시로 바꿔 영상 도구로 바로 만들 수 있게 한다. BEAT의 문구와 타이밍은 대사 단어에 묶이므로 대사가 확정된 뒤에 쓴다.
- 판별 질문(잠정): 영상을 만드는 쪽이 이 conti만 보고 무엇을 언제 띄울지 되묻지 않아도 되는가? 화면과 대사가 같은 것을 두 번 말하지 않는가?
- 누가: Agent → 셀프 검토 → Ji 확인. Ji가 확인한 판이 최종 conti다.
- 입력: 확정된 draft와 그 안의 화면 메모, outline의 Ji가 고른 화면 재료
- 산출물: `conti/`의 conti 판. 작성자 표시와 판 번호는 §5. 판이 저장될 때마다 바로 [quality-cost-tracking](../../../.claude/skills/quality-cost-tracking/SKILL.md) 스킬의 `record`를 돌린다(Ji 2026-12-26).
- 가이드: display_guide

---

## 3. Ji 확인과 셀프 검토

- **Ji 확인 자리는 셋이다**(잠정 체계, 작업 방식 잠정 확정 grilling, Ji 2027-01-01 Round 2 Q1): 레슨 계획(step 0, 레벨마다 한 번), 영어 대사(v1이 그 레슨의 첫 확인 자리), conti 끝. outline은 Ji 확인 없이 v1으로 가고, FINAL에 맞춘 outline 판을 레슨 계획 갱신안과 같이 확인받는다. 그 밖에는 Ji 확인을 받아야 다음 step으로 간다. 무엇을 어떤 형식으로 확인받는지는 각 가이드가 정한다.
- **Ji 확인을 받으면 적는다**: 레슨마다의 Ji 확인(outline, 영어 대사, conti)을 받으면, 그 Agent가 레슨 계획의 그 레슨 상태 칸에 Ji 확인을 받은 산출물과 판을 적는다. 다른 레슨의 outline Agent가 이 칸을 보고 Ji 확인을 받은 산출물을 찾는다. 적는 모양은 레슨 계획 머리 "고칠 때"에 있다.
- **Ji에게 올리는 것**(Ji 2026-12-05. 옛 "Ji에게 묻는 것은 넷뿐"을 바꿈): 근거로 답이 하나로 좁혀지지 않고 틀리면 결과물이 달라지는 판단, 그리고 Ji가 이미 정한 것을 바꾸는 판단. 나머지는 Agent가 추측해 정한다([CLAUDE.md §1-1](<../../../CLAUDE.md#1-1. 레슨 제작>)).
  - 판별 질문: 이 판단의 답을 가이드, 레슨 계획(과 그것이 가리킨 자료), Ji 확인을 받은 산출물(레슨 계획 상태 칸에 Ji 확인으로 적힌 판), ji_intention 가운데 무엇으로 댈 수 있는가? 댈 수 없어 내 일반 지식이나 감으로 정하는데, 틀리면 결과물이 달라지는가?
  - 정확도가 Ji의 수고보다 앞선다. 애매하면 올린다.
  - 올릴 때는 문제를 정확히 쓴다: 어느 자리에서 무엇이 걸렸는지, 왜 근거로 좁혀지지 않는지, 어느 쪽이냐에 따라 결과물이 어떻게 달라지는지, 추측한 답과 그 이유. Ji의 "응"을 받으려고 문제를 줄이거나 덮지 않는다. 정확한 보고가 정확한 피드백을 받고, 그것이 결과물의 퀄리티를 만든다.
  - Agent가 안다고 착각하기 쉬운 자리: 한국어의 실제 쓰임, Ji의 경험·원어민 감각·반박할 통념, Ji의 개념이나 용어 체계. 목록이 아니라 판별 질문이 자주 걸리는 예다.
  - 같은 질문이 레슨마다 되풀이되면 정해진 길(근거표 갱신 제안, 가이드, 레슨 계획)로 만들자고 제안한다.
- **올리는 때**(Ji 2026-12-05): 쓰기 전 한 번, 쓴 뒤 한 번이다. 정해진 입력을 다 읽은 뒤, 답에 따라 그 step의 뼈대가 달라지는 질문(outline이면 흐름이나 넣고 뺄 것이 갈리는 것)만 열람 승인 요청과 같이 묶어 쓰기 전에 올린다. 틀린 추측 위에 판 하나를 통째로 쓰지 않기 위해서다. 나머지는 step 끝 Ji 보고에 올린다(잠정 체계에서 outline의 것은 v1 보고에 같이 올린다). outline에서 쓰기 전에 올리는 것은 §2 step 3 잠정 체계 1의 두 경우다. 쓰기 전에 올릴 것이 없으면 바로 쓴다.
- **열람 승인 요청은 Ji에게 올리는 것과 따로다**(Ji 2026-12-05): 정해진 길 밖의 자료(§0 읽는 것)가 필요하면, 정해진 입력을 다 읽은 뒤 쓰기 전에 한 번에 묶어 요청한다. 네 줄로 쓴다: 자료 / 내리려는 판단 / 정해진 길로 안 되는 이유 / 가져올 것과 가져오지 않을 것. 쓰는 도중에 필요해지면 멈추지 않고 그 자료 없이 쓰고, step 끝 보고에 요청과 그 자료로 달라질 수 있는 것을 붙인다. Ji가 "응"하고 같은 요청이 또 나올 만하면 정해진 길(가이드, 레슨 계획 가운데 하나)로 만들자고 제안한다. 요청이 드물어야 Ji의 부담이 늘지 않는다(§0 목표).
- **셀프 검토 하는 이**: 셀프 검토와 셀프 개선 체계는 spector로 새로 기획한다(Ji 2026-12-24). 그 전까지는 아래 잠정 방식을 따른다. Brian의 dwight판 검토와 수정은 셀프 검토가 아니라 step 3의 한 단계다(§2 step 3, [brian.md](../../../.claude/agents/brian.md) 역할). 고치는 법은 [revision_guide_v1](04_revision/revision_guide_v1.md)이다.
- **셀프 검토 자리는 셋이다**: outline, 영어 대사, conti 뒤. 셀프 점검 체계(의도를 모르는 청자, hook 같은 장치)는 따로 기획해서 도입한다(spector 기획에서 정한다, Ji 2026-12-24). 그 전까지는 잠정으로, Agent가 산출물을 Ji에게 내기 전에 그 step의 가이드(outline이면 outline_guide_v3 §7)대로 이행됐는지 마지막으로 한 번 확인한다. 무엇으로 확인하는지는 그 가이드가 정한다(Ji 2026-12-04). Ji가 보기 전에 셀프 검토로 고친 것은 같은 판 안에서 고친다.

---

## 4. 수정 고리

Ji 확인에서 피드백이나 ji판이 나오면 revision_guide를 따른다. revision_guide는 수정을 논리, 대사, 화면으로 나누고, 논리는 outline_guide_v3, 대사는 대사_guide_v4, 화면은 display_guide로 보낸다. 나누는 판별 질문과 절차는 revision_guide에 있다.

**되돌아가는 길**
- outline 판에 Ji가 준 피드백: 그 outline의 수정기록을 거쳐 다음 판으로 간다.
- draft ji판에서 Ji가 논리를 바꿨을 때(Ji 2026-12-13, 과정_기록 #86): 나단계 판(step 3)을 쓴다. Ji의 수정이 들어간 ji판이 Ji의 최신 결정이고, outline보다 앞선다. 그 논리는 FINAL 뒤 outline 새 판에 한 번에 옮긴다(잠정 체계, 작업 방식 잠정 확정 grilling, Ji 2027-01-01 Round 1 Q3. 수정기록의 계기는 FINAL). 그 전까지 이 레슨 논리의 정본은 가장 새 ji판이나 ji_edit판이다. 그 논리 때문에 깨지는 다른 자리를 찾아 고치고, Ji 논리 자체의 허점은 고치지 않고 짚어 묻는다. Hangul-1이 이 순서였다(v9_ji_edit_01 → FINAL → outline v3).
  - outline을 맞추는 이유: FINAL 뒤 논리의 정본은 거기에 맞춘 outline이다(raw와 앞 레슨 대사는 설명 수단만 보탠다, Round 29 Q2). outline이 바뀐 논리를 담지 않으면 다음 수정이나 셀프 검토, 다음 레슨이 옛 논리를 기준으로 돌아 Ji가 새로 짠 논리를 Agent가 되돌린다.
- conti에서 Ji가 화면을 고쳤을 때
  - 보여 주는 방식만 바뀌면: conti 다음 판으로 간다.
  - 화면이 맡는 일이 바뀌면: draft 새 판에서 화면 메모와 그에 걸린 대사를 고치고 conti 새 판을 같이 낸다. Ji가 고른 화면 재료가 바뀌면 outline 새 판에도 맞춘다.
- 영어만 고친 수정: 대사_guide_v4으로 다룬다.

수정 고리 끝에 Agent가 근거표 갱신을 제안하고 Ji가 "응"하면 넣는다(§6).
수정 고리 끝에 레슨 계획에 영향이 있는지도 본다. 경우와 절차는 `revision_guide`가 정한다. `revision_guide_v1`이 이것을 정하기 전에는(§3 [열림]) 재료 파일 [revision_guide_v1_재료.md](05_self-improve/재료/revision_guide_v1_재료.md)의 [재료] "레슨 계획에 미치는 영향"과 레슨 계획 머리의 "고칠 때"를 따른다(잠정).

---

## 5. 판, 폴더, 파일

**판**
- 판은 Ji에게 보여 준 한 번이다. 보여 준 판은 고치지 않고 다음 번호로 간다.
- 번호는 outline, draft, conti에서 각각 매긴다. draft와 conti는 판 번호 v{N}을 누가 썼든 레슨 안에서 1씩 올리고, 담당마다 순번 {NN}을 따로 매긴다. 환경·모델을 바꿔도 이름은 같은 규칙이고, 환경·모델은 frontmatter에 적는다. FINAL은 Ji가 확정한 마지막 판의 사본이다.
- outline은 레슨마다 파일 하나다. 모양은 outline_guide_v3 §5가 정한다.
- 다음 판은 `{L}_{산출물}_vNtovN+1_수정기록.md`를 거쳐 만든다. outline의 다음 판은 Ji가 그 outline 판을 보고 준 피드백으로 만든다. 예외는 §4의 draft ji판이 논리를 바꾼 경우이고, FINAL 뒤에 한 번 만든다.
- Ji가 직접 고치는 ji판과 메인 세션과 함께 만든 ji_edit판은 draft에만 있다.

**파일명** (Ji 2026-12-17, 2026-12-21 바꿈: harness 파일정리 grilling Round 1~6)

| 산출물 | 이름 |
|---|---|
| draft | `{L}_draft_v{N}_{담당}_{NN}.md`, 확정본 `{L}_draft_FINAL.md` |
| conti | `{L}_conti_v{N}_{담당}_{NN}.md`. 담당은 잠정으로 `display`다. 정확한 이름은 display_guide를 만들 때 정한다(Ji 2026-12-26) |
| outline | `{L}_outline_v{N}.md` |
| 수정기록 | `수정기록/{L}_{산출물}_vNtovN+1_수정기록.md`. ji판에서 Ji가 바꾼 대사를 모은 것은 `{L}_draft_v{N}_to_ji_{NN}_수정기록.md`(예: 1-2, harness 파일정리 grilling Round 15 Q1) |
| Ji가 직접 쓴 outline | `outline/outline_ji/{L}_outline_ji.md` |
| 옛 작업물(production 체계 전) | `outline/old-outline/{L}_old-outline_{NN}.md`, `draft/old-draft/{L}_old-draft_{NN}.md`. 옛 conti도 old-draft다(화면 지시가 완성되지 않았다). 새 결과물은 v1부터 센다(Ji 2026-12-22) |
| 판 하나에 대한 기록(지시서, 보고, 예측, 작업기록) | `{YYMMDD}_{L}_v{N}_{담당}_{NN}_{종류}.md` |
| 레슨 전체에 대한 기록(출처표, 협업보고, 자리셈, 맥락) | `{YYMMDD}_{L}_{종류}[_{n}].md` |

담당: `dwight`(Dwight판), `brian`(Brian판), `ji`(Ji가 혼자 고친 사본, 가단계 ji판), `ji_edit`(Ji와 메인 세션이 이어 고친 판, 나단계 `ji_edit`판). 뜻은 [glossary §2](<../glossary.md#2. 작업 용어>). 예: [Hangul-4_draft_v1_dwight_01.md](../production/02_Hangul/4_Consonant_types_Batchim/draft/Hangul-4_draft_v1_dwight_01.md) → [v2_brian_01](../production/02_Hangul/4_Consonant_types_Batchim/draft/Hangul-4_draft_v2_brian_01.md) → [v3_ji_01](../production/02_Hangul/4_Consonant_types_Batchim/draft/Hangul-4_draft_v3_ji_01.md) → [v4_ji_edit_01](../production/02_Hangul/4_Consonant_types_Batchim/draft/Hangul-4_draft_v4_ji_edit_01.md) → ... → [FINAL](../production/02_Hangul/4_Consonant_types_Batchim/draft/Hangul-4_draft_FINAL.md). 옛 이름과 지금 이름의 대응은 [이름_장부.md](../../../_vault_setup/이름_장부.md).

**frontmatter** (Ji 2026-12-22, harness 파일정리 grilling Round 7·9): 레슨 산출물 맨 위 YAML. 원본은 frontmatter이고 [작성log.xlsx](../작성log.xlsx)는 그것을 모은 표다.
- draft, conti: 작성log 칸(날짜, 작성담당, 환경, effort, 모델, 시작시간, 완료시간, 토큰소모량, 토큰소모금액), 입력, 메모. 작성log 칸은 손으로 적지 않고 [quality-cost-tracking](../../../.claude/skills/quality-cost-tracking/SKILL.md) 스킬이 채운다(칸마다의 뜻도 그 스킬에 있다). Ji가 넣는 칸(점수, 토큰소모율)은 작성log.xlsx에만 둔다. 환경은 agent가 claude/codex로 적고, omni는 Ji가 말할 때 적는다.
- 그 밖의 산출물(outline, 지시서, 보고, 예측, 출처표, 협업보고 등): 입력만.
- 입력은 그 파일이 나온 파일들의 링크 목록이다(계보). 출처표.py와 링크 사슬이 이것을 따라간다. 링크 글자는 lesson-link-fix `link` 명령이 내준 글자를 쓴다([CLAUDE.md §5](<../../../CLAUDE.md#5. 문서 작성 원칙 (Single Source of Truth)>)). 예: `- "[Hangul-1_draft_v12_ji_03.md (Ji 3차)](Hangul-1_draft_v12_ji_03.md)"`. 판을 복사하면 입력을 실제로 복사한 파일의 링크로 고친다. 확인 못 한 입력은 "확인 못 함"으로 적는다.

**폴더**: 2026-12-02부터 생기는 작업물은 [02_product/02_course_creation/production/](../production/) 아래에 둔다. 레벨·레슨 폴더 이름은 raw([02_product/01_raw/01_by_level_lesson/](../../01_raw/01_by_level_lesson/))와 같게 한다. 레슨 폴더는 그 레슨 작업을 시작할 때 만든다.
```
production/
├─ lesson_plan_input.md   레슨 계획(모든 레벨, step 0)
├─ 02_Hangul/               레벨 자료(Ji_romanization.md, 레벨 영상)도 레벨 폴더 바로 아래
└─ Level_1/
   └─ {레슨 폴더}/
      ├─ {레슨 폴더}.md   레슨 폴더 인덱스
      ├─ outline/     {L}_outline_v1.md, {L}_outline_v2.md ...
      │  ├─ outline_ji/    {L}_outline_ji.md   Ji가 직접 쓴 outline
      │  └─ old-outline/   {L}_old-outline_01.md ...   옛 outline. 제작에서 읽지 않는다
      ├─ draft/       {L}_draft_v1_dwight_01.md, {L}_draft_v2_brian_01.md, {L}_draft_v3_ji_01.md, {L}_draft_v4_ji_edit_01.md, {L}_draft_FINAL.md ...
      │  └─ old-draft/     {L}_old-draft_01.md ...   옛 draft와 conti. 제작에서 읽지 않는다
      ├─ display/     영상 편집 때 붙일 영상·이미지. 입력이 아니다
      ├─ 수정기록/    {L}_outline_v1tov2_수정기록.md ...   다음 판을 만들 때 거치는 기록. outline/·draft/에는 판만 둔다(Ji 2026-12-22, Round 15 Q2)
      ├─ 지시서/      {YYMMDD}_{L}_v1_dwight_01_대사_지시서.md   메인 세션이 씀
      ├─ feedback/    {YYMMDD}_{L}_v1_dwight_01_보고.md, {YYMMDD}_{L}_v2_brian_01_보고.md   dwight·Brian 보고
      ├─ self-check/  셀프 체크 자료. 폴더 체계는 spector 기획에서 정한다(Ji 2026-12-24)
      └─ conti/       {L}_conti_v1_display_01.md ...
```
- 1-2의 레슨 제목은 "Showing Respect"로 바뀌었고, raw·production 폴더 이름은 모두 `2_Showing_Respect`다(2026-12-05 통일). worklog, conversation_log, 옛 문서에 남은 옛 이름 "Intro to Politeness Level"(`2_Intro_to_Politeness_Level`)은 같은 레슨이다.
- Hangul-6의 옛 산출물(옛 두 폴더 구조 포함)은 2026-12-08 [_archive/261208_Hangul-6_초기화/](../../../_archive/261208_Hangul-6_초기화/)로 폐기했다(§0). Hangul-6는 커리큘럼 순서가 오면 이 구조로 새로 만든다.

**파일**
- 남기는 것: 레슨 폴더 인덱스, outline, draft(ji판과 ji_edit판 포함), conti, 수정기록, 지시서, 보고(feedback/), 셀프 검토 기록(self-check/), outline_ji, 옛 작업물(old-outline/, old-draft/), 첨부(display/).
- 레슨 폴더 인덱스(Ji 2026-12-13): 레슨 폴더 루트의 `{레슨 폴더 이름}.md`. `outline/`, `draft/`, `수정기록/`은 파일마다 한 행, 여섯 칸: 파일 / 누가 언제 / 기준과 입력 / Ji 확인 / 지금 쓰임 / 읽을 때 알아야 할 것. `지시서/`, `feedback/`, `self-check/`, `conti/`, `display/`는 폴더 한 줄로 가리킨다(harness 파일정리 grilling Round 5 Q4). 인덱스 맨 위에 그 레슨 폴더의 구조를 적고, `outline_ji/`, `old-outline/`, `old-draft/`의 파일도 한 행씩 둔다. old-* 행의 지금 쓰임 칸은 "제작에서 읽지 않음"이고, 읽을 때 알아야 할 것 칸에 log에서 찾은 맥락을 적는다(Ji 2026-12-22, Round 12). 파일을 만들거나 Ji 확인을 받은 Agent가 그 행을 더하거나 고친다. 판끼리 맥락 없이 섞어 읽지 않게 하고, Ji가 전 판을 열라고 할 때 고르게 돕는다(§0 전 판).
- 두지 않는 것: approach. Ji의 결정은 그 결정이 바꾼 산출물에 반영되고(레슨 핵심 같은 것은 outline, 문장 결정은 draft), 경위는 conversation_log에 남는다. 작성_prompt, handoff, 작성 계획은 레슨 폴더에 두지 않는다(필요하면 01_inbox).

**옛 문서는 참고용이다**: 옛 `production_guide_v2`, `대사_guide_v1`([_archive/261201_대사_프로세스_update/instructions/](../../../_archive/261201_대사_프로세스_update/instructions/)), 옛 레슨 작업 자료([_archive/261205_lessons정리/](../../../_archive/261205_lessons정리/): 지난 판, approach·edit_log·listener·selfcheck), 제작audit_1118은 Agent가 전에 어떻게 일했는지 보는 자료이지 지시가 아니다([CLAUDE.md §4](<../../../CLAUDE.md#4. 라우팅: 무슨 일이면 무엇을 먼저 여는가>)).

---

## 6. ji_intention과 근거표

- **여는 때**: [CLAUDE.md §1-1](<../../../CLAUDE.md#1-1. 레슨 제작>) 2번을 따른다. 고정된 step이나 자리에서 읽지 않고, 가이드의 원칙으로 Ji의 의도에 관한 판단이 서지 않거나 둘로 갈릴 때 필요한 항목만 읽는다.
- **열었을 때 볼 항목**: 그 판단에 맞는 항목을 연다. outline step은 [ji_intention.md §1](<05_self-improve/ji_intention.md#1. 논리 흐름 (outline)>)(논리), 대사 step은 §1과 §2(영어 대사)를 가르지 않는다(문장과 문장 사이 논리는 대사 몫, Ji 2026-12-07). §3(작업 방식)은 모든 step.
- **셀프 점검**: 항목마다 있는 "갈린 곳"(Agent의 해석이 Ji와 갈린 곳)은 셀프 점검의 재료다. 쓰는 법은 spector 기획에서 정한다(Ji 2026-12-24. 그 전 자리는 [self_check_system_v1.md](05_self-improve/self_check_system_v1.md), Ji 2026-12-07).
- **갱신하는 자리**: 수정 고리 끝. Agent가 [ji_intention_근거표.md](05_self-improve/ji_intention_근거표.md)에 넣을 행을 [ji_intention.md §4](<05_self-improve/ji_intention.md#4. 이 문서를 고치는 법>) 방식으로 제안하고, Ji가 "응"하면 넣는다. 제안 방식은 revision_guide가 정한다.

---

## 7. 여러 레슨을 만들 때

- GOLDEN SAMPLE은 다른 레슨보다 먼저 만든다. 그때 이전 산출물을 쓰는 법과 학생 위치는 미정이다(outline_guide_v3는 이것을 맡지 않는다, 그 작성 기록 "넣지 않은 것").
- 학생 위치를 잡는 법은 outline_guide_v3 §4 2)를 따른다. 레슨은 웬만하면 커리큘럼 순서대로 만든다(2026-12-08 대사 퀄리티 Round 23 Q2). 학생 위치가 앞 레슨부터 차례로 쌓이게 하기 위해서다.

---

## 검토할 것 (2026-12-04 문서 정리. 2026-12-05 grilling 뒤 남은 것)

2026-12-04에 찾은 9개 가운데 처리된 것(옛 1, 2, 6~9번)은 본문에 반영하고 여기서 지웠다. 옛 5번("넷뿐"과 outline에서 Ji에게 올리는 것)과 2026-12-05 새로 나온 "lessons 옛 자료의 구분과 활용"은 같은 날 후속 세션에서 처리했다(§0 정해진 길 밖의 자료, §3 Ji에게 올리는 것·올리는 때·열람 승인 요청, §5, lessons.md(2026-12-22 삭제), outline_guide §5·§7). 경위는 log 2026-12-05 15:48~18:28(검토할 것 grilling)과 18:42~22:51(후속 세션). 옛 3번(대사 step에서 ji_intention을 여는 때)은 2026-12-07 대사_guide_v2 세션에서 처리했다(§6, 대사_guide_v2 §0). 아래는 아직 끝나지 않은 것과 처리하기로 한 방식이다(Ji 2026-12-05).

1. **§4와 revision_guide의 몫**(옛 4번): 본문은 그대로 둔다. revision_guide를 쓸 때 수정 시나리오를 짚으며 함께 볼 고려사항으로 넘겼다. 메모는 revision_guide_v1 §3 [열림].
