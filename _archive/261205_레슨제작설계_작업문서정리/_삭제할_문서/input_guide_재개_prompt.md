# input_guide 세션 재개 prompt

## 이 세션의 일
멈췄던 `input_guide` 세션을 다시 연다. [outline_agent_필요사항.md](outline_agent_필요사항.md)에서 출발해 레슨 제작 step 0(입력)의 input 자료를 Ji와 grilling 인터뷰로 기획하고, 그 결과로 `input_guide`를 쓴다.

## 왜 멈췄고 왜 다시 여나
- 2026-12-02 input_guide 세션(I1~I16)을 Ji가 멈췄다. input을 처음 쓰는 곳이 outline이라서, outline_guide에서 outline Agent에게 무엇이 필요한지를 먼저 정하고 그에 맞춰 input을 짜야 하기 때문이다(Ji).
- outline_guide 세션이 그 결과를 outline_agent_필요사항.md로 정리했고 Ji가 확인했다. 이 세션은 그 문서에 맞춰 input을 기획한다.
- 순서(Ji): outline_agent_필요사항.md → 이 세션(input 자료 기획, input_guide 작성) → outline_guide 세션으로 돌아가 그 input으로 outline을 짜는 법을 기획한다.
- 처음 세션을 열 때 쓴 [input_guide_작업_prompt.md](input_guide_작업_prompt.md)는 보류 전 기록이다. 이 prompt가 그것을 대신한다.

## 이 세션의 목표
outline_agent_필요사항.md §0의 목표를 그대로 쓴다: outline 1차에서 Ji가 고치는 것은 Ji가 그 자리에서 새로 내리는 판단뿐이다. input 자료의 판별 질문: outline 1차에서 Ji가 고친 것마다 "이 판단이 input에 이미 있었나?" 있었는데 outline이 놓쳤다면, input이 그 판단을 찾기 어려운 형태였는지부터 본다.

## 먼저 읽을 것 (이 순서)
1. [outline_agent_필요사항.md](outline_agent_필요사항.md) 전체. §6(이 문서에 오기까지)부터 읽는다. 이 세션의 출발점이고, 할 일은 §4 "열린 질문"이다.
2. [가이드문서_작업_context.md](가이드문서_작업_context.md)
   - §1~§3. 모든 가이드에 공통인 이유와 결정이다. [확정]은 다시 묻지 않는다.
   - §4-2(input_guide). "진행" 항목까지 읽는다. "이미 정한 것"의 E열 줄과 "확인한 사실"의 빈칸 12행은 이후 인터뷰와 갈린다고 거기 적혀 있다.
