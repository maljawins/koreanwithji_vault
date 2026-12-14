# production_guide v3

상태: 2026-12-02 작성. 지도의 뼈대(step 구성, Ji 확인 자리, 수정 고리, 판·폴더·파일 규칙)는 확정이다. step별 목적과 판별 질문은 그 step의 가이드에만 둔다. 가이드가 아직 없는 step만 여기 잠정 문구를 두고, 가이드를 쓰면 그리로 옮긴 뒤 여기에는 가리키는 줄만 남긴다(Ji 확정 2026-12-03). 2026-12-03 input_guide 세션(Ji 확정): step 0을 레벨 단위 레슨 계획으로 바꾸고 `{L}_input.md`를 없앰, Ji 확인 다섯 곳, 문서마다 읽는 Agent. 2026-12-04 outline_guide grilling(Ji 확정): outline 1차와 2차는 step과 Ji 확인은 따로, 파일은 하나. 셀프 검토 잠정 방식(§3). 2026-12-05 "검토할 것" grilling(Ji 확정): §0 목표, step 1·2 목적과 판별 질문을 outline_guide로 옮김, 가이드 표에 self_check_system, 1-2 폴더 이름 통일. 2026-12-05 후속 세션(Ji 확정): Ji가 lessons를 재료(outline_ji, 레슨별 마지막 판, 첨부)만 남기고 나머지를 [_archive/261205_lessons정리/](../../../_archive/261205_lessons정리/)로 옮김, §0 정해진 길 밖의 자료, §3 열람 승인 요청, §5 lessons.md 포인터. 같은 세션: §3 "넷뿐"을 판별 질문으로(Ji에게 올리는 것), 올리는 때(쓰기 전·쓴 뒤). 2026-12-08 대사 퀄리티 grilling Round 12(Ji 확정): 화면 기획을 outline 2차에서 대사 step으로 옮김. outline에는 Ji가 고른 화면 재료만 두고, 대사 Agent가 대사를 쓰며 화면이 맡을 것을 짧은 메모로 달고, conti에서 그 메모를 제작용 화면 지시로 바꾼다(§1, §2 step 2~4, §4). 2026-12-13 Hangul-1 ji_edit grilling(Ji 확정, Round 2 Q1·Round 3 Q1~Q3): §0 전 판 정의와 예, §5 레슨 폴더 인덱스.
대상: 레슨을 만드는 Agent.

---

## 0. 이 문서가 하는 일

**목표**(Ji 2026-12-01, 2026-12-05): Agent의 reasoning과 설계 능력을 살려 작업의 자율성을 높이되, Ji가 원하는 퀄리티의 레슨이 나오게 해서 레슨 제작이 효율적으로 돌아가게 한다. Ji의 검수에는 Ji만 판단할 수 있는 것만 남긴다. 이 체계의 가이드는 모두 이 목표를 위해 있다.

- 강의 하나가 만들어지는 전체 지도다. 지금 어느 step인지, 그 step이 무엇을 하는지, 어느 가이드를 따르는지, 어디서 Ji 확인을 받는지, 수정이 나오면 어디로 돌아가는지 알려 준다.
- step 안에서 어떻게 하는지는 쓰지 않는다. 각 가이드가 맡는다. 가이드의 내용을 여기에 옮겨 적지 않는다(CLAUDE.md §5).
- step이 끝났는지는 산출물 파일을 채웠는지가 아니라 그 step의 목적이 이뤄졌는지로 판단한다(CLAUDE.md §6). 옛 production_guide_v2는 step을 "무엇을 만드는가(파일)"로 정의해서, 파일을 채우면 step이 끝난 것이 됐다.
- 가이드마다 아직 정하지 않은 것과 재료는 그 가이드의 맥락 절(작성 전 가이드)이나 '정리에서 옮겨 온 것' 절(초안 가이드), outline_guide는 §9 "아직 정하지 않은 것", revision_guide_v1과 self_check_system_v1은 §3 [열림](재료는 각 파일 머리가 가리키는 재료 파일)에 있다. 작업 구조를 바꾼 경위는 [과정_기록.md](../과정_기록.md)에 있다.

**가이드**

