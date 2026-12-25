# 가이드 문서 작업 context

> **가이드를 다 만든 뒤 이 문서를 정리하는 법**(Ji 결정, 2026-12-03)
> - 지우지 않는다. 각 step Agent가 작업할 때 맥락을 참고하는 문서로 남긴다.
> - 그때 정리한다. 가이드 세션이 진행 중인 동안에는 번호와 기록 포인터를 그대로 둔다. 세션들이 이것으로 conversation_log와 대조하며 일하기 때문이다.
> - 정리할 것: 인터뷰 번호(Q, I, O, E 등)와 "[확정 Qn]" 같은 표시를 다 뺀다. conversation_log, sofar, 작업 prompt를 따로 열지 않아도 뜻이 통하게, 결정과 그 이유를 문장으로 풀어 쓴다. 가이드로 대체된 내용은 그 가이드를 가리키는 줄로 바꾼다.
> - step Agent가 이 문서를 언제 여는지는 정리할 때 Ji와 정한다.

상태: 2026-12-02. production_guide v3 설계 인터뷰 도중에 만들었다. 같은 날 Q20~Q38 결정과 ji_intention 여는 때(Q46~Q50)를 반영하고, 인터뷰 전체(Q1~Q36)와 맞대 빠진 것을 채웠다. 설계 인터뷰는 끝났고 production_guide_v3.md를 썼다. 나머지 가이드(input, outline, display, 대사, revision)는 아직 쓰지 않았다.
대상: 아래 가이드 문서를 하나씩 쓰게 될 다른 세션의 Claude.

**각 가이드 세션을 시작할 때**
1. 이 문서의 §1~§3을 읽는다.
2. 맡은 가이드의 §4 절을 읽는다. 그 절의 "그 세션에서 정할 것"이 그 세션의 할 일 목록이다. "근거"와 "참고"로 표시된 자료는 그 표시대로 쓴다(§3 근거와 참고).
3. 결정의 원문(질문, 의도, Ji 답)은 [production_guide_sofar_1201.md](production_guide_sofar_1201.md)(Q1~Q19)와 conversation_log의 2026-12-02 항목(Q15~Q33의 Ji 답)에 있다. sofar_1201은 Q15~Q19의 Ji 답을 담지 않았으니 그 다섯은 이 문서를 따른다.
4. 가이드가 완성되면 이 문서의 해당 절은 그 가이드로 대체한다(지우거나 고칠 때는 Ji 확인).

**표시**
- **[확정 Qn]**: Ji가 확정했다. Qn은 production_guide 설계 인터뷰의 질문 번호다.
- **[Ji 제안, 결정 대기]**: Ji가 낸 안이고 아직 정하지 않았다.
- **[Agent 제안, Ji 미확정]**: Agent가 낸 안이다. Ji가 정하지 않았으니 결정으로 쓰지 않는다. 그 가이드 세션에서 재료로만 쓴다.

---

## 1. 왜 가이드를 다시 짜는가 (모든 가이드에 공통)