3. [02_product/02_course_creation/glossary.md §2](<../../../02_product/02_course_creation/glossary.md#2. 작업 용어>)의 "근거", "참고" 행. 근거인지는 자료 하나가 아니라 자료의 부분마다, 그 부분으로 내리려는 결정마다 정한다.
4. [02_product/02_course_creation/instructions/production_guide_v3.md](../../../02_product/02_course_creation/instructions/production_guide_v3.md)의 §0(가이드 표), §2 step 0·step 1, §3(Ji 확인과 묻는 넷), §5(판, 폴더, 파일).
5. [outline_guide_작업_prompt.md](outline_guide_작업_prompt.md)의 "맥락" 절. I1~I16의 질문별 배경, 각도, 의도, Ji 답과 확인한 사실이다. I15(신호 사다리)와 I16(각도)은 미결이고 재료로만 쓴다.
6. [ji_intention.md](../../../02_product/02_course_creation/instructions/05_self-improve/ji_intention.md)는 §0과 대사-1, 논리-1, 논리-3만 읽는다. Ji 입력 비용을 다룰 때는 방식-1도 읽는다.

필요할 때만 열 것:
- `02_product/01_raw/01_raw.md`, raw 레슨 폴더의 실제 파일, `02_product/lessons/`의 outline_ji
- Curriculum Map V8의 `Curriculum Map_V8`, `lesson_topic_agent` 시트(읽을 때는 [draft_tools.py](../../../02_product/02_course_creation/instructions/01_input/draft_tools.py)의 `_sheet_rows`)
- 옛 `production_guide_v2` §2 자료 표(참고용, [_archive/261201_대사_프로세스_update/instructions/](../../261201_대사_프로세스_update/instructions/))

열지 않을 것: 근거표 전체(필요하면 Ji 승인을 받고 그 항목 절만), 옛 레슨의 approach와 edit_log, conversation_log의 옛 항목. 다 Ji가 열라고 할 때만 연다.

## 이미 정해진 것 (다시 묻지 않는다)
- outline_agent_필요사항.md의 §1 본질, §2 역할 표, §3-2·§3-3, §5 "정한 것". 판단 지침(넣고 뺄 것, 헷갈릴 지점)은 outline_guide에 둔다.
- 지금 있는 input 자료(lesson_topic_agent, 01_raw.md 포함)는 전부 출발점이다. 커리큘럼 맵을 고치거나 outline Agent만을 위한 새 자료를 만드는 것까지 열려 있다(Ji).
- 옛 레슨 산출물과 앞선 레슨의 확정 산출물은 step 1 영역으로 잠정했다(I7, I8).
- step 0에는 Ji 확인 자리가 없다. `{L}_input.md`는 outline 1차를 낼 때 함께 보인다(Q23).
- 가이드가 다 완성되기 전에는 레슨 작업을 하지 않는다. `production/` 아래에 실제 레슨 파일을 만들지 않는다. 사실 확인으로 자료를 읽는 것은 된다.
- 판별 질문은 하나도 확정되지 않았다. step 0 판별 질문은 이 세션에서 정한다.

## Ji가 두 번 접은 접근 (같은 실수를 하지 않는다)
- 아직 없는 산출물을 전제한 안: input 세션의 "역방향"(outline 수정 기록에서 거꾸로 짜기), outline_guide 세션의 "개념 지도"(개념마다 어느 레슨에서 무엇을 어떤 말로 다뤘는지). 완성된 레슨은 1-1 FINAL 하나뿐이다. 안을 내기 전에, 지금 있는 Ji의 계획 자료(V8 Title·brainstorm·비고, outline_ji, raw "Ji 메모", golden sample Ji draft, 1-1 FINAL)만으로 돌아가는지, 아니면 이 세션이 새로 만들 자료로 돌아가는지 먼저 확인한다.
- 있는 자료를 그대로 분류하는 안(I1~I6): Ji는 "있는 것을 근거/참고로 나누기"가 아니라 "outline Agent에게 무엇이 어떤 식으로 있으면 좋겠나"로 가기를 원했다.

## 이 세션에서 정할 것
1. outline_agent_필요사항.md §4의 열린 질문
   - 1번: 레슨마다 레슨 핵심과 Ji의 의도를 명시하는 자료의 형태와 Ji 입력 비용(레슨 약 200개)
   - 2번: 앞뒤 레슨 전부의 계획 내용(개념 수준)의 형태, 위치, 갱신(O14)
   - 3번: outline_guide의 판단 지침이 input 자료에 요구할 것. 지침은 아직 없으니 이 세션에서는 열어 두는 자리만 정한다
2. context §4-2 "그 세션에서 정할 것" 네 가지. 이 목록은 outline_agent_필요사항.md보다 먼저 쓴 것이다. 위 1과 겹치거나 이미 바뀐 것(예: H·I열은 §3-2가 맡음)은 Ji에게 확인하고 정리한다.
3. step 0의 목적과 판별 질문, `{L}_input.md`의 형식.

## 일하는 법
- 이 세션은 레슨 제작이 아니라 가이드 문서 작업이다. CLAUDE.md §1-1의 예외가 적용되지 않는다.
  - Ji의 의도는 추측하지 않고 묻는다(§6-2).
  - 파일을 만들거나 고칠 때는 Ji 확인을 받는다(Hard Stop 1, 5).
- 질문은 grilling 스킬로 한다. 라운드로 묶고, 번호와 추천 답을 붙인다. 이모지는 쓰지 않는다. 번호는 I17부터 잇는다(production_guide의 Q, outline_guide의 O와 섞이지 않게).
- 질문마다 어느 각도에서 왜 묻는지 한두 줄로 밝힌다.
- 사실은 Agent가 직접 확인해서 질문에 붙인다. Ji에게 사실을 묻지 않는다. Ji만 아는 사실은 한 줄로 묻는다.
- outline 쪽 결정(1차·2차 경계, 판단 지침, 옛 산출물의 쓰임)은 이 세션에서 정하지 않는다. 걸리면 outline_guide 세션으로 넘길 것으로 적어 둔다.
- 대사 판단 문장은 input_guide에 넣지 않는다. 대사_guide 소관이니 context §4-5로 넘길 것으로 보고만 한다.
- 매 답변을 conversation_log에 기록한다(hook marker 포함).

## 끝나는 조건
1. 위 "이 세션에서 정할 것"이 Ji의 결정으로 정해졌다.
2. input_guide 파일을 썼다. 위치와 파일명은 Ji에게 확인받는다. 추천은 [input_guide.md](../../../02_product/02_course_creation/instructions/01_input/input_guide.md). 커리큘럼 맵 수정이나 새 input 자료 제작이 정해졌으면, 그 작업을 이 세션에서 할지 따로 할지 Ji에게 묻는다.
3. 함께 손볼 곳을 보고하고, Ji 승인을 받아 고쳤다.
   - production_guide_v3: 가이드 표의 input_guide 상태와 링크, step 0 여섯 줄(목적, 판별 질문)
   - `02_course_creation.md`: 레슨 제작 가이드 표의 상태와 링크
   - context 문서 §4-2: 가이드로 대체(context 머리말 4번)
   - outline_agent_필요사항.md: input_guide로 대체된 부분 표시
   - ji_intention의 관련 항목: "원칙 위치" 연결
   - outline_guide 세션으로 넘길 것 목록. outline_guide_작업_prompt를 재개용으로 고칠지 Ji에게 묻는다
4. 정확도 비교 분석(lesson_topic_agent F~K열과 Ji의 실제 의도 맞대기, O15)은 input 자료가 1차로 정해진 뒤 할지 Ji에게 묻는다.
5. Ji에게 끝을 보고할 때는 맨 앞에 이 가이드의 의도가 결과의 어디서 이뤄졌는지 쓴다. 경로, 수치, dash 점검은 그 아래에 둔다(CLAUDE.md §6-4).