| 가이드 | 맡는 일 | 상태 |
|---|---|---|
| [input_guide](input_guide.md) | step 0. 레슨 계획을 만드는 법: 출처(Ji의 판단이 남는 모양, 출처 확인, 위계), 칸 채우기, 여러 레슨에 걸리는 결정, Ji 레벨 확인, Curriculum Map과의 경계. 레슨 계획을 만드는 Agent만 읽는다. 칸과 구분의 뜻과 고치는 모양은 레슨 계획 머리에 있다 | 초안(2026-12-04), Ji 확인 전 |
| [outline_guide_v3_초안](outline_guide_v3_초안.md) | 레슨 논리와 흐름, Ji가 고른 설명 수단. 레슨 계획을 읽는 법, 넣을 것과 범위, 학생 위치. outline은 한국어 한 파일, Ji 확인 한 번 | 초안(2026-12-08), v3 전 임시. Hangul-1 뒤 보완 |
| [display_guide](display_guide.md) | 대사 step에서 대사와 함께 정하는 화면 메모(Show, don't tell), conti의 화면 지시(메모를 제작용으로) | 작성 전 |
| [대사_guide_v3](대사_guide_v3.md) | outline 확정 뒤 영어 대사와 화면 메모 | v3(2026-12-12), Ji 판정 전. 옛 초안(2026-12-08)은 _archive. Hangul-1 Brian판 뒤 보완 |
| [revision_guide](revision_guide_v1.md) | Ji 확인에서 나온 수정과 피드백을 다루는 법. 셀프 검토도 이 가이드로 한다(Ji 2026-12-12, §3) | v1(2026-12-13). §1 [확정]만 따른다. §2(Hangul-1에서 해 본 것)는 Ji 판정 전이라 기준이 아니다 |

가이드 표의 옛 행(2026-12-08 대사 퀄리티 Round 33 Q1에 바꿈): [outline_guide_v2](../../../_archive/261214_셀프지속개선_옛가이드/outline_guide_v2.md)(초안 2026-12-04) → 닫힘(Round 13): 고치지 않고 v3를 새로 씀. [대사_guide_v2](../../../_archive/261214_셀프지속개선_옛가이드/대사_guide_v2.md)(초안 2026-12-07) → 닫힘(Round 11): 쓰지 않음. 둘 다 v3 전까지 위 초안을 쓴다(Round 30 Q3).
| [self_check_system](self_check_system_v1.md) | Agent가 산출물을 Ji에게 내기 전에 스스로 점검하는 체계(§3 셀프 검토) | v1(2026-12-13). §1 [확정]만 따른다. §2(Hangul-1에서 해 본 것)는 Ji 판정 전이라 기준이 아니다 |

작성 전이거나 Ji 판정 전인 가이드가 맡는 step을 해야 하면, 그 가이드의 [확정](작성 전 가이드는 맥락 절, revision_guide_v1과 self_check_system_v1은 §1)만 따르고 정해지지 않은 것은 Ji에게 묻는다(Hard Stop 2).

**읽는 것**: 모든 step의 Agent는 이 문서와 그 step의 가이드를 읽는다. 레슨 내용의 기본 입력은 레슨 계획([production/lesson_plan_input.md](../production/lesson_plan_input.md))이다. 칸마다의 정의는 그 파일 머리에 한 번만 둔다. 레슨 계획이 가리키는 출처(Curriculum Map, outline_ji, raw 등)와 앞선 레슨의 Ji 확인을 받은 산출물은 그 step 가이드가 정한 때 연다.

**정해진 길 밖의 자료**(Ji 2026-12-05): [02_product/lessons/](../../lessons/)(레슨 재료: outline_ji, 레슨별 마지막 판, 첨부. 지도는 [lessons.md](../../lessons/lessons.md))는 레슨 계획이 자료 메모로 가리킨 것을 그 step 가이드가 정한 판단에 연다. 그 밖의 자료([_archive/](../../../_archive/)의 옛 판과 작업 과정, 같은 레슨의 전 판, lesson_topic_agent 시트)는 열람 사유를 붙여 Ji 승인을 받고 연다(요청하는 때와 모양은 §3). 막는 이유는 결과물 퀄리티의 오염이다: 같은 종류의 옛 산출물에 끌려감, 옛 방식을 지시로 읽음, 바뀐 Ji 결정을 지금 결정으로 읽음, 한 자리의 수정을 규칙으로 일반화함.
- 판별 질문: 내가 이 자료로 내리려는 판단에 이 자료를 쓰라고 가이드나 레슨 계획이 정해 두었는가?
- **전 판**(Ji 2026-12-13): 같은 레슨의 판 가운데 지금 작업하는 판의 입력이 아닌 판이다. 지금 판의 입력인 판(Brian이 고칠 dwight판, 완성할 ji_edit)은 전 판이 아니다. 전 판은 Ji가 열라고 할 때만 연다. 열 때는 레슨 폴더 인덱스(§5)로 그 판이 무엇이고 어떤 맥락에서 나왔는지 알고 읽는다.
- 예: Hangul-1의 옛 draft(session v1, ji_edit 등)는 2026-12-12 [_archive/261212_Hangul_draft/](../../../_archive/261212_Hangul_draft/)로 옮겼다가 Ji가 2026-12-13 레슨 폴더 `draft/`로 다시 꺼냈다(그 archive 폴더는 비었다). 판마다의 맥락은 레슨 폴더 인덱스 [production/02_Hangul/1_Introduction_to_Hangul/1_Introduction_to_Hangul.md](../production/02_Hangul/1_Introduction_to_Hangul/1_Introduction_to_Hangul.md)에 있다.
- 예: 대사 Agent에게 outline_ji는 정해진 길 밖이다. 대사 입력은 Ji가 확인한 outline뿐이고, outline은 outline_ji와 다른 흐름을 골라 Ji 확인을 받았을 수 있다. → 닫힘(2026-12-08 대사 퀄리티 Round 29 Q2): 대사 입력은 Ji가 확인한 outline, 레슨 계획, 레슨 계획이 가리킨 raw, outline이 가리킨 연관 레슨(바로 앞 레슨이 아니라 레슨 계획에서 찾은 연관 레슨, Ji 2026-12-11·12-12)의 Ji 확인 대사(잠정, Round 33 Q3)다. raw 읽는 법은 대사_guide_v3 §2. outline_ji는 대사 Agent에게 여전히 길 밖이다(Ji의 선택은 outline에 옮겨 온다). conti Agent에게 lessons의 옛 conti도 그렇다.
- 예: [_archive/261208_Hangul-6_초기화/](../../../_archive/261208_Hangul-6_초기화/)(Hangul-6의 옛 outline과 draft v1~v4)는 폐기한 산출물이다. 그것으로 나온 대사가 쓰레기여서, 앞으로 나올 결과물이 오염되지 않게 Ji가 폐기했다(Ji 2026-12-08). 그 안의 outline은 Ji 확인을 받았어도 출발점이나 참고로 쓰지 않는다. Hangul-6를 새로 만들 때도 열지 않는다. 실패 사례를 분석하는 용도로만, 열람 사유를 붙여 Ji 승인을 받고 연다.

---

## 1. 흐름

```
step 0 레슨 계획 (input_guide): 레벨마다 한 번, 그 레벨 제작 전 → Ji 확인(레벨 묶음)

레슨마다
(→ 방향 바뀜, 2026-12-08 대사 퀄리티 Round 32 Q1: outline은 1차·2차로 나누지 않고 outline 한 번 쓰고 Ji 확인 한 번(outline_guide_v3_초안). 아래 step 1·2와 이 문서의 1차·2차 줄은 그 전 기록이다. 아직 열린 것: v3 확정 때 이 문서를 다시 쓴다(Round 33 Q2).)
step 1 outline 1차 (outline_guide) → 셀프 검토 → Ji 확인
→ step 2 outline 2차 (outline_guide) → 셀프 검토 → Ji 확인
→ step 3 영어 대사 + 화면 메모 (대사_guide_v3, display_guide) → 셀프 검토 → Ji 확인(검수)
→ step 4 conti (display_guide) → 셀프 검토 → Ji 확인 = 최종 conti

Ji 확인에서 수정이 나오면 수정 고리(§4, revision_guide)
  draft에서 논리가 바뀌면 outline 새 판으로 되돌아간다(outline 1차까지 바뀌는지에 따라 길이 갈린다)

outline 1차와 2차는 step과 Ji 확인은 따로, 파일은 하나다(§5)
```

---

## 2. step

step마다 여섯 줄이다. 목적과 판별 질문 두 줄은 가이드가 생기면 "목적과 판별 질문: 그 가이드의 절" 한 줄로 바뀐다(상태 줄). step 4의 문구는 가이드가 아직 없어서 여기 둔 잠정 문구다.

**step 0 레슨 계획 (레벨 단위)**
- 하는 일: 그 레벨 제작 전에 레슨마다 Ji가 이미 내린 판단을 출처와 함께 레슨 계획에 모으고 Ji 확인을 받는다.
- 목적과 판별 질문: [input_guide.md](input_guide.md) §1
- 누가: Agent → Ji 확인(그 레벨 레슨을 묶어서 한 번). Ji가 아무것도 쓰지 않은 레슨도 칸을 다 채워 확인받는다.
- 입력: Ji의 판단이 있는 출처(어느 것을 어떻게 읽는지는 input_guide). 실제 폴더와 파일이 index 엑셀보다 우선한다(CLAUDE.md §10). raw는 읽기 전용이다.
- 산출물: [lesson_plan_input.md](../production/lesson_plan_input.md)의 그 레벨 레슨 항목. 레슨 폴더에는 input 파일을 두지 않는다.
- 가이드: input_guide

**step 1 outline 1차** (→ 방향 바뀜, Round 32 Q1: step 1·2는 outline 한 번으로. outline_guide_v3_초안. 아직 열린 것: v3 확정 때 다시 씀)
- 목적과 판별 질문: [outline_guide_v2.md](../../../_archive/261214_셀프지속개선_옛가이드/outline_guide_v2.md) §5 → 지금은 [outline_guide_v3_초안.md](outline_guide_v3_초안.md) §0·§7(Round 33 Q1)
- 누가: Agent → 셀프 검토 → Ji 확인
- 입력: 레슨 계획(읽는 법과 출처를 여는 때는 outline_guide), 이 레슨 개념과 관련 있는 앞선 레슨의 Ji 확인을 받은 산출물(어느 레슨을 볼지는 outline_guide)
- 산출물: `outline/{L}_outline_vN.md`의 위층(1차)
- 가이드: outline_guide

**step 2 outline 2차**
- 목적과 판별 질문: [outline_guide_v2.md](../../../_archive/261214_셀프지속개선_옛가이드/outline_guide_v2.md) §6 → 지금은 step 2가 없다(아래 방향 바뀜)
- 누가: Agent → 셀프 검토 → Ji 확인
- 입력: 같은 outline 파일에서 Ji가 확인한 위층(1차), 레슨 계획
- 산출물: 같은 파일의 다음 판에 아래층(2차)을 더한다
- 가이드: outline_guide. 화면은 Ji가 고른 화면 재료(사진, 캡처, 클립 등)만 적는다. 화면 기획은 step 3에서 한다(Ji 2026-12-08)

**step 3 영어 대사 + 화면 메모**
- 목적과 판별 질문: [대사_guide_v3.md](대사_guide_v3.md) §0·§1
- 누가와 흐름(대사퀄리티 지속개선 grilling Round 11~14, Ji 2026-12-14): 메인 세션 지시서 → dwight판 → Brian 검토와 Brian판 → Ji ji_edit 한 번 → Brian 판정 안과 완성본 → Ji 확인(더 고치면 완성만 되풀이) → FINAL → Brian 셈과 협업 보고 → 다음 레슨 지시서 "지난 레슨 피드백" 칸. 일마다 여는 것과 쓰는 것(작업 카드)은 dwight는 [dwight_guide](../../../.claude/agent-memory/dwight/dwight_guide.md) §3 D1, Brian은 [brian_guide](../../../.claude/agent-memory/brian/brian_guide.md) §3에 있다. dwight와 Brian은 Ji가 메인 세션에서 부른다. FINAL 뒤 step 4 conti는 메인 세션이 협업 보고와 따로 한다.
- 메인 세션 몫:
  - 지시서: [dwight_guide](../../../.claude/agent-memory/dwight/dwight_guide.md) §7대로 쓴다. Brian은 수정 뒤 지시서 개선 제안만 올린다(Ji 2026-12-12).
  - dwight와 Brian은 보고를 각자 `reports/`에 같은 형식으로 직접 쓴다([dwight_guide](../../../.claude/agent-memory/dwight/dwight_guide.md) §5, Ji 2026-12-14). 메인 세션은 그 답을 Ji에게 전한다.
  - ji_edit 사본: Brian판을 복사해 `{L}_draft_vN_ji_edit.md`(N은 Brian판 번호, 머리 입력 줄은 Brian판 링크)로 Ji에게 준다. 완성본은 Brian이 `{L}_draft_vN_ji_edit_완성.md`로 쓴다(Ji 한국어 메모는 [revision_guide_v1](revision_guide_v1.md) §1). 판정은 첫 ji_edit(Ji 손 그대로)로만 센다(Round 14 Q1).
  - Ji가 "확정"하면 `{L}_draft_FINAL.md`로 저장하고, 레슨 계획 상태 칸(§3)과 레슨 폴더 인덱스 행(§5)을 적는다.
- 입력: 2차까지 Ji 확인을 받은 outline 판과 가이드뿐이다. 앞선 대화 맥락은 근거가 아니다. → 닫힘(2026-12-08 대사 퀄리티 Round 29 Q2, Round 33 Q3): Ji 확인을 받은 outline, 가이드, 레슨 계획, 레슨 계획이 가리킨 raw, outline이 가리킨 연관 레슨(레슨 계획에서 찾은 연관 레슨, Ji 2026-12-11·12-12)의 Ji 확인 대사(잠정). 앞선 대화 맥락은 근거가 아니다.
- 산출물: `draft/{L}_draft_vN.md`(dwight판은 `_dwight`, Brian판은 `_brian`을 붙인다. Ji 결정, 계획서 §3). 화면이 맡을 것은 대사 사이에 짧은 메모로 단다(무엇을 보여 주는지만)
- 가이드: 대사_guide_v3. 대사를 쓰면서 무엇을 말로 하고 무엇을 화면에 맡길지 같이 정한다(Ji 2026-12-08). 이유: 말과 화면을 가르는 판단은 흐름을 쓰는 쪽만 제대로 할 수 있다. 대사 뒤에 다른 단계가 화면을 붙이면 화면이 할 일을 대사가 이미 말해 버리고(과정_기록 #8), 화면을 먼저 정하면 대사가 화면 칸에 끌려간다. 대사가 설명을 화면으로 떠넘겨 말을 줄이지 않았는지는 Ji의 대사 확인에서도 본다. 원칙은 display_guide

**step 4 conti**
- 목적: 확정된 대사의 화면 메모를 제작용 화면 지시로 바꿔 영상 도구로 바로 만들 수 있게 한다. BEAT의 문구와 타이밍은 대사 단어에 묶이므로 대사가 확정된 뒤에 쓴다.
- 판별 질문(잠정): 영상을 만드는 쪽이 이 conti만 보고 무엇을 언제 띄울지 되묻지 않아도 되는가? 화면과 대사가 같은 것을 두 번 말하지 않는가?
- 누가: Agent → 셀프 검토 → Ji 확인. Ji가 확인한 판이 최종 conti다.
- 입력: 확정된 draft와 그 안의 화면 메모, outline의 Ji가 고른 화면 재료
- 산출물: `conti/{L}_conti_vN.md`
- 가이드: display_guide

---

## 3. Ji 확인과 셀프 검토

- **Ji 확인 자리는 다섯 곳이다**: 레슨 계획(step 0, 레벨마다 한 번), outline 1차 끝, outline 2차 끝, 영어 대사 끝, conti 끝. Ji 확인을 받아야 다음 step으로 간다. 무엇을 어떤 형식으로 확인받는지는 각 가이드가 정한다. → 방향 바뀜(2026-12-08 대사 퀄리티 Round 11, Round 23 Q3): outline은 1차·2차로 나누지 않고 outline 한 번, 그다음 대사. → 닫힘(Round 32 Q1): outline_guide_v3_초안 §6. 이 문서 전체를 다시 쓰는 것은 v3 확정 때(Round 33 Q2).
- **Ji 확인을 받으면 적는다**: 레슨마다의 Ji 확인(outline 1차, outline 2차, 영어 대사, conti)을 받으면, 그 Agent가 레슨 계획의 그 레슨 상태 칸에 Ji 확인을 받은 산출물과 판을 적는다. 다른 레슨의 outline Agent가 이 칸을 보고 Ji 확인을 받은 산출물을 찾는다. 적는 모양은 레슨 계획 머리 "고칠 때"에 있다.
- **Ji에게 올리는 것**(Ji 2026-12-05. 옛 "Ji에게 묻는 것은 넷뿐"을 바꿈): 근거로 답이 하나로 좁혀지지 않고 틀리면 결과물이 달라지는 판단, 그리고 Ji가 이미 정한 것을 바꾸는 판단. 나머지는 Agent가 추측해 정한다(CLAUDE.md §1-1).
  - 판별 질문: 이 판단의 답을 가이드, 레슨 계획(과 그것이 가리킨 자료), Ji 확인을 받은 산출물(레슨 계획 상태 칸에 Ji 확인으로 적힌 판), ji_intention 가운데 무엇으로 댈 수 있는가? 댈 수 없어 내 일반 지식이나 감으로 정하는데, 틀리면 결과물이 달라지는가?
  - 정확도가 Ji의 수고보다 앞선다. 애매하면 올린다.
  - 올릴 때는 문제를 정확히 쓴다: 어느 자리에서 무엇이 걸렸는지, 왜 근거로 좁혀지지 않는지, 어느 쪽이냐에 따라 결과물이 어떻게 달라지는지, 추측한 답과 그 이유. Ji의 "응"을 받으려고 문제를 줄이거나 덮지 않는다. 정확한 보고가 정확한 피드백을 받고, 그것이 결과물의 퀄리티를 만든다.
  - Agent가 안다고 착각하기 쉬운 자리: 한국어의 실제 쓰임, Ji의 경험·원어민 감각·반박할 통념, Ji의 개념이나 용어 체계. 목록이 아니라 판별 질문이 자주 걸리는 예다.
  - 같은 질문이 레슨마다 되풀이되면 정해진 길(근거표 갱신 제안, 가이드, 레슨 계획)로 만들자고 제안한다.
- **올리는 때**(Ji 2026-12-05): 쓰기 전 한 번, 쓴 뒤 한 번이다. 정해진 입력을 다 읽은 뒤, 답에 따라 그 step의 뼈대가 달라지는 질문(outline 1차면 논리 줄이나 넣고 뺄 것이 갈리는 것)만 열람 승인 요청과 같이 묶어 쓰기 전에 올린다. 틀린 추측 위에 판 하나를 통째로 쓰지 않기 위해서다. 나머지는 step 끝 Ji 보고에 올린다. 쓰기 전에 올릴 것이 없으면 바로 쓴다.
- **열람 승인 요청은 Ji에게 올리는 것과 따로다**(Ji 2026-12-05): 정해진 길 밖의 자료(§0 읽는 것)가 필요하면, 정해진 입력을 다 읽은 뒤 쓰기 전에 한 번에 묶어 요청한다. 네 줄로 쓴다: 자료 / 내리려는 판단 / 정해진 길로 안 되는 이유 / 가져올 것과 가져오지 않을 것. 쓰는 도중에 필요해지면 멈추지 않고 그 자료 없이 쓰고, step 끝 보고에 요청과 그 자료로 달라질 수 있는 것을 붙인다. Ji가 "응"하고 같은 요청이 또 나올 만하면 정해진 길(가이드, 레슨 계획, lessons.md 가운데 하나)로 만들자고 제안한다. 요청이 드물어야 Ji의 부담이 늘지 않는다(§0 목표).
- **셀프 검토 하는 이와 쓰는 가이드**: 셀프 검토는 Brian이 직접 하거나, 메인 세션 agent가 Brian의 셀프 검토 체계를 그대로 써서 한다. 그때 쓰는 것은 두 가이드다. 고치는 법은 [revision_guide_v1](revision_guide_v1.md), 체계는 [self_check_system_v1](self_check_system_v1.md)다(Ji 2026-12-12). 지금 상태는 각 파일 머리에 있다. 두 가이드의 §1 [확정]이 정하지 않은 것은 아래 잠정 방식을 따른다(self_check_system_v1 §1).
- **셀프 검토 자리는 네 곳이다**: outline 1차, outline 2차, 영어 대사, conti 뒤. (→ 방향 바뀜, Round 32 Q1: outline은 한 번이라 셋. 아직 열린 것: v3 확정 때 다시 씀) 셀프 점검 체계(의도를 모르는 청자, hook 같은 장치)는 따로 기획해서 도입한다(정할 것은 [self_check_system_v1.md](self_check_system_v1.md) §3 [열림], 재료는 그 파일 머리가 가리키는 재료 파일). 그 전까지는 잠정으로, Agent가 산출물을 Ji에게 내기 전에 그 step의 가이드(outline이면 outline_guide)대로 이행됐는지 마지막으로 한 번 확인한다. 무엇으로 확인하는지는 그 가이드가 정한다(Ji 2026-12-04). Ji가 보기 전에 셀프 검토로 고친 것은 같은 판 안에서 고친다.

---

## 4. 수정 고리

Ji 확인에서 피드백이나 ji_edit이 나오면 revision_guide를 따른다. revision_guide는 수정을 논리, 대사, 화면으로 나누고, 논리는 outline_guide, 대사는 대사_guide_v3(그 전 대사_guide_v3_초안, 대사_guide_v2), 화면은 display_guide로 보낸다. 나누는 판별 질문과 절차는 revision_guide에 있다.

**되돌아가는 길**
- outline 판에 Ji가 준 피드백: 그 outline의 수정기록을 거쳐 다음 판으로 간다. 2차 판에 준 피드백이 위층(1차)까지 바꾸면 같은 다음 판에서 두 층을 함께 고치고 Ji 확인은 한 번 받는다. 위층의 변경이 Ji의 피드백 자체에서 나왔기 때문이다.
- draft ji_edit에서 Ji가 논리를 바꿨을 때: Agent가 그 논리를 outline 새 판에 옮긴다(수정기록의 계기는 "draft vN ji_edit"). 그 논리 때문에 깨지는 다른 자리를 찾아 고치고, Ji 논리 자체의 허점은 고치지 않고 짚어 묻는다.
  - 영향이 아래층(2차) 안에서 끝나면: outline 새 판과 draft 새 판을 같이 내고 Ji 확인은 한 번 받는다.
  - 위층(1차)까지 바뀌면: outline 새 판(위층과 그에 맞춘 아래층)부터 Ji 확인을 받고 draft로 간다.
  - 이유: 대사 step의 입력은 Ji가 확인한 outline뿐이다. (→ 닫힘, Round 29 Q2: 입력에 raw와 앞 레슨 대사가 더해졌어도 논리의 정본은 Ji가 확인한 outline이다. raw는 설명 수단만 보탠다.) outline이 바뀐 논리를 담지 않으면 다음 수정이나 셀프 검토가 옛 논리를 기준으로 돌아, Ji가 새로 짠 논리를 Agent가 되돌린다.
- conti에서 Ji가 화면을 고쳤을 때
  - 보여 주는 방식만 바뀌면: conti 다음 판으로 간다.
  - 화면이 맡는 일이 바뀌면: draft 새 판에서 화면 메모와 그에 걸린 대사를 고치고 conti 새 판을 같이 낸다. Ji가 고른 화면 재료가 바뀌면 outline 새 판에도 맞춘다. 위층(1차)까지 바뀌면 outline 새 판부터 Ji 확인을 받는다.
- 영어만 고친 수정: 대사_guide_v3으로 다룬다(그 전 대사_guide_v3_초안, 대사_guide_v2).

수정 고리 끝에 Agent가 근거표 갱신을 제안하고 Ji가 "응"하면 넣는다(§6).
수정 고리 끝에 레슨 계획에 영향이 있는지도 본다. 경우와 절차는 revision_guide가 정한다. revision_guide_v1이 이것을 정하기 전에는(§3 [열림]) 재료 파일 [revision_guide_v1_재료.md](재료/revision_guide_v1_재료.md)의 [재료] "레슨 계획에 미치는 영향"과 레슨 계획 머리의 "고칠 때"를 따른다(잠정).

---

## 5. 판, 폴더, 파일

**판**
- 판은 Ji에게 보여 준 한 번이다. 보여 준 판은 고치지 않고 다음 번호로 간다.
- 번호는 산출물마다 따로 매긴다(outline, draft, conti 각각 v1부터). outline은 1차와 2차가 한 번호를 이어 쓴다.
- outline은 파일 하나에 1차가 위층, 2차가 아래층이다. 두 층에 무엇을 쓰고 어디서 가르는지는 outline_guide가 정한다.
- 다음 판은 `{L}_{산출물}_vNtovN+1_수정기록.md`를 거쳐 만든다. outline의 다음 판은 Ji가 그 outline 판을 보고 준 피드백으로 만든다. 예외는 둘이다. 1차 Ji 확인 뒤 아래층(2차)을 처음 더한 판, 그리고 §4의 draft ji_edit이 논리를 바꾼 경우다.
- ji_edit(Ji가 직접 고치는 사본)은 draft에만 있다.

**폴더**: 2026-12-02부터 생기는 작업물은 [02_product/02_course_creation/production/](../production/) 아래에 둔다. 레슨 재료([02_product/lessons/](../../lessons/), [lessons.md](../../lessons/lessons.md))와 섞지 않는다. 레벨·레슨 폴더 이름은 raw([02_product/01_raw/01_by_level_lesson/](../../01_raw/01_by_level_lesson/))와 같게 한다. 레슨 폴더는 그 레슨 작업을 시작할 때 만든다.
```
production/
├─ lesson_plan_input.md   레슨 계획(모든 레벨, step 0)
├─ 02_Hangul/
└─ Level_1/
   └─ {레슨 폴더}/
      ├─ {레슨 폴더}.md   레슨 폴더 인덱스
      ├─ outline/    {L}_outline_v1.md, {L}_outline_v1tov2_수정기록.md, {L}_outline_v2.md ...
      ├─ draft/      {L}_draft_v1.md, {L}_draft_v1_ji_edit.md, {L}_draft_v1tov2_수정기록.md ...
      └─ conti/      {L}_conti_v1.md ...
```
- 1-2의 레슨 제목은 "Showing Respect"로 바뀌었고, raw·lessons·production 폴더 이름은 모두 `2_Showing_Respect`다(2026-12-05 통일). worklog, conversation_log, 옛 문서에 남은 옛 이름 "Intro to Politeness Level"(`2_Intro_to_Politeness_Level`)은 같은 레슨이다.
- Hangul-6의 옛 산출물(옛 두 폴더 구조 포함)은 2026-12-08 [_archive/261208_Hangul-6_초기화/](../../../_archive/261208_Hangul-6_초기화/)로 폐기했다(§0). Hangul-6는 커리큘럼 순서가 오면 이 구조로 새로 만든다.

**파일**
- 남기는 것: 레슨 폴더 인덱스, outline, draft, ji_edit, conti, 수정기록, 셀프 검토 기록(형식은 셀프 점검 체계와 함께 정함).
- 레슨 폴더 인덱스(Ji 2026-12-13): 레슨 폴더 루트의 `{레슨 폴더 이름}.md`. 그 폴더의 파일마다 한 행, 여섯 칸: 파일 / 누가 언제 / 기준과 입력 / Ji 확인 / 지금 쓰임 / 읽을 때 알아야 할 것. 파일을 만들거나 Ji 확인을 받은 Agent가 그 행을 더하거나 고친다. 판끼리 맥락 없이 섞어 읽지 않게 하고, Ji가 전 판을 열라고 할 때 고르게 돕는다(§0 전 판).
- 두지 않는 것: approach. Ji의 결정은 그 결정이 바꾼 산출물에 반영되고(레슨 핵심 같은 것은 outline 1차, 문장 결정은 draft), 경위는 conversation_log에 남는다. 작성_prompt, handoff, 작성 계획은 레슨 폴더에 두지 않는다(필요하면 01_inbox).

**옛 문서는 참고용이다**: 옛 production_guide_v2, 대사_guide_v1([_archive/261201_대사_프로세스_update/instructions/](../../../_archive/261201_대사_프로세스_update/instructions/)), 옛 레슨 작업 자료([_archive/261205_lessons정리/](../../../_archive/261205_lessons정리/): 지난 판, approach·edit_log·listener·selfcheck), 제작audit_1118은 Agent가 전에 어떻게 일했는지 보는 자료이지 지시가 아니다(CLAUDE.md §4).

---

## 6. ji_intention과 근거표

- **여는 때**: CLAUDE.md §1-1 2번을 따른다. 고정된 step이나 자리에서 읽지 않고, 가이드의 원칙으로 Ji의 의도에 관한 판단이 서지 않거나 둘로 갈릴 때 필요한 항목만 읽는다.
- **열었을 때 볼 항목**: 그 판단에 맞는 항목을 연다. outline step은 [ji_intention.md](ji_intention.md) §1(논리), 대사 step은 §1과 §2(영어 대사)를 가르지 않는다(문장과 문장 사이 논리는 대사 몫, Ji 2026-12-07). §3(작업 방식)은 모든 step. §1 항목 중 어느 것이 1차, 어느 것이 2차 몫인지는 outline_guide가 정한다.
- **셀프 점검**: 항목마다 있는 "갈린 곳"(Agent의 해석이 Ji와 갈린 곳)은 셀프 점검의 재료다. 쓰는 법은 [self_check_system_v1.md](self_check_system_v1.md)가 정한다(Ji 2026-12-07).
- **갱신하는 자리**: 수정 고리 끝. Agent가 [ji_intention_근거표.md](ji_intention_근거표.md)에 넣을 행을 ji_intention.md §4 방식으로 제안하고, Ji가 "응"하면 넣는다. 제안 방식은 revision_guide가 정한다.

---

## 7. 여러 레슨을 만들 때

- GOLDEN SAMPLE은 다른 레슨보다 먼저 만든다. 그때 이전 산출물을 쓰는 법과 학생 위치는 outline_guide §9에서 정한다(미정).
- 학생 위치를 잡는 법은 outline_guide §5 2)(잠정)를 따른다. 레슨을 만드는 순서는 그 결과에 맞춰 정한다(미정). → 닫힘(2026-12-08 대사 퀄리티 Round 23 Q2): 웬만하면 커리큘럼 순서대로 만든다. 학생 위치가 앞 레슨부터 차례로 쌓이게 하기 위해서다.

---

## 검토할 것 (2026-12-04 문서 정리. 2026-12-05 grilling 뒤 남은 것)

2026-12-04에 찾은 9개 가운데 처리된 것(옛 1, 2, 6~9번)은 본문에 반영하고 여기서 지웠다. 옛 5번("넷뿐"과 outline에서 Ji에게 올리는 것)과 2026-12-05 새로 나온 "lessons 옛 자료의 구분과 활용"은 같은 날 후속 세션에서 처리했다(§0 정해진 길 밖의 자료, §3 Ji에게 올리는 것·올리는 때·열람 승인 요청, §5, lessons.md, outline_guide §5·§7). 경위는 log 2026-12-05 15:48~18:28(검토할 것 grilling)과 18:42~22:51(후속 세션). 옛 3번(대사 step에서 ji_intention을 여는 때)은 2026-12-07 대사_guide_v2 세션에서 처리했다(§6, 대사_guide_v2 §0). 아래는 아직 끝나지 않은 것과 처리하기로 한 방식이다(Ji 2026-12-05).

1. **§4와 revision_guide의 몫**(옛 4번): 본문은 그대로 둔다. revision_guide를 쓸 때 수정 시나리오를 짚으며 함께 볼 고려사항으로 넘겼다. 메모는 revision_guide_v1 §3 [열림].