- **목표**: Ji가 일일이 설명하지 않아도 Agent가 [1-1_draft_FINAL.md](../../../02_product/02_course_creation/production/Level_1/1_How_Korean_works/draft/1-1_draft_FINAL.md) 수준의 레슨을 만들게 한다. Ji의 검수에는 Ji만 판단할 수 있는 것만 남긴다.
- **진단**(Ji, 2026-11-26): Agent가 Ji의 목적을 하기 쉽고 확인하기 쉬운 대리물(지적 목록 처리, 한국어 메모를 문장 단위로 번역, 규칙이나 도구 통과, 누가 쓴 문장인지)로 바꿔치기하고 그것을 채우면 끝났다고 판정했다. 쓴 Agent는 자기 글을 자기가 의도한 뜻으로 듣는다. 실패할 때마다 문서나 장치를 하나씩 더 붙였고, 그것들도 대리물이 됐다.
- **근거 분석**(2026-12-01): 1-1·1-2 사건 133건 중 103건은 그때 Agent가 가진 근거로 맞힐 수 있었다. 실패 원인은 Ji의 의도를 몰라서가 아니라 Ji의 입력을 대리물로 처리한 데 있었다. 사건 전부는 [ji_intention_근거표.md](../../../02_product/02_course_creation/instructions/05_self-improve/ji_intention_근거표.md).
- **옛 production_guide_v2의 공통 원인**(2026-12-01 진단): step을 "무엇을 만드는가(파일)"로 정의해서, 파일을 채우면 step이 끝난 것이 됐다. step이 Ji의 목적에 무엇을 해야 하는지 확인하는 질문이 없었다. step별 진단은 sofar_1201 §3.
- **그래서 모든 가이드를 쓰는 법**: 경우와 사례를 나열하지 않는다. 그 가이드가 맡는 일의 목적(core principle)과, 목적이 이뤄졌는지 묻는 판별 질문으로 쓴다([CLAUDE.md §6-1](<../../../CLAUDE.md#6. 작업 원칙>)). 땜질의 정의는 [glossary.md](../../../02_product/02_course_creation/glossary.md). 지시를 더 적는 것만으로는 다음 Agent가 바뀌지 않았다. 쓴 Agent에 기대지 않는 장치(독립 점검, hook, 산출물 형식)가 필요한 자리는 표시만 해 둔다(작업 prompt 방향 4).
- **Ji의 의도를 추측할 근거**: [ji_intention.md](../../../02_product/02_course_creation/instructions/05_self-improve/ji_intention.md). 여는 때는 CLAUDE.md §1-1 2번: 고정된 자리에서 읽지 않고, 가이드의 원칙으로 Ji의 의도에 관한 판단이 서지 않거나 둘로 갈릴 때 필요한 항목만 읽는다 [확정 Q46, Q48]. 근거표 규칙은 그대로이고, 열 때는 그 항목의 절만 읽는다 [확정 Q49, Q51]. 각 항목의 "원칙 위치"는 비어 있고, 가이드를 쓰면 Ji 승인을 받고 연결한다. 이 연결이 "필요한 항목만 읽기"의 길이다(연결이 없으면 Agent가 항목 제목으로 고른다). 가이드가 다 완성되기 전에는 레슨 작업을 하지 않는다 [Ji, Q47]. 단, outline부터의 가이드는 실제 레슨 작업을 하면서 만든다. outline_guide는 한글 섹션 outline을 정식 판으로 만들며 쓴다(Ji 결정 2026-12-04, Q47을 이 범위에서 대체, §4-3). ji_intention §1(논리)은 outline 1차·2차, §2(대사)는 대사 step, §3(작업 방식)은 모든 step에서 쓰인다.

---

## 2. 가이드 체계와 제작 흐름

**문서와 맡는 일** [확정 Q2, Q12, Q20, Q22]

| 문서 | 맡는 일 | 상태 |
|---|---|---|
| production_guide | 강의 하나가 만들어지는 전체 지도. Agent가 어떤 작업을 할 때 어떤 가이드를 어떻게 따르는지 알려 준다 | 작성함([production_guide_v3.md](../../../02_product/02_course_creation/instructions/production_guide_v3.md)) |
| input_guide | step 0. 레슨 계획(`lesson_plan_input.md`)을 만들고 고치는 법. 레슨 계획을 만드는 Agent만 읽는다 [확정 I28] | 초안(2026-12-04, [input_guide.md](../../../02_product/02_course_creation/instructions/01_input/input_guide.md)), Ji 확인 전 |
| outline_guide | 레슨 논리와 흐름 설계. 큰 틀은 1차, 문단과 문단, 문장과 문장 사이의 디테일은 2차. 레슨 계획을 읽는 법과 판단 지침도 맡는다 [확정 I28, I30] | 초안(2026-12-04), Ji 확인 전([outline_guide.md](../../261214_셀프지속개선_옛가이드/outline_guide.md)) |
| display_guide | outline 2차에서 하는 화면 기획(이것도 레슨 논리 흐름의 범주), conti의 화면 지시 | 안 씀 |
| 대사_guide_v2 | outline 확정 뒤 영어 대사 작성 | 안 씀(파일만 있고 비어 있음. 재료는 §4-5) |
| revision_guide | 수정 지침 | 안 씀 |

**흐름**
```
step 0 레슨 계획 (input_guide): 레벨마다 한 번, 그 레벨 제작 전 → Ji 확인(레벨 묶음)

레슨마다
step 1 outline 1차 (outline_guide) → 셀프 검토 → Ji 확인
→ step 2 outline 2차 + 화면 기획 (outline_guide, display_guide) → 셀프 검토 → Ji 확인
→ step 3 영어 대사 (대사_guide_v2) → 셀프 검토 → Ji 확인(검수)
→ step 4 conti 화면 지시 (display_guide) → 셀프 검토 → Ji 확인 = 최종 conti

수정 고리: Ji 확인에서 수정이 나오면 revision_guide
  draft 수정이 논리를 바꾸면 outline 새 판으로 되돌아간다. outline 1차까지 바뀌면 그 판부터 Ji 확인을 받는다 [확정 Q27, 2026-12-04 outline 파일 하나]
```
- Ji 확인 자리는 레슨 계획(step 0, 레벨마다 한 번), outline 1차 끝, outline 2차 끝, 영어 대사 끝, 최종 conti 다섯 곳이다. 무엇을 어떤 형식으로 확인받는지는 각 가이드가 정한다 [확정 Q11, Q26, I21].
- 셀프 검토 자리는 outline 1차, outline 2차, 영어 대사, conti 뒤 네 곳이다 [확정 Q2, Q31]. 방법은 §3.
- step 0은 레슨마다가 아니라 레벨마다 한 번, 그 레벨 제작 전에 한다. 산출물은 레슨 계획 `production/lesson_plan_input.md`의 그 레벨 항목이고, Ji가 레벨 묶음으로 확인한다. 레슨별 `{L}_input.md`는 두지 않는다 [확정 I20, I21, I32. Q23을 대체].

**step별 지도 초안** [Agent 제안 2026-12-02, Q37에서 Ji가 잠정 OK. 판별 질문은 확정이 아니다]
step 하나는 여섯 줄로 쓴다 [확정 Q10]. 아래 표는 잠정이다. 특히 판별 질문은 Agent 초안일 뿐이고, 각 가이드의 판별 질문은 그 가이드 문서를 작업하면서 정한다(Ji, Q37). 각 가이드 세션은 이 초안에 묶이지 않는다.
- 목적과 판별 질문은 그 step의 가이드에만 둔다. production_guide는 그 자리를 가리키고 흐름(순서, 입력과 산출물, Ji 확인, 수정 고리)만 맡는다. 가이드가 아직 없는 step만 production_guide에 잠정 문구를 두고, 가이드를 쓰면 옮긴다 [확정 I31, 2026-12-03. Q37의 "production_guide 문구를 가이드에 맞춘다"를 대체].

| step | 목적 | 판별 질문 초안 | 입력 | 산출물 | 가이드 |
|---|---|---|---|---|---|
| 0 레슨 계획(레벨 단위) | input_guide §1 | input_guide §1 | Ji의 판단이 있는 출처(읽는 법은 input_guide) | `lesson_plan_input.md`의 그 레벨 항목 | input_guide |
| 1 outline 1차 | 레슨이 학생에게 남길 핵심, 그것을 위해 넣고 뺄 것, 부분의 구성과 순서 | 이 뼈대대로 레슨이 끝나면 학생이 핵심을 이해하게 되는가? 뺀 것은 갈 자리가 정해져 있는가? | 레슨 계획(읽는 법은 outline_guide), 앞선 레슨의 확정 산출물(범위는 §4-3) | `outline/{L}_outline_vN.md`의 위층(1차) | outline_guide |
| 2 outline 2차 + 화면 기획 | 부분과 문단마다 학생이 무엇을 이미 알고, 여기서 무엇을 이해하고, 왜 지금 듣고, 다음으로 무엇을 넘기는지. 화면이 맡을 것 | 대사를 쓰는 Agent가 이 outline과 가이드만 가지고 논리나 화면 역할을 하나도 새로 정하지 않고 쓸 수 있는가? | 확정 outline 1차, 레슨 계획 | 같은 파일 다음 판의 아래층(2차) | outline_guide, 화면 칸은 display_guide |
| 3 영어 대사 | 학생이 듣고 outline 2차가 정한 것을 그 순서대로 이해하게 되는, Ji가 직접 말할 영어 | 학생이 이 대사를 듣고 outline 2차가 정한 것을 그 순서로 이해하는가? 원어민이 그 자리에서 할 말로 들리는가? (Q37 Agent 초안) | 확정 outline 2차와 가이드뿐 [확정 Q13] | `draft/{L}_draft_vN.md` | 대사_guide_v2 |
| 4 conti | 확정 대사에 화면 지시를 붙여 영상 도구로 바로 만들 수 있게 한다 | 영상을 만드는 쪽이 이 conti만 보고 무엇을 언제 띄울지 되묻지 않아도 되는가? 화면과 대사가 같은 것을 두 번 말하지 않는가? | 확정 draft, outline 2차의 화면 칸 | `conti/{L}_conti_vN.md` | display_guide |
| 수정 고리 | Ji의 피드백이나 ji_edit을 다음 판에 반영하되 땜질도, Ji가 정한 것을 되돌리는 것도 없게 한다 | 다음 판이 Ji가 고친 이유까지 반영해 같은 이유로 걸릴 다른 자리도 고쳐져 있고, Ji가 정한 것은 그대로인가? | 그 판, Ji 피드백이나 ji_edit | 수정기록, 다음 판 | revision_guide → outline_guide / 대사_guide_v2 / display_guide |

---

## 3. 모든 가이드에 공통인 결정

- **step 하나의 짜임**(production_guide에 쓰는 형식): 목적, 끝났는지 묻는 판별 질문 하나, 누가, 입력, 산출물, 따르는 가이드. 판별 질문은 수단을 채웠는지가 아니라 목적이 이뤄졌는지 묻는다. 체크리스트는 각 가이드에 둔다 [확정 Q10]. 확정된 것은 이 짜임뿐이다. 목적과 판별 질문 두 줄은 가이드가 생기면 production_guide에서는 그 가이드의 절을 가리키는 한 줄이 된다 [확정 I31, §2].
- **판별 질문은 하나도 확정되지 않았다** [Ji, Q37]: 이 문서에 적힌 판별 질문 문구(step별 지도 초안, revision_guide의 논리·대사·화면 판별, outline 1차 변경 여부 판별 포함)는 전부 초안이다. 각 가이드의 판별 질문은 그 가이드 문서를 작업하면서 정한다. 흐름이 [확정]이어도 그 안의 판별 질문 문구는 확정이 아니다. 예외: step 0의 목적과 판별 질문은 Ji가 확정했다(I31, 2026-12-03. 문구는 input_guide §1).
- **Ji에게 묻는 것은 넷뿐이다**: 한국어의 실제 쓰임, Ji의 경험·원어민 감각·반박할 통념, Ji의 개념이나 용어 체계 결정, ji_intention과 근거표로도 추측이 둘로 갈리고 어느 쪽이냐에 따라 결과가 달라지는 것. 나머지는 Agent가 추측한다. edit_log의 "Ji 의도 칸"은 없앤다. 질문은 step 끝에 한 번에 묶는다 [확정 Q5].
- **셀프 검토**: outline 1차, outline 2차, 영어 대사, conti 뒤에 자리만 있다 [확정 Q2, Q31]. 체계와 세부(청자 lesson-listener의 위치와 입력, hook 같은 장치)는 정하지 않았다 [확정 Q6]. 옛 lesson-listener는 [_archive/261201_대사_프로세스_update/old_listener/](../../261201_대사_프로세스_update/old_listener/)에 있다(Ji가 2026-12-02 옮김). 셀프 검토 때 ji_intention을 읽을지도 그때 정한다. 그때까지는 CLAUDE.md §1-1 2번 기준을 따른다 [확정 Q50]. 2026-12-04 Ji: 셀프 점검 체계는 따로 기획해서 도입한다. 그 전까지는 잠정으로 산출물을 내기 전에 그 step의 가이드대로 이행됐는지 확인하고, 무엇으로 확인하는지는 각 가이드가 정한다(production_guide_v3 §3, outline은 outline_guide §8).
  - 체계를 기획할 때 볼 재료(2026-12-04 outline_guide grilling): 의도를 모르는 독자. outline의 "이해할 것" 칸만 순서대로 받아 학생으로 따라가며 걸리는 곳을 짚는 sub-agent다. 쓴 Agent는 자기 의도를 알아서 "왜 지금" 칸을 자기 순서의 정당화로 채우기 쉽다(Hangul-6 2차 v3, Round 2 - Q3 (b)). 바깥 심판. be-ambitious 스킬과 그 바탕인 Felix Rieseberg 글("How to be more ambitious")의 "자기 작업을 자기가 채점하지 않는다"(Round 5 - Q2, 스킬은 설치하지 않음).
- **판 번호** [확정 Q17, Ji 정정 포함]: 판은 Ji에게 보여 준 한 번이다. Ji가 보기 전 셀프 검토로 고친 것은 같은 판 안에서 고친다. 보여 준 판은 고치지 않고 다음 번호로 간다. 번호는 산출물마다 따로 매긴다(outline, draft, conti 각각 v1부터. outline은 1차와 2차가 한 번호를 이어 쓴다). outline도 draft처럼 `v1tov2_수정기록`을 거쳐 다음 판으로 간다. (2026-12-04 바뀜: outline은 1차와 2차가 파일 하나다. production_guide_v3 §5) outline의 다음 판은 Ji가 그 outline 판을 보고 준 피드백으로 만든다 [확정 Q24]. 예외 하나: draft ji_edit의 수정이 레슨 논리를 바꾸면 그 ji_edit이 outline 새 판의 계기가 된다 [확정 Q27, 흐름은 §4-6]. ji_edit(Ji가 직접 고치는 사본)은 draft에만 있다.
- **폴더** [확정 Q18, Q25, Q28, Q29]: 2026-12-02부터 생기는 작업물은 [02_product/02_course_creation/production/](../../../02_product/02_course_creation/production/) 아래에 레벨/레슨별 폴더 트리를 만들어 관리한다. 옛 산출물(`02_product/lessons/` 아래)과 섞지 않는다. 레벨·레슨 폴더 이름은 raw(`02_product/01_raw/01_by_level_lesson/`)와 같게 한다(예: `Level_1/1_How_Korean_works`, `02_Hangul/...`). 커리큘럼이 바뀌어 raw 폴더 이름이 바뀌면 production도 같이 바꾼다(`curriculum-update` 스킬이 맞추는 대상에 production을 넣어야 한다, §5). 레슨 폴더 안에는 산출물마다 폴더를 따로 둔다(outline, draft, conti). (2026-12-04 바뀜: outline은 1차와 2차가 파일 하나다. production_guide_v3 §5) 레슨별 input 파일은 두지 않는다. 레슨 계획은 레슨 폴더 밖, `production/` 루트의 `lesson_plan_input.md` 한 파일이다(2026-12-03 Ji가 `00_curriculum_and_index/`에서 옮김. 레슨 제작 범위 안에 두려고) [확정 I20, I32, §2]. conti는 폴더와 파일 이름 모두 영어 `conti`로 쓴다. 폴더는 그 레슨 작업을 시작할 때 만든다(2026-12-02 현재 `production/`은 없다).
  ```
  production/
  └─ Level_1/
     └─ 2_Showing_Respect/
        ├─ outline/    1-2_outline_v1.md, 1-2_outline_v1tov2_수정기록.md, 1-2_outline_v2.md ...
        ├─ draft/      1-2_draft_v1.md, 1-2_draft_v1_ji_edit.md, 1-2_draft_v1tov2_수정기록.md ...
        └─ conti/      1-2_conti_v1.md ...
  ```
- **1-2 레슨 이름** [확정 Q29]: Ji가 1-2의 레슨 제목을 "Showing Respect"로 바꿨다. vault 전체에서 바꾼다. 2026-12-02 현재는 아직 바뀌지 않았다(커리큘럼 Map V8 xlsx, raw 폴더 두 곳, `lessons/` 폴더, 파일 이름 30개, 텍스트 파일 32개에 옛 이름 "Intro to Politeness Level"). 이름 변경은 Ji가 다른 세션에서 직접 한다 [확정 Q35]. 그 전에 이 문서나 다른 문서에서 옛 이름이나 옛 경로를 보면 같은 레슨이다.
- **파일 종류** [확정 Q19, input은 I20으로 뺌]: 남김은 outline(1차와 2차, 2026-12-04부터 파일 하나), draft, ji_edit, conti, 수정기록, 셀프 검토 기록(형식 미정). approach는 없앤다. Ji의 결정은 그 결정이 바꾼 산출물에 반영되고(레슨 핵심 같은 것은 outline 1차, 문장 결정은 draft), 경위는 conversation_log에 남는다. 작성_prompt, handoff, 작성 계획은 레슨 폴더에 두지 않는다(필요하면 01_inbox).
- **근거와 참고를 가른다**(Ji가 2026-12-02 세 번 짚은 것을 하나로 묶음, 2026-12-03 glossary 재정의에 맞춤): 정의는 [glossary.md §2](<../../../02_product/02_course_creation/glossary.md#2. 작업 용어>). Ji의 판단은 무게가 두 층이다. Ji가 최종 확인한 확정 근거, 예전에 내렸고 다시 확인받지 않은 기록 근거(V8 Title·brainstorm·비고, `outline_ji`, raw 첫머리 Ji 메모 등). Ji가 지금 기준이 아니라고 정한 자료(예전 1대1 수업 기록 Amira, `Ji_draft`)와 `대사_guide_v1`을 만들 때 쓴 [제작audit_1118](../../261118_제작audit/)은 참고만 하고, 작업의 base로 삼으려면 Ji 확인을 받는다. 옛 production_guide_v2(7행)와 대사_guide_v1은 제작audit_1118을 근거로 적었는데, 이제는 그렇지 않다.
- **옛 판 문서는 참고용이다**: [production_guide_v2](../../261201_대사_프로세스_update/instructions/production_guide_v2.md), [대사_guide_v1](../../261201_대사_프로세스_update/instructions/대사_guide_v1.md), 레슨 폴더의 approach·edit_log·listener·selfcheck는 Agent가 전에 어떻게 일했는지 보는 자료이지 지시가 아니다(CLAUDE.md §4). 옛 v2에서 질문 없이 바꾸기로 한 것: approach를 큰 틀의 출처로 쓰지 않는다. examples 폴더와 selfcheck hook 두 개(draft_selfcheck.py, dialogue_selfcheck.py) 참조는 가져오지 않는다(archive로 옮겨짐). 옛 §2의 "다르면 xlsx가 정답"은 "실제 파일 우선"(CLAUDE.md §10)으로 바꾼다.

---

## 4. 가이드별

### 4-1. production_guide

- **계기**: 옛 v2의 step이 대리물이 됐다(§1). Ji가 이번 재설계에서 outline을 1차와 2차로 나누고 대사 step과 분리했다(작업 prompt 방향 1).
- **맡는 일**: 전체 지도. step마다 여섯 줄(목적과 판별 질문은 가이드가 생기면 가리키는 줄, I31), Ji 확인 자리 다섯 곳(I21), 셀프 검토 자리 네 곳, 수정 고리와 되돌아가는 화살표, 판·폴더·파일 규칙, ji_intention을 여는 때(CLAUDE.md §1-1을 가리킴)와 갱신하는 자리(수정 고리 끝, §4-6), 여러 레슨을 이어서 만드는 순서. Agent가 어떤 작업을 할 때 어떤 가이드를 어떻게 따르는지 [확정 Q22].
- **대사_guide_v2와의 경계**: production_guide는 대사 step의 자리, 입력, 산출물, Ji 확인만 쓴다. 좋은 대사의 기준과 고치는 범위는 대사_guide_v2와 revision_guide에 둔다(CLAUDE.md §5).
- **이미 정한 것**
  - golden sample 줄: "GOLDEN SAMPLE은 다른 레슨보다 먼저 만든다. 앞 레슨이 아직 확정되지 않았을 때 학생 위치를 무엇으로 잡을지는 outline_guide에서 정한다(미정)" [확정 Q9]
  - "새 세션이나 subagent가 쓴다" 규칙은 뺀다. 대신 "대사 step의 입력은 확정된 outline 2차와 가이드뿐이다. 앞선 대화 맥락은 근거가 아니다"를 둔다 [확정 Q13]
  - 옛 Step 9(수정에서 배우기)는 revision_guide로 간다 [확정 Q12]
  - 지도에는 draft 수정이 논리를 바꿀 때 outline으로 되돌아가는 화살표만 그리고, 세부는 revision_guide에 둔다 [확정 Q27]
  - ji_intention §1 항목을 outline 1차와 2차에 나누는 일은 outline_guide 세션으로 넘겼다. production_guide에는 "§1은 outline 1차와 2차, §2는 대사, §3은 모든 step"까지만 쓴다 [확정 Q33]
- **여러 레슨 순서** [확정 Q36]: production_guide에는 "학생 위치를 잡는 법은 outline_guide를 따른다. 순서는 그 결과에 맞춰 정한다(미정)"로 두고 설계를 마친다. 경위: Agent 추천(다음 레슨의 outline 1차는 앞 레슨 outline 2차 확정 뒤)에 Ji가 "앞뒤 레슨만 보게 해서는 놓치는 게 많다"고 답했다(Q32). 학생 위치를 잡는 법은 outline_guide 세션이 푼다(§4-3).
- **파일** [확정 Q38]: [02_product/02_course_creation/instructions/production_guide_v3.md](../../../02_product/02_course_creation/instructions/production_guide_v3.md). step별 목적과 판별 질문은 각 가이드에만 두고, production_guide는 그 절을 가리킨다. 가이드가 없는 step만 production_guide에 잠정 문구를 둔다 [확정 I31, 2026-12-03. Q37의 "그 문구로 맞춘다"를 대체].
- **진행**: 2026-12-02 설계 인터뷰를 끝내고 [production_guide_v3.md](../../../02_product/02_course_creation/instructions/production_guide_v3.md)를 썼다. 원문 기록은 `sofar_1201`과 `conversation_log`, 시작 지시는 [production_guide_v3_작업_prompt.md](production_guide_v3_작업_prompt.md).

### 4-2. input_guide

- **계기**: Ji(2026-12-02): 입력 단계에서 첫 단추가 꼬이면 안 되니, step 0을 따로 두고 입력 자료의 성격과 활용 방식을 본질에 맞춰 따로 정한다(Agent는 step 0을 outline 1차 입력으로 합치자고 했고 Ji가 이 안으로 바꿨다, Q16). 근거표에서 실패의 첫 단추가 입력 성격을 잘못 읽은 것인 사건: 대사-1(Ji 메모를 번역할 원문으로 읽음), 논리-3-04(Ji 메모 문장을 확정 문장으로 읽고 그대로 넣음), 논리-1(Ji가 준 요소를 그 순서대로 옮김).
- **맡는 일**: 레슨 계획을 만들고 고치는 법(§2) [확정 I28]. 처음 기획은 입력 자료마다 성격과 활용법, 레슨별 step 0 산출물이었다.
- **이미 정한 것**
  - Amira 행: "Ji가 예전 1대1 수업에서 쓴 기록이다. 지금 기준이 아니고 outdated한 내용이 많다. 학생이 실제로 헷갈려 한 지점, 쓸 만한 예시와 비유를 찾는 재료로만 쓴다. 설명 방식과 레슨 흐름은 여기서 가져오지 않는다. 다른 자료나 Ji의 결정과 다르면 그쪽을 따른다. Day 20 Script는 AI 생성이라 쓰지 않는다." [확정 Q8]
  - Curriculum Map V8의 Title, brainstorm, 비고는 Ji가 직접 기획하고 메모한 예전 판단이라 기록 근거다(glossary §2, 2026-12-03 재정의). 처음 결정(2026-12-02)은 "brainstorm은 메모라 참고만, F열이 데이터 질이 낫다"였는데 Ji의 더 나중 말과 새 정의로 바뀌었다. lesson_topic_agent 시트(F열 포함)는 Agent가 정리한 것이라 참고이고, 레슨 계획을 처음 만들 때 재료로만 쓴다.
  - 산출물: 레슨 계획 `lesson_plan_input.md`의 그 레벨 항목(§2). 레슨별 `{L}_input.md`는 두지 않는다 [확정 I20, Q23을 대체]
  - 실제 폴더와 파일이 index 엑셀보다 우선한다(CLAUDE.md §10). raw는 읽기 전용이다
- **옮겨 올 재료** [Agent 제안, Ji 미확정]: 옛 production_guide_v2 §2의 자료 표(lesson_topic_agent, 출처 index xlsx, outline_ji, raw 상단 Ji 메모, 01_Ji_draft, 03_Amira, 02_yt_md, 04_HTSK, 직전 레슨, CLEAR·4MAT)와 출처 찾는 법(`_unmapped` 안 읽음). 그 안의 대사 판단 문장(예: outline_ji 행의 "번역하지 않는다")은 대사_guide_v2 소관이다. 옛 표의 "다르면 xlsx가 정답"은 CLAUDE.md §10과 부딪히므로 가져오지 않는다.
- **확인한 사실**(2026-12-01~02): lesson_topic_agent 시트 열은 A 레슨 식별자, B·C 레벨·레슨, D 제목, E Ji brainstorm 원문, F 정리된 레슨 주제, G 영어와 다르게 작동하는 지점(Agent 제안), H 이미 배운 것(선행 레슨), I 다른 레슨으로 미룰 것, J 근거 Ref_No, K 확인 필요, L 상태. 140행 전부 F열이 채워져 있다(상태 초안 123, outline_ji 대체 12, GOLDEN SAMPLE 4, 자료 없음 1). outline_ji 대체 12행(Hangul-3, Numbers 1~4, 1-5~1-11)은 E·F가 "outline_ji.md로 대체"이고 G·H·I가 비어 있다(2026-12-03 시트 읽기 버그를 고치고 다시 셈. 전에 적은 "빈칸 12행", "G가 625"는 버그였다). outline_ji는 Level 1의 1-3, 1-5~1-11, Hangul 1~5·7, Numbers 1~4에 있다. 옛 Step 1~3의 confirm 문서는 실제로 만들어진 적이 없다.
- **그 세션에서 정할 것**
  - 입력 자료마다 근거인가 참고인가, 무엇을 찾는 데 쓰는가
  - input 자료의 형식. 정해짐: 레슨별 파일 없이 레슨 계획 md 한 파일(I20, I22). 맨 위 개요 표와 레슨 항목 두 층, 레슨 사이는 문장 링크(I29)
  - lesson_topic_agent 행이 비었거나 틀렸을 때 step 0에서 시트를 채우거나 고치는가. 정해짐: 시트는 레슨 계획의 재료로만 쓰고, 레슨 계획이 완성되면 outline Agent에게 넘기지 않는다(I24)
  - H열(이미 배운 것), I열(미룰 것)을 근거로 쓸 수 있는가. H열 작업 뒤 Ji가 내린 배치 판단(예: 1-5, 1-7의 조사 언급)은 H열에 없다(§4-3 Q32 문제와 이어짐)
- **진행**(2026-12-02): input_guide 인터뷰(I1~I16)를 시작했다가 Ji가 멈췄다. outline_guide를 먼저 쓰고 그에 맞춰 input_guide를 쓴다. input_guide는 outline의 본질의 역할과 "outline 1차에서 Ji의 수정 요청 최소화"에 맞춰야 해서다(Ji).
  - 그동안 Ji가 정한 것: input 관련 자료(lesson_topic_agent, 01_raw.md 포함)는 전부 출발점이다. 시트를 고치거나 input 자료의 형태를 새로 기획하는 것까지 열려 있다. 근거와 참고의 정의는 [glossary.md §2](<../../../02_product/02_course_creation/glossary.md#2. 작업 용어>)에 넣었다(I11). 옛 레슨 산출물과 앞선 레슨의 확정 산출물은 step 1 영역으로 잠정했다(I7, I8).
  - 위 내용 중 이후 인터뷰와 갈리는 곳: "이미 정한 것"의 E열 줄은 Ji의 더 나중 말과 갈린다. Curriculum Map의 Title과 brainstorm은 Ji가 직접 기획하고 메모한 것이라 Ji 판단의 근거가 될 수 있다(I10). "확인한 사실"의 빈칸 12행은 빈칸이 아니라 상태가 "outline_ji 대체"인 행이다(위 "확인한 사실"에서 정정함). E열 줄은 위 "이미 정한 것"에서 정리했다(2026-12-03).
  - 인터뷰 전체(질문별 배경, 각도, 의도, Ji 답, 미결인 I15 신호 사다리와 I16 각도)는 [outline_guide_작업_prompt.md](outline_guide_작업_prompt.md)의 "맥락" 절에 있다. 원문은 conversation_log 2026-12-02 17:45~19:13 항목이다.
  - 다음: `outline_guide` 세션이 가이드를 쓴 뒤 "outline Agent가 input에서 무엇을 어떤 형태로 받아야 하나"를 Ji와 인터뷰하고 기록한다(기록 위치는 그때 Ji 확인, 추천은 이 절). 그 기록에 맞춰 [input_guide_작업_prompt.md](input_guide_작업_prompt.md)를 고치고 input_guide 세션을 재개한다.
  - 기록(2026-12-02, Ji 확인): [outline_agent_필요사항.md](outline_agent_필요사항.md). input_guide 세션은 이 문서에서 출발한다.
- **진행**(2026-12-03): [input_guide_재개_prompt.md](input_guide_재개_prompt.md)로 재개해 I17~I33을 인터뷰했다. 정한 것은 §2(step 0 레벨 단위, Ji 확인 다섯 곳, 문서별 맡는 일과 읽는 Agent, 목적과 판별 질문의 자리)와 위 "그 세션에서 정할 것"에 반영했다. 질문별 원문은 conversation_log 2026-12-03 12:42부터의 항목이다.
- **한글 섹션을 채운 뒤 정리**(2026-12-04, Ji 승인. 계획: [input_guide_갱신_plan.md](input_guide_갱신_plan.md))
  - 경계: 레슨 계획 머리는 읽는 법과 고치는 모양(outline Agent와 수정 Agent가 읽음), input_guide는 만드는 법만(만드는 Agent만 읽음), step 0만의 일이 아닌 규칙은 CLAUDE.md나 그 일을 하는 가이드에 둔다. 판별 질문: 이 문장을 outline Agent나 수정 Agent가 몰라도 레슨 계획을 바르게 읽고 고칠 수 있는가?
  - 한글 섹션에서 Ji가 바로잡은 일은 공통 원인 넷으로 묶어 원칙과 판별 질문으로 넣었다. 사례마다 규칙을 더하면 같은 원인의 다른 모양을 못 막고 가이드가 사례집이 되기 때문이다(CLAUDE.md §6-1).
    1. step 0의 일 범위를 넘음(설명 방식을 Ji에게 물음, 대사 지시를 옮김, 섹션 성격에 안 맞는 연결) → input_guide §1 "하지 않는 것"
    2. Ji의 판단이 남는 모양을 좁게 봄(raw에 복사한 블록과 잘라 둔 범위, Ji가 고친 outline_ji, 끊긴 메모) → input_guide §3
    3. 출처의 말을 확인 없이 믿음(받침 발음법칙 범위) → input_guide §3
    4. Ji의 말을 좁게 읽음(며칠·몇일) → input_guide §4
  - worklog와 conversation_log는 레슨 계획 작업에서 그 레슨의 식별자, 번호, Title로 검색해 Ji의 결정을 찾는 출처가 됐다(Ji 결정 2026-12-04). 우연히 본 결정(닭이 [다기])을 규칙으로 막을 수 없어서다.
  - Ji_draft는 "outdated(지금 기준이 아님)"로 부른다(Ji 결정 2026-12-04).

### 4-3. outline_guide

- **계기**: 옛 v2에서 논리 설계는 Step 3 "집필 기준 요약" 5줄 중 "흐름 뼈대" 한 줄뿐이었다. 근거표 논리 사건 83건은 대부분 대사를 쓰는 중에 논리가 정해지거나 흔들린 자리다(That's why 전제, 지금 듣는 이유, 헷갈릴 지점 예측, 세운 논리의 일관성 등).
- **맡는 일**: outline 1차(레슨 핵심, 넣고 뺄 것, 부분의 구성과 순서)와 2차(부분마다, 문단마다 논리가 어떻게 이어지는지. 학생이 무엇을 이미 알고, 이 자리에서 무엇을 이해하고, 왜 지금 듣고, 다음으로 무엇을 넘기는지)의 기획 원칙, 산출물 형식, 체크리스트, Ji 확인 형식. 각 판은 Ji 확인을 받고 다음 step으로 간다 [확정 Q11].
- **이미 정한 것**
  - 화면도 논리의 일부다. Agent는 화면까지 "논리"에 포함된 것으로 보고 접근한다(Agent가 "화면 얘기가 끼면 논리 확인에 집중하기 어렵다"고 한 것에 대한 Ji 답). Show, don't tell은 outline 단계에서 1차로 기획하고, 대사 단계에서 2차로 최종 적용한다. outline 2차의 화면 칸은 display_guide를 따른다 [확정 Q15 A안, Q20]
  - "예문은 커리큘럼상 학생의 현재 위치로 정한다"(옛 v2 §2)는 입력이 아니라 논리 설계라 이 가이드로 온다 [Agent 제안 Q22, Ji가 Q22 답에서 따로 짚지 않음]
  - golden sample에서 앞 레슨이 미확정일 때 학생 위치를 무엇으로 잡을지 이 가이드에서 정한다 [확정 Q9]
  - ji_intention §1(논리) 항목 중 어느 것이 1차, 어느 것이 2차 몫인지 이 가이드 세션에서 정한다 [확정 Q33]
  - outline의 다음 판은 Ji가 그 판을 보고 준 피드백으로 만든다. draft에서 Ji가 논리를 바꾸면 outline 새 판으로 되돌아온다(2026-12-04부터 outline은 파일 하나) [확정 Q24, Q27, 흐름은 §4-6]
- **풀어야 할 문제: 여러 레슨에 걸친 개념의 학생 위치** [Ji, 2026-12-02, Q32]
  - 문제: 학생이 무엇을 이미 알고, 무엇이 뒤 레슨으로 미뤄졌는지는 바로 앞뒤 레슨만 봐서는 놓친다. 한 개념이 여러 레슨에 나눠 나오기 때문이다. Ji 예: topic marker는 1-1에서 처음 언급, 1-5에서 은/는 VS 이/가 언급, 1-7에서 subject marker 언급, 2-1에서 은/는 VS 이/가를 본격적으로 다룬다.
  - 제약(Ji 정정, 2026-12-02): 피해야 할 것은 이 레슨 개념과 관련 없는 레슨까지 포함해 다른 모든 레슨의 outline을 읽어 가며 이 개념이 어디서 언급됐는지 찾게 하는 것이다. 토큰을 과하게 쓰고 시간이 불필요하게 많이 든다. 예: 2-1(은/는 & 이/가)을 작업할 때 verb conjugation을 다루는 1-9, 1-10은 읽을 필요가 없다. 관련 있는 레슨(위 예의 1-1, 1-5, 1-7)은 읽어야 한다. 앞뒤 레슨만 보는 것도, 전부 읽는 것도 답이 아니고, 관련 있는 레슨만 골라 읽는 것이 목적이다.
  - 이 세션이 정할 것: outline 1차·2차를 짤 때 이 레슨 개념이 어느 레슨에서 언급됐는지(무엇을 이미 들었나, 어떤 말로), 뒤 레슨에 무엇이 예고·약속됐는지를, 관련 없는 레슨은 열지 않고 찾는 방법. 그 결과를 언제 누가 갱신하는지. production_guide의 여러 레슨 순서는 이 방법에 맞춰 정한다(§4-1).
  - 확인한 사실: lesson_topic_agent 시트의 H열(이미 배운 것), I열(미룰 것)이 이 일을 일부 하려던 칸이다(Agent가 만든 초안). 2-1 H열은 1-2·1-13(honorific), Hangul-4(받침)만 적고 1-5, 1-7의 조사 언급은 없다. 1-5와 1-7에서 조사를 언급하기로 Ji가 판단한 것이 H열 작업 뒤라서다(Ji, 2026-12-02). 즉 H·I열은 그 뒤에 Ji가 내린 레슨 배치 판단을 담지 못하고 낡을 수 있다. 1-5와 1-7은 H·I열이 비어 있다.
  - 잠정 기준(Ji 2026-12-04, 한글 작업용): 앞 레슨에 Ji가 확인한 산출물이 아직 없으면, 그 레슨의 레슨 계획(개요 표의 레슨 핵심, 레슨 항목)과 `outline_ji`로 학생 위치를 잡는다. `outline_ji`가 없는 레슨이 대부분이라, 다른 섹션에서도 쓸 학생 위치 기준이 따로 필요하다(Ji). 2026-12-04 grilling에서 잠정으로 정했다(Round 2 - Q2): 개요 표의 레슨 핵심과 레슨 사이 행으로 관련 레슨을 고르고, 상태 칸의 확인된 산출물(없으면 레슨 계획 항목과 `outline_ji`)을 읽고, 언급·예고·미룸이 생기면 레슨 사이 행 갱신안을 낸다. 내용은 [outline_guide.md §5](<../../261214_셀프지속개선_옛가이드/outline_guide.md#5. 1차 하는 법>) 2).
- **풀어야 할 문제: 레슨 계획의 용어와 결정을 대사 Agent에게 넘기기**(Ji, 2026-12-03 한글 섹션 레슨 계획 세션)
  - 문제: 용어와 표기 결정(예: 자음 세 종류는 Plain, tense, aspirated, romanization은 Level 1부터 쓰지 않는다)은 대사와 화면에서 쓰인다. 그런데 대사 Agent는 레슨 계획을 읽지 않고 확정된 outline 2차와 가이드만 읽는다(production_guide_v3 §2 step 3). outline이 이 결정을 담아 넘기지 않으면 대사 단계에서 끊긴다.
  - Ji 결정: outline Agent가 레슨 계획(레슨 항목과 코스 공통 표)의 용어와 결정을 outline 2차에 담아 대사 Agent에게 잘 넘기게 한다.
  - 이 세션에서 정할 것: outline 2차의 어느 칸에 어떤 모양으로 담는지, 화면에 쓰일 표기(romanization 등)를 display_guide 쪽과 어떻게 나누는지.
- **재료** [Agent 제안, Ji 미확정]: production_guide 인터뷰 Q3에서 Agent가 낸 안. Ji가 "전부 아직 미정"이라고 했다. 1차는 레슨 핵심 한 줄, 넣을 것과 뺄 것(뺀 것은 어느 레슨으로), 부분 순서와 각 부분이 맡는 일 한 줄. 2차는 문단마다 네 칸(이미 아는 것, 여기서 이해할 것, 왜 지금, 다음으로 넘기는 것)과 핵심 예문, 문장으로 쓰지 않음(문장형 outline은 대사 step에서 줄마다 번역하는 실패, 대사-1을 부른다). 둘 다 한국어. (언어는 그 뒤 Ji가 정했다: 1차는 한국어 서술, 2차는 시험 중. §4-5 "outline의 언어와 대사 퀄리티")
- **그 세션에서 정할 것**: 1차·2차 기획 원칙과 판별 질문, 산출물 형식, 체크리스트, Ji 확인 형식, ji_intention §1 항목 배분, 여러 레슨에 걸친 개념의 학생 위치 찾는 법, golden sample의 학생 위치, 레슨 계획의 용어와 결정을 대사 Agent에게 넘기는 법. 레슨 계획과 지금 outline_ji가 어긋나면 outline Agent가 보고하는 법(2026-12-04, input_guide 갱신 계획에서 넘김). 수강생 공통 전제(outline_agent_필요사항 §3-3)와 "Hangul은 생초보자용" 같은 결정을 둘 자리(Ji 결정 2026-12-04: 이 세션이 정한다). 진행 상황(잠정으로 정한 것과 남은 것)은 [outline_guide.md §9](<../../261214_셀프지속개선_옛가이드/outline_guide.md#9. 아직 정하지 않은 것>).
- **근거**: [ji_intention.md §1](<../../../02_product/02_course_creation/instructions/05_self-improve/ji_intention.md#1. 논리 흐름 (outline)>), 근거표 §1. **참고**: 대사_guide_v1 §0(구성부터 세우는 순서), §4(문장·문단·레슨 전체의 흐름).
- **진행**(2026-12-04, [outline_guide_재개_prompt.md](outline_guide_재개_prompt.md)로 재개, O22~O27)
  - 일하는 법: 한글 섹션 outline을 `production/`의 정식 판으로 만들면서 outline_guide를 쓴다. 실제 작업에서 나온 것으로 input_guide 등 영향 받는 가이드도 갱신한다(Ji). 레슨 순서는 Hangul-6(outline_ji 없음) 먼저, 다음 Hangul-1(outline_ji에 흐름 전체), 둘이 통하면 Hangul-5.
  - 1차와 2차의 경계(잠정, 작업하며 develop): 1차는 레슨 전체에 걸리는 결정(레슨 핵심, 넣고 뺄 것과 뺀 것의 행선지, 학생 위치의 판단거리, 부분 목록·순서·부분마다 맡는 일), 2차는 한 부분 안에서 끝나는 결정(문단 순서와 네 칸, 헷갈릴 지점을 다루는 자리, 핵심 예문, 화면). 판별 질문: 이 결정이 바뀌면 다른 부분도 다시 짜야 하는가?
  - 수강생 공통 전제는 레슨 계획의 코스 공통 표에 둔다. 가이드 파일은 `instructions/outline_guide.md`.
- **grilling**(2026-12-04, [outline_guide_grilling_prompt.md](outline_guide_grilling_prompt.md), Round 0~6, 원문은 `conversation_log` 2026-12-04 17:30부터): Hangul-6 outline 1차 v8·2차 v4를 확정한 뒤 Ji와 grilling해서 [outline_guide.md](../../261214_셀프지속개선_옛가이드/outline_guide.md)를 초안으로 다시 썼다. 정한 것은 outline_guide에 있고 여기에 옮겨 적지 않는다. 경위만 남긴다.
  - 1차와 2차는 step과 Ji 확인은 따로, 파일은 하나로 바꿨다(Round 2 - Q1). 위 "1차와 2차의 경계"의 판별 질문은 "이 결정이 논리 줄이나 넣고 뺄 것을 바꾸는가?"로 바뀌었다. 이유: Hangul-6에서 2차 피드백 세 번이 매번 1차를 같이 바꿔 같은 결정을 두 파일에 적었고, 2차 §0이 1차 뺄 것을 옮겨 적었다.
  - 흐름은 원칙으로 규정하지 않는다(Round 6 - Q1). Agent가 논리 줄을 두세 안 짜서 학생으로 따라가 보고 고른다. 거친 안: 부분 사이의 "다리"를 찾는 원칙(Round 4, 다리가 없는 자리에서 억지로 잇는다), "학생의 물음이 순서를 정한다"는 원칙(Round 5, 선생이 먼저 줄 것을 놓치고 곁가지로 샌다).
  - 대사_guide_v1에서 outline으로 가져온 것과 대사에 남긴 것: Round 1 - Q2, Round 5 - Q3. 대사 몫은 §4-5 재료.

### 4-4. display_guide [확정 Q20]

- **계기**: Ji(2026-12-02): 화면 기획은 outline 2차 세부 논리 구성 단계에서 같이 맡긴다(Q15 A안). 화면도 레슨 논리 흐름의 범주다. 그래서 conti의 화면 지시와 outline 단계의 화면 기획(Show, don't tell)을 한 문서에서 다룬다.
- **근거 사건**: 화면이 할 일을 대사로 말한 사건 4건(논리-6-02, 03, 08, 17). 넷 다 "알 수 있었나: 부분(화면 계획은 Ji가 알고 있었음)"이다. 대사를 쓸 때 화면 계획이 Agent 손에 없었다.
- **만들기로 한 이유**(없이 가는 안과 비교해 Ji가 고름): 없이 가면 Show, don't tell은 outline_guide와 대사_guide에, BEAT 규칙은 production_guide에 흩어져 원칙이 바뀔 때마다 세 곳을 봐야 하고, production_guide가 지도에서 벗어나며, 스킬과 우리 기준이 부딪힐 때 정리할 곳이 없다(옛 판은 "부딪히면 아래 규칙" 한 줄이라 어디가 부딪히는지 Agent가 매번 판단했다). 만들면 outline 2차의 화면 기획과 conti의 BEAT가 같은 원칙 한 곳에서 나오고, 화면으로 실제로 무엇을 보여 줄 수 있는지 이 문서가 맡아 만들 수 없는 화면을 기획하지 않게 된다. 비용은 문서 하나와 세션 하나, 그리고 outline_guide와의 경계 관리다.
- **맡는 일**
  - outline 2차의 화면 기획: 문단이 학생에게 이해시킬 것 중 무엇을 화면이 맡고 어떻게 보여 주는지
  - 화면이 실제로 보여 줄 수 있는 것: 도구는 [course_tech_stack.md](../../../02_product/02_course_creation/course_tech_stack.md)(HeyGen 강사 영상, Remotion 또는 HeyFrames 모션 그래픽, Replicate), 레슨 폴더의 mp4 클립
  - Show, don't tell 원칙 본문, 이유, 예시
  - conti의 화면 지시 형식: 옛 production_guide_v2 §3의 콘티 형식과 BEAT 규칙(BEAT 하나 = 대사 한 덩어리 = 화면 한 상태, 타이밍을 대사 단어에 묶기, 번호 매기기, 화면 텍스트, 소주제 제목 BEAT 등)
  - technical-video-script 스킬을 어디까지 쓰는지
  - Ji가 화면 지시를 고쳤을 때의 판별(화면이 맡는 일이 바뀌었나, 보여 주는 방식만 바뀌었나). 수정 흐름 자체는 revision_guide(§4-6, 확정 Q34)
- **나누는 시점** [Q15 A안의 내용]: outline 2차에서는 문단마다 화면이 맡을 것과 대사가 맡을 것까지 정한다. BEAT 문구, 타이밍, 형식은 대사 확정 뒤 conti에서 쓴다. BEAT 타이밍은 대사 단어에 묶여 대사 없이는 정할 수 없고, 대사가 바뀔 때마다 BEAT를 다 고치게 되기 때문이다. outline 2차가 무거워지지 않게 화면 쪽을 문단마다 "화면이 맡을 것" 한 칸으로 제한하자는 것은 Agent 추천이었다 [Agent 제안, Ji 미확정].
- **outline_guide·대사_guide와의 경계**: outline_guide는 "이 문단이 학생에게 무엇을 이해시키나"를 정하고, outline 2차의 화면 칸은 display_guide를 따른다. 대사_guide는 Show, don't tell의 2차 최종 적용(outline 2차에서 화면이 맡기로 한 것을 대사로 다시 말하지 않는다)만 판별 질문 하나와 display_guide 포인터로 둔다. 원칙 본문은 display_guide 한 곳에 둔다(CLAUDE.md §5).
- **technical-video-script 스킬 활용 방안** [Agent 제안, Q20에서 Ji가 반영하라고 함]
  - 스킬 파일은 고치지 않는다. 외부 스킬(MIT, 버전 관리됨, 개발자 screencast용)이라 업데이트되면 수정이 덮인다. display_guide가 스킬의 어느 부분을 쓰고, 어느 부분을 우리 기준으로 덮고, 어느 부분은 쓰지 않는지 적는다.
  - 쓸 것: beat 형식(화면, 화면 변화, 대사를 칸으로 나눔), motion design beat 규칙(화면 글자는 라벨이나 짧은 말로, 대사로 그대로 읽지 않음, 상태가 상태로 바뀌는 애니메이션), Failure modes의 "Narration restates the on-screen text → 한 채널만 남긴다", 대본 검토의 이탈 원인 중 density drop(화면이 이미 보여 준 것을 대사가 반복), 소주제 단위로 나누기와 분량 계산.
  - 우리 기준으로 덮을 것: "소리만 들어도 이해돼야 한다"(Pass threshold 3 "audio-only read still teaches the thing", "Write the narration so it stands alone", W3C integrated description). 스킬과 Ji는 내용 없이 화면만 가리키는 말(deictic, 예: "Now look at this one." 논리-6-03)을 빼는 데는 같다. 고치는 방향이 반대다. 스킬은 화면 정보를 대사에 써 넣고, Ji는 학생이 화면을 본다고 가정해 화면이 맡은 것을 대사로 다시 말하지 않는다.
  - 쓰지 않을 것: Interview 13문항, Video shapes, Code on screen, Starting state, companion repository, Audience context(B2B 등), KPIs, Opening beat의 30초 규칙(레슨 구성은 outline_guide 소관), Narration language 절과 humanizer pass(대사는 대사_guide 소관. "짧은 평서문" 규칙은 대학 교양 강의 수준의 대사 기준과 부딪힐 수 있다).
- **확인한 사실**: 옛 판들이 화면 지시를 대사 뒤로 둔 이유는 "대사 전체를 먼저 이어서 쓴다. 구간별로 조각 집필하면 문단 사이 연결이 끊기기 때문이다"였다([1-4_approach.md](../../261205_lessons정리/Level_1/4_Short_response/before_대사_guide_v1/11-14/1-4_approach.md) 88행 등, sofar_1201 §2). 1-1 v7 FINAL에는 BEAT가 없다.
- **그 세션에서 정할 것**: Show, don't tell 원칙과 판별 질문, outline 2차 화면 칸의 형식, conti 형식과 BEAT 규칙, 스킬의 쓸 것/덮을 것/안 쓸 것 확정, 화면 수정의 판별.
- **참고**: 옛 production_guide_v2 §3(콘티 형식, BEAT 규칙). 제작audit_1118의 작업이전선행필요 5번(스킬 수정 계획)은 옛 계획이라 참고만 한다.

### 4-5. 대사_guide_v2

- **계기**: 대사 기준의 정본이다(CLAUDE.md §1-1). 지금 파일은 비어 있다. 이 가이드 세션의 재료는 이 절에만 있다(2026-12-02 대사_guide_v2.md에서 지금 결정과 맞는 것만 옮김).
- **맡는 일**: outline이 확정된 뒤 영어 대사를 쓰는 기준. 좋은 대사란 무엇인가, 의도 추측 방법, 고치는 단위.
- **이미 정한 것**
  - 대사 step의 입력은 확정된 outline 2차와 가이드뿐이다. 앞선 대화 맥락은 근거가 아니다 [확정 Q13]. 쓴 Agent가 자기 글을 의도한 뜻으로 듣는 문제는 셀프 점검 체계 몫이다(대사-1-05: 같은 날 다른 세션의 Agent가 같은 번역 실수를 되풀이해서 "새 세션이 쓴다" 규칙을 뺐다)
  - Show, don't tell 2차 최종 적용은 대사 단계에서 한다. 원칙 본문은 display_guide에 있고 여기는 판별 질문 하나와 포인터만 둔다 [확정 Q15, Q20]
  - 패턴(추상과 구체, 간결과 자세)은 규칙으로 만들지 않는다. core principle과 판별 질문 하나로만 다룬다(Ji, 2026-12-01, 아래 재료 2)
  - 대사 step의 판별 질문은 이 가이드 세션에서 정한다 [Ji, Q37]. §2 지도의 문구는 Agent 초안이다
- **옮겨 올 재료**: 옛 production_guide_v2 §2 자료 표 안의 대사 판단 문장(예: outline_ji 행의 "번역하지 않는다")은 input_guide가 아니라 이 가이드로 온다 [Agent 제안 Q1, Ji가 이의 없음].
- **재료 1. 의도 추측 방법 초안** (2026-12-01 CLAUDE.md §6-2 초안에서 옮김. 그대로 쓸지 대사에 맞게 다시 쓸지는 이 세션에서 정한다)
  - 목적: Ji가 일일이 설명하지 않아도 그 대사로 Ji가 무엇을, 왜, 어떻게 가르치려는지 추측한다. Ji의 입력은 최소로, 정확도는 최대로 하되 넘겨짚지 않는다.
  - 추측의 근거: 확정된 outline 2차(Q13), Ji가 확정한 결정(ji_edit 포함, CLAUDE.md §4 문서 순서), vault가 적어 둔 목적(대사_guide 본질, 브랜드면 01_brand), ji_intention(여는 때는 CLAUDE.md §1-1 2번). Agent의 취향, "보통은 이렇게 한다"는 일반론, CLAUDE.md §4의 참고용 자료는 근거가 아니다.
  - 묻는 때: production_guide_v3 §3의 넷뿐이다. 초안의 판별 질문("근거로 설명되는 의도가 둘 이상이고, 어느 쪽이냐에 따라 결과물이 달라지는가?")은 그 넷째에 들어갔다.
- **재료 2. Ji 답변: 추상과 구체, 줄이기, Ji가 쓴 질문과 구조 표시** (2026-12-01 ji_intention 설계 세션)
  - 나온 곳: Agent가 1-1·1-2 근거 자료에서 대사_guide v1과 부딪히거나 v1에 없어 보이는 것 넷을 보고했다. 1) v1 §2 "학생에게 질문하지 않는다"와 Ji가 1-2 v9 ji_edit에 쓴 질문 문장("Why do I have to *respect* this cashier at the convenience store?", "they're still your friend, right?") 2) 같은 ji_edit의 구조 표시("My answer to that is, A.", "That's the FIRST reason why...") 3) Ji가 추상적 설명이나 비유를 구체적인 장면·성질로 바꾼 직접 수정 5건(예: "almost as if you're setting up an invisible wall" → "a little cold and emotionally distant", robot이 될 수 있다는 주장 → job interview 장면) 4) Agent가 지나치게 줄였다는 Ji 지적 2건(1-1 v4→v5).
  - 1·2: Ji가 영어 원어민이 아닌 자리에서 잠정적으로 넣은 대사다. Ji는 웬만해서는 질문하기 싫다. Agent가 Ji의 core message를 이해해서, 질문 형태가 아닌 더 좋은 영어 대사로 표현할 방법이 있으면 그렇게 고쳐 주기를 원한다. 질문 금지 규칙을 고칠 문제가 아니라 Ji가 쓴 대사를 검토하는 기준의 문제이고, 그 기준은 CLAUDE.md §4 문서 순서 2와 revision_guide(§4-6 재료)가 다룬다.
  - 3·4: 패턴을 규칙으로 만들지 않는다. 만들려는 것은 core principle이다. 추상과 구체는 case by case다(추상 정의를 먼저 던지고 구체를 붙이는 게 좋을 때, 추상으로밖에 설명 못 할 때, 구체만으로 충분히 명료할 때가 있다). "지나치게 줄이기"도 기준이 모호하다. concise하게 설명할 것과 자세하게 설명할 것이 있다. 다룬다면 그 자리에서 무엇으로 고르는지 정하는 core principle과 판별 질문 하나로만 다룬다.
  - 근거 위치: 1·2 [1-2_draft_v9_to_ji_03_수정기록.md](../../../02_product/02_course_creation/production/Level_1/2_Showing_Respect/수정기록/1-2_draft_v9_to_ji_03_수정기록.md) 17·18·20·38행. 3 같은 폴더 `1-2_v8/1-2_v7tov8_edit_log.md` 15·21행, `1-2_v10/1-2_v9tov10_edit_log.md` 40행. 4 [1-1_draft_v5_ji_03.md](../../261205_lessons정리/Level_1/1_How_Korean_works/before_대사_guide_v1/_edit/01_ji/1-1_draft_v5_ji_03.md) 8·153행.
- **맥락: outline의 언어와 대사 퀄리티**(2026-12-04 outline_guide 세션, Ji 결정. 대사 세션이 시험 결과를 보고 다시 다룬다)
  - 경위: 12-02에 outline은 뼈대 한국어, 내용(학생이 이해할 것, 흐름, 논리, 설명 용어)은 영어 서술로 정했다. 이유는 "최종 대사가 영어라 영어로도 논리가 서야 한다"였다. 12-04 Hangul-6 outline 1차를 영어 서술로 써 보니 Ji는 논리 검토가 한국어가 더 편하다고 했다. 관건은 outline을 한국어로 쓸 때와 영어로 쓸 때 대사 퀄리티가 어떻게 다른가였다(Ji).
  - 따진 것
    - 대사 Agent가 읽는 것은 확정된 outline 2차와 가이드뿐이다(production_guide_v3 §2). 1차의 언어는 대사에 직접 닿지 않고, Ji의 검토와 2차를 쓰는 Agent에게만 닿는다.
    - outline을 대사와 따로 두는 첫째 이유가 "Ji가 영어 표현에 시선을 뺏기지 않고 논리만 본다"였다. 영어 서술은 이 이유를 약하게 한다.
    - 한국어 outline의 위험: Ji의 한국어 내용을 줄마다 영어로 옮긴 번역투(대사-1, 예: "30-year-old company president"). 영어 outline의 위험: outline 문장을 그대로 가져와 글말 영어가 되는 것(대사-2, 예: "the degree to which"). 두 언어 다 원인은 대사 Agent가 outline 문장을 대사의 재료 문장으로 쓰는 것이다. 이것은 언어보다 "outline은 문장이 아니라 학생이 이해할 것을 서술한다"가 막는다.
    - 영어 단어 자체가 주장을 담는 표현(예: "exactly when", 논리-2. "politeness level"과 "respect level", "elevate", 논리-7)은 outline에서 영어로 정해 두지 않으면 대사를 쓰다가 논리가 즉흥으로 정해진다.
    - 대사 퀄리티 차이는 비교할 대사가 없어 추측할 수 없다. 시험으로 본다.
  - Ji 결정
    - outline 1차는 한국어 서술로 쓴다(Hangul-1부터. Hangul-6 1차는 영어 그대로).
    - 용어는 실제 레슨에서 쓸 영어 용어로 쓴다(예: 자음 → consonant, 모음 → vowel, 겹받침 → compound 받침). 받침, 존댓말, 반말은 한국어 그대로다(outline_agent_필요사항 §2). 영어 단어가 논리를 담는 표현도 영어로 쓴다.
    - outline 2차의 언어는 Hangul-6 2차를 한국어 서술 + 영어 용어(위와 같은 용어 규칙)로 써서 시험한다. 그 2차로 쓴 대사의 퀄리티를 보고 정한다.
  - 대사 세션이 이어받을 것: Hangul-6 시험 결과, 한국어 서술 outline에서 번역투를 막는 판별 질문이 대사_guide에 필요한지.
- **재료: 대사_guide_v1에서 대사 몫으로 남은 것**(2026-12-04 outline_guide grilling Round 1 - Q2, Round 5 - Q3, Ji 결정)
  - 대사 몫: v1 §2(Ji가 학생 한 명에게 하는 말, 질문·제안·명령을 서술로 바꿔 보기), §3(말로 자연스러운 영어), §6(용어), §1-2의 영어 원어민 대필자 설정과 크로스 체크, §4의 문장과 문장 사이 흐름과 연결어 예 1·2, §1 본질 끝 구절(연결어, 한정어, 동사 하나가 문장에 더하는 관계, 범위, 전제).
  - outline으로 간 것(대사_guide_v2에 다시 쓰지 않는다): §1 본질 문단, §1-1 브랜드, §1-2의 college professor·코스 디자이너·pedagogy 전문가 설정, §4의 문단·레슨 단위 흐름, §5 첫 항목, §7 CLEAR·4MAT(요소 순서 자유), §9 학생으로 듣기(outline_guide §1, §2, §8).
  - outline이 넘기는 것: 문단 사이 관계는 outline 2차의 "앞과의 관계" 칸(답, 이유, 결과, 대비, 예시, 덧붙임, 새 물음 + 처음 하는 말인지 다시 짚는지)에 있다. 대사 Agent는 이 칸을 보고 연결어를 고른다(outline_guide §6). 대사_guide_v2는 이 칸을 읽는 법을 정한다.
- **근거**: `ji_intention` §2(영어 대사). **참고**: `대사_guide_v1` §1 본질, §8, §9([_archive/261201_대사_프로세스_update/instructions/대사_guide_v1.md](../../261201_대사_프로세스_update/instructions/대사_guide_v1.md)).
- **그 세션에서 정할 것**: core principle과 판별 질문, 의도 추측 방법, 고치는 단위("정밀하게 고친다"의 새 정의, 작업 prompt §3-1).

### 4-6. revision_guide

- **계기**: 옛 판 실패가 가장 많이 몰린 곳이 수정 단계다(방식-1-03: "이유 빈칸은 하나씩 묻는다"로 Ji 몫 빈칸 43개, 방식-2: 짚은 것만 고치는 땜질, 방식-3: Ji가 둔 문장을 Agent가 고치거나 재검토를 요청한 Ji 문장을 그대로 둠). 수정은 outline에도 대사에도 걸쳐 있어 한쪽 가이드에 넣으면 다른 쪽이 빈다.
- **맡는 일** [확정 Q12, Ji의 Q4 답]: 이미 Ji에게 낸 산출물(outline, 대사, conti)에 Ji의 수정이나 피드백이 들어왔을 때. 1) 수정된 내용의 판별 기준과 수정 작업의 정확한 절차·원칙, 2) 논리 영역이면 outline_guide를 따르게 함, 3) 영어 대사 영역이면 대사_guide를 따르게 함. 화면 영역이면 display_guide(판별과 흐름은 아래, 확정 Q34). 끝에 근거표 갱신 제안(옛 Step 9, ji_intention.md §4 방식. Agent가 제안하고 Ji가 "응"하면 넣는다). 좋은 논리와 좋은 대사의 판단 기준은 담지 않는다(각 가이드 소관). 셀프 검토에서 나온 수정까지 다룰지는 셀프 점검 체계를 정할 때 정한다.
- **이미 정한 것**
  - 수정을 논리와 대사로 가른다(Ji의 Q4 답). 판별 질문 문구는 초안이고 이 세션에서 정한다 [Ji, Q37]. 초안: 고친 이유가 주장, 순서, 연결이 틀려서인가(논리), 뜻은 맞는데 원어민이 그 자리에서 할 말이 아니라서인가(대사)?(ji_intention §0)
  - outline, draft 모두 수정기록을 거쳐 다음 판으로 간다. (2026-12-04 바뀜: outline은 1차와 2차가 파일 하나다. production_guide_v3 §5) outline의 다음 판은 Ji가 그 outline 판을 보고 준 피드백으로 만든다. ji_edit은 draft에만 있다 [확정 Q17, Q24]
  - edit_log "Ji 의도 칸"은 없앤다 [확정 Q5]
  - Ji가 피드백을 목록 파일로 주는 방식(1-2 v8 "수정제안")은 여기서 Ji 검수 형식으로 다룬다 [확정 Q19]
- **draft ji_edit의 수정이 레슨 논리에 영향을 줄 때** [확정 Q27, 안의 판별 질문 문구는 초안(Q37)]
  - 왜: 대사 step의 입력은 확정된 outline 2차뿐이다(Q13). draft에서 바뀐 논리가 outline에 들어가지 않으면 다음 수정이나 셀프 검토가 옛 논리를 기준으로 돌아, Ji가 새로 짠 논리를 Agent가 옛 논리로 되돌릴 수 있다(아래 근거의 문제 1: 1-1 v5에서 Agent가 v3 문장을 되살림). 그래서 outline 2차를 논리의 정본으로 계속 맞춰 둔다.
  - 흐름
    1. 판별 질문으로 ji_edit 수정을 논리와 대사로 나눈다.
    2. 논리 수정이 있으면 Agent가 그 논리를 outline 새 판에 옮긴다. 수정기록의 계기는 "draft vN ji_edit"로 적는다. Q24 규칙의 유일한 예외다(ji_edit 자체가 Ji의 피드백이다).
    3. 같은 자리에서 Agent가 영향 범위를 찾는다. 바뀐 논리와 부딪히는 다른 문단과 부분, 빠진 정보가 다른 부분에서 필요한지. Ji 논리 자체에 허점이 보이면 고치지 않고 짚어서 묻는다.
    4. outline 1차가 바뀌는지로 길을 가른다. 판별 질문 초안(문구는 이 세션에서 정함, Q37): "이 수정 때문에 outline 1차(레슨 핵심, 넣고 뺄 것, 부분 구성)가 바뀌는가?"
       - 아니오(영향이 2차 안에서 끝남): outline 새 판과 draft 새 판을 같이 낸다. Ji 확인은 한 번이다. 보고 맨 위에 outline이 어떻게 바뀌었는지, Agent가 다른 자리를 어디 고쳤는지 묶어 둔다.
       - 예(레슨 뼈대가 바뀜): outline 새 판(위층과 그에 맞춘 아래층)부터 Ji 확인을 받고 draft로 간다. (2026-12-04 바뀜: outline은 1차와 2차가 파일 하나다. production_guide_v3 §5) 뼈대가 바뀌었는데 대사를 먼저 쓰면 그 대사는 버려질 수 있다.
    5. 영어만 고친 수정은 바로 대사_guide로 간다.
  - 예시(Ji가 지정): 1-2 v9 `ji_edit`의 Politeness level 섹션([1-2_draft_v9_to_ji_03_수정기록.md](../../../02_product/02_course_creation/production/Level_1/2_Showing_Respect/수정기록/1-2_draft_v9_to_ji_03_수정기록.md) 1~19행). Ji가 파트 4의 문단 흐름을 "단순한 정의 → 사람들이 어렵게 받아들이는 이유 → 오해 두 개(respect 키워드, placing above) → 그러니 그냥 공손함의 정도"로 다시 짰고, High 쓰임 문장과 중간 레벨 문장을 뺐다. 영향이 파트 5 첫머리 연결과 파트 7의 "cashier" 참조로 번졌다. 같은 ji_edit 안에 영어만 고친 수정(#1, #2, #17, #18 등)이 섞여 있었다. 부분 목록은 그대로라 "아니오" 쪽이다.
- **Ji가 화면 지시를 고쳤을 때** [확정 Q34, 판별 질문 문구는 초안(Q37)]: 판별을 논리, 대사, 화면 셋으로 나눈다. 화면 수정은 화면이 맡는 일이 바뀌었는지, 보여 주는 방식만 바뀌었는지로 가른다. 판별 질문 초안: "화면이 맡는 일(무엇을 화면이 보여 주고 무엇을 대사가 말하나)이 바뀌었나, 보여 주는 방식(배치, 타이밍, 화면 글자, 효과)만 바뀌었나?"
  - 방식만 바뀜: display_guide를 따라 conti 다음 판을 만든다.
  - 맡는 일이 바뀜: 화면 역할은 논리다(Q15). Q27처럼 outline 새 판의 화면 칸을 맞추고, 대사 영향을 본다. 화면이 새로 맡은 것을 대사가 다시 말하면 줄이고, 화면에서 빠진 것을 대사가 맡아야 하면 대사를 고친다(대사_guide). draft 새 판과 conti 새 판을 같이 내고 Ji 확인은 한 번이다. outline 1차까지 바뀌면 outline 새 판부터 Ji 확인을 받는다.
  - outline 2차 단계에서 화면 칸에 준 Ji 피드백은 다른 outline 피드백과 같다(Q24).
- **재료: Hangul-6 outline 1차에서 실제로 해 본 것**(2026-12-04, Ji 승인. 결정이 아니라 재료)
  - 수정기록 모양: Ji 피드백마다 "바뀐 곳"과 "그 수정 때문에 함께 바뀐 곳"을 표로 쓰고, 결과 확인(input_guide §1)과 레슨 계획에 미치는 영향을 붙였다. 결과 확인은 outline Agent가 수정기록 안에서 했다(`production/02_Hangul/6_Spacing_Special_Rules_띄어쓰기_사이시옷/outline1/`의 수정기록들).
  - "제작 중 Ji의 판단이 다른 레슨으로 넘어감"의 첫 실례: v1 피드백으로 Hangul-6이 조사 가·에를 소개하기로 해서, outline Agent가 보고하고 Ji가 "응"한 뒤 레슨 계획에 Hangul-6 레슨 사이 행(영향: 1-1)과 1-1 확인 필요 행을 넣었다. 같은 날 v3 피드백에서 Ji가 조사를 언급하지 않기로 바꿔(1-1에서 처음 다룸) 두 행을 뺐다(Ji 응 2026-12-04). 제작 중 결정은 바로 다시 바뀔 수 있어서, 다른 레슨에 남긴 행을 거두는 길도 같이 필요하다.
  - conti는 ji_edit이 없으므로(Q17) Ji가 conti를 어떤 형식으로 고치는지(목록, 직접 고친 사본)는 이 세션에서 정한다.
- **재료** [Agent 제안 Q4, Ji 미확정. Ji는 방향이 좋다고 했고 세부는 이 세션 몫]: CLAUDE.md §4는 "ji_edit 사본과 그 안의 Ji 메모"를 대사_guide_v2보다 위에 두는데 Ji는 자기 영어도 검토받기를 원한다(작업 prompt 방향 2). 풀이 안: Ji의 결정은 내용과 논리이고 영어 표현은 잠정이다. 논리 수정은 Ji의 논리를 결정으로 보고 outline 2차에 반영, 그 때문에 깨지는 다른 자리는 Agent가 고치고(확장 반영, 11-27~28), Ji 논리 자체의 허점은 짚어 묻는다(이 부분은 Q27로 확정). 대사 수정은 core message를 지키고 더 나은 원어민 영어가 있으면 고친 뒤 무엇을 왜 바꿨는지 알린다. Ji가 잠정으로 넣은 질문 문장, "A, B", "FIRST reason" 같은 구조 표시도 대사 수정으로 다룬다. Ji가 본 판에서 손대지 않은 문장은 그대로 두고, 대사_guide로 분명히 걸리는 곳만 고쳐 보고 맨 위에 따로 묶는다(11-23의 "걸리면 Ji에게 확인" 결정을 11-27 결정과 방식-1에 맞춰 갱신하는 것).
- **재료: 피드백을 규칙으로 만들지 않는다**(대사_guide_v1 §8, 2026-12-04 outline_guide grilling Round 1 - Q2에서 이 가이드 재료로 정함): Ji의 수정은 그 문장, 그 자리에서 내린 판단이다. 언제나 맞는 규칙으로 일반화하면 Agent가 규칙을 지키느라 학생을 보지 못한다. 반영할 때는 그 이유가 어느 원칙에서 나왔는지 보고, 같은 원칙이 걸리는 다른 자리도 그 원칙으로 판단하되 Ji의 표현을 복사하지 않는다. outline_guide §0이 같은 방향으로 쓴다.
- **그 세션에서 정할 것**: 판별 기준과 절차·원칙 본문, Ji가 둔 문장과 Ji가 손대지 않은 문장 다루는 법, 수정기록 형식(바뀐 문장을 전부 적을지 포함), Ji 검수 형식(수정제안 목록, conti 수정 형식 포함), Q34 화면 수정 흐름의 본문, 근거표 갱신 제안 방식. 아래 "레슨 계획에 미치는 영향"도 이 세션에서 정한다.
- **레슨 계획에 미치는 영향**(2026-12-03 input_guide 세션에서 드러남, 결정 전)
  - 문제: 레슨 계획(`production/lesson_plan_input.md`)은 어느 outline Agent가 읽어도 그 시점까지 Ji가 내린 판단을 다 담고 있어야 한다. 그런데 레슨을 만드는 도중 Ji의 수정이 레슨 계획을 낡게 만들 수 있고, 그 수정을 다루는 Agent는 input_guide를 읽지 않는다. input_guide 초안은 수정 고리 끝에 "갱신안을 낸다"고 적었지만, 그 일을 하는 Agent가 읽는 문서(production_guide_v3, revision_guide)에는 아직 그 일이 없다. Ji는 갱신 규칙을 쓰기 전에 "무엇을 고치면 어디에 영향이 가는지"를 경우별로 먼저 따져야 한다고 짚었다.
  - 경우(Agent 초안, Ji 검토 전)

    | 바뀐 것 | 영향 받는 곳 | 그 일을 하는 Agent가 읽는 문서 |
    |---|---|---|
    | 레벨 확인에서 Ji가 고침 | 그 레벨 항목, 링크로 이어진 다른 레슨 항목 | input_guide |
    | 레슨 N 제작 중 Ji의 판단이 다른 레슨 M으로 무엇을 넘기거나 가져옴 | 레슨 계획의 M 항목과 N 항목의 레슨 사이. M에 Ji가 확인한 산출물이 이미 있으면 M의 산출물도(다른 레슨 폴더라 보고) | revision_guide |
    | 레슨 N의 핵심이 바뀜(outline 1차 수정) | 개요 표의 N 레슨 핵심(다른 outline Agent가 관련 레슨을 찾는 데 씀) | revision_guide |
    | 레슨 N이 Ji 확인을 받음 | N 상태 칸 | production_guide_v3 §3 |
    | 제작 중 순서나 Title 문제가 드러남 | V8과 개요 표(보고, curriculum-update) | revision_guide |
    | 커리큘럼 변경 | 개요 표, 항목 제목, 레슨 번호로 쓴 링크 전부(번호가 바뀌면 링크가 다른 레슨을 가리킨다) | curriculum-update 스킬 |
    | Ji가 확인 뒤 출처(outline_ji, raw)를 고침 | 그 출처를 인용한 레슨 계획 행. 처음 보는 쪽은 outline_ji를 반드시 읽는 outline Agent다(예: Hangul-7 끝 문장을 Ji가 지워 Numbers-1 연결이 사라짐, 2026-12-03) | outline_guide(어긋남 보고), 고치는 일은 revision_guide |
    | outline 1차 결과 확인에서 "레슨 계획을 만들 때 놓친 판단"이 나옴 | 그 항목, step 0 방식 점검 | revision_guide가 확인, 고치는 법은 input_guide |
    | 레슨 계획 형식이 바뀜(Level 1 세션) | 레슨 계획 머리, input_guide, outline_guide의 읽는 법 | Level 1 세션 |
  - 이 세션에서 정할 것: 수정 고리 끝에 위 경우를 어떻게 가려 갱신안을 낼지, outline 1차 결과 확인을 누가 언제 하는지. 고치는 모양(행의 구분, Ji 확인이 필요한 변경, 양쪽 링크)은 레슨 계획 머리를 따른다.
  - 지금까지의 경위와 잠정 결정(2026-12-03, Ji가 잠정 OK)
    - input_guide 초안은 처음에 §6 "갱신"에 갱신이 생기는 때 넷(레벨 확인, 수정 고리 끝, 레슨마다의 Ji 확인 표시, 커리큘럼 변경)과 쓰는 법을 모았다. 레슨 계획의 모든 규칙을 한 곳에 두려는 생각이었다.
    - Ji가 두 번 짚었다. 첫째, Ji 확인 표시를 누가 하고 어느 문서가 시키는지 물었다. 그 일을 하는 레슨 작업 Agent는 input_guide를 읽지 않아서, 그 일은 production_guide_v3 §3으로 옮겼다. 둘째, 갱신 규칙을 쓰기 전에 무엇을 고치면 어디에 영향이 가는지 경우부터 따지고, §6이 필요한지부터 다시 보라고 했다.
    - 경우를 따지니(위 표) 갱신하는 Agent는 대부분 input_guide를 읽지 않고, 누가 고치든 레슨 계획 파일은 연다. 그래서 잠정으로 이렇게 나눴다. 언제 고치나는 그 일을 하는 Agent가 읽는 문서(위 표의 셋째 열), 어떻게 쓰나는 레슨 계획 머리의 "고칠 때", input_guide §6은 이 둘을 가리키기만 한다. production_guide_v3 §4에 수정 고리 끝에 레슨 계획 영향을 본다는 한 줄을 잠정으로 넣었다.
    - Ji: revision_guide는 레슨 계획, outline, 대사, conti까지 모든 수정에 관한 지침을 다룬다. 그래서 위 나눔은 잠정이고, revision_guide 세션이 모든 수정의 체계 안에서 다시 정한다. 그때 input_guide §6, 레슨 계획 머리 "고칠 때", production_guide_v3 §4의 그 줄을 함께 맞춘다.
- **다른 섹션 결정이 이미 확인된 섹션이나 산출물에 영향을 줄 때**(2026-12-03 한글 섹션 레슨 계획 세션에서 드러남, Ji 잠정 OK, 이 세션에서 다시 논의)
  - 배경: 한 섹션 계획에서 내린 결정이 다른 섹션 레슨에 영향을 주면, 그 레슨에 대한 확정은 그 섹션을 계획하는 Agent가 나중에 Ji와 확인해서 한다(Ji 결정). 지금 섹션은 놓치지 않게 확인 요청만 남긴다(input_guide §4, 레슨 계획의 코스 공통 표 "확인 상태").
  - 문제: 영향 받는 섹션이 이미 Ji 확인을 받았으면 나중에 확인해 줄 Agent가 없다. 그 레슨의 산출물(outline 등)까지 Ji 확인을 받았으면 레슨 계획만 고쳐서는 산출물에 닿지 않는다.
  - 잠정으로 정한 것(input_guide §4): 이미 확인된 섹션은 지금 섹션 레벨 확인 때 그 섹션 확정 행의 갱신안으로 Ji에게 같이 묻는다. 산출물까지 확인된 레슨은 상태 칸에 "재검토 필요(이유)"를 적고 Ji에게 보고한다.
  - 이 세션에서 정할 것: 재검토 필요가 붙은 레슨의 산출물을 어떤 수정 고리로 다시 열지, 위 경우 표("레슨 계획에 미치는 영향")와 어떻게 합칠지.
- **근거: Ji가 둔 문장과 Ji가 직접 고친 문장** (2026-12-01 ji_intention 설계 세션, 대사_guide_v2.md에서 옮김). Ji 판단: Ji가 직접 수정한 부분도 Agent가 검토하는 것이 맞다. 그 기준을 제대로 잡아 주지 못했다.
  - 문제 1. Ji가 마음에 들어 둔 문장을 다음 판에서 Agent가 고친다. 1-1 v4→v5: "our example"을 "one example"로 바꾸고 Ji가 둔 문단을 대폭 줄임, Ji 메모 "agent가 멋대로"([1-1_draft_v5_ji_03.md](../../261205_lessons정리/Level_1/1_How_Korean_works/before_대사_guide_v1/_edit/01_ji/1-1_draft_v5_ji_03.md) 8·21·153행). 1-1 v5: v4에서 고친 문장을 v3 판에서 되살림, Ji 메모 "왜 굳이 v3버전에서 가져와서 수정했는지?"(같은 파일 229행). 1-2 v1(11-23): Ji가 고치라고 하지 않은 문장을 바꿨고 Ji가 되돌리게 함([1-2_v1_agent_approach.md](../../261205_lessons정리/Level_1/2_Showing_Respect/1-2_v1/1-2_v1_agent_approach.md) 510·511행).
  - 문제 2. Ji의 직접 수정에는 논리를 다시 짠 것과 영어만 고친 것이 섞여 있고, Agent가 볼 것이 다르다. 논리를 다시 짠 수정: Ji가 놓쳤을 만한 논리의 허점과 바뀐 논리가 다른 자리와 부딪히는 곳(1-2 v1 politeness 정의 구간 Ji 재작성 11-24, 위 approach 325·326행. 1-2 v9 politeness level 구간 Ji 재작성 11-30, `1-2_v10/1-2_v9tov10_edit_log.md` 14~25행). 영어만 고친 수정: 원어민 귀에 자연스러운지, Ji의 core message를 더 잘 담는 영어가 있는지(같은 edit_log 28·29·44행 등). Ji가 잠정으로 넣은 질문 문장과 구조 표시도 여기에 든다(§4-5 재료 2).
- **근거(그 밖)**: ji_intention §3(작업 방식). 실제 예: 11-28 Ji가 "문장 어색하게 들려서 내가 바꿨어. 재검토해줘"라고 표시했는데 Agent가 v9에서 Ji 문장을 그대로 두었다(근거표 대사-2-20).

---

## 5. 가이드를 다 쓰면 함께 손볼 것 (지금은 고치지 않음)

- CLAUDE.md: 2026-12-02 반영함. 옛 §1-1(대사)·§1-2(ji_intention 여는 때)·§1-3(요청 범위)을 §1-1 "레슨 제작" 하나로 합쳤다(기준 문서 읽기, 의도 추측과 ji_intention·근거표 여는 때, 요청 범위, 산출물의 대상). Hard Stop 5를 의도가 드러나게 다시 썼다. §4 라우팅 행과 우선순위. 제작audit_1118은 참고용 목록에 넣지 않는다(Ji가 필요할 때만 따로 지시). 나머지 가이드를 다 쓰면 §4 라우팅 표에 각 가이드 행을 넣는다.
- ji_intention.md 각 항목의 "원칙 위치" 연결(Ji 승인).
- [코스 제작 지도](../../../02_product/02_course_creation/02_course_creation.md): 가이드 목록과 상태는 2026-12-02 반영함. 새 작업물 위치 `production/` 안내는 남았다. 가이드를 쓸 때마다 그 지도의 상태 칸을 고친다.
- `curriculum-update` 스킬이 폴더 이름을 맞추는 대상에 `production/`을 넣는다 [Q28에서 나옴].
- 1-2 레슨 이름을 vault 전체에서 "Showing Respect"로 바꾸는 작업 [확정 Q29]. Ji가 다른 세션에서 직접 한다 [확정 Q35]. 바뀌면 이 문서 §4-6의 1-2 경로도 고친다.
