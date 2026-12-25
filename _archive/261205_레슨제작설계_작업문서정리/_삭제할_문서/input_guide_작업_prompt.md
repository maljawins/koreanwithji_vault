# input_guide 작성 세션 시작 prompt

> **상태(2026-12-02): 보류. outline_guide 뒤에 재개한다.**
> - I1~I16까지 인터뷰하고 Ji가 멈췄다. Ji: outline_guide를 먼저 쓰고 그에 맞춰 input_guide를 쓰는 것이 맞는 순서다. input_guide는 outline의 "본질의 역할"과 "outline 1차에서 Ji의 수정 요청 최소화"에 맞춰야 하기 때문이다.
> - outline_guide 세션이 끝에 "outline Agent가 input에서 무엇을 어떤 형태로 받아야 하나"를 Ji와 인터뷰하고 기록한다. 그 기록에 맞춰 이 prompt를 Ji 확인을 받고 고친 뒤 재개한다. 그 전에는 이 prompt로 세션을 시작하지 않는다.
> - 그 기록(2026-12-02, Ji 확인): [outline_agent_필요사항.md](outline_agent_필요사항.md). 재개 전에 이 prompt를 이 문서에 맞춰 고친다(Ji 확인).
> - 지금까지의 인터뷰(질문별 배경, 각도, 의도, Ji 답, 미결인 I15·I16)는 [outline_guide_작업_prompt.md](outline_guide_작업_prompt.md)의 "맥락" 절에 있다. 진행 상황은 context 문서 §4-2 "진행".
> - 아래 본문은 보류 전 그대로다. 인터뷰에서 바뀐 것이 있으니 재개 때 맞춘다(예: input 관련 자료는 전부 출발점이고, 근거·참고 정의는 glossary §2에 있다).

## 이 세션의 일
레슨 제작 step 0(입력)의 가이드 `input_guide`를 Ji와 grilling 인터뷰로 설계하고 쓴다.

## 왜 이 가이드가 따로 있나
- step 0의 목적: 이 레슨에 쓸 자료와 자료마다의 성격(근거인가 참고인가)을 정해, outline을 짜는 Agent가 잘못된 첫 단추 위에 서지 않게 한다.
- 옛 판 실패는 입력의 성격을 잘못 읽은 데서 시작한 경우가 많았다.
  - Ji 메모를 번역할 원문으로 읽음(ji_intention 대사-1)
  - 메모 문장을 확정 문장으로 넣음(논리-3-04)
  - Ji가 준 요소를 받은 순서 그대로 옮김(논리-1)
- 가이드는 경우를 나열하지 않는다. 목적(core principle)과, 목적이 이뤄졌는지 묻는 판별 질문으로 쓴다.

## 먼저 읽을 것 (이 순서)
1. [가이드문서_작업_context.md](가이드문서_작업_context.md)
   - §1~§3을 읽는다.
   - §4-2를 읽는다. §4-2의 "그 세션에서 정할 것"이 이 세션의 할 일 목록이다.
2. `production_guide_v3.md`의 §0(가이드 표), §2 step 0, §5(판, 폴더, 파일).
3. `ji_intention.md`는 §0과 위의 세 항목(대사-1, 논리-1, 논리-3)만 읽는다.
   - 근거표는 행이 더 필요할 때만 Ji 승인을 받고, 그 항목 절만 연다.

필요할 때만 열 것:
- 옛 `production_guide_v2` §2 자료 표(참고용, [_archive/261201_대사_프로세스_update/instructions/](../../261201_대사_프로세스_update/instructions/))
- `02_product/01_raw/01_raw.md`와 raw 레슨 폴더의 실제 파일
- Curriculum Map V8의 lesson_topic_agent 시트(읽을 때는 [draft_tools.py](../../../02_product/02_course_creation/instructions/01_input/draft_tools.py)의 `_sheet_rows`)

열지 않을 것: 근거표 전체, 옛 레슨의 approach와 edit_log, conversation_log의 옛 항목. 다 Ji가 열라고 할 때만 연다.

## 이미 정해진 것 (다시 묻지 않는다)
- context §3의 [확정] 항목과 §4-2의 "이미 정한 것".
- 판별 질문은 하나도 확정되지 않았다. step 0 판별 질문은 이 세션에서 정한다. production_guide와 context에 있는 초안에 묶이지 않는다.
- step 0에는 Ji 확인 자리가 없다. `{L}_input.md`는 outline 1차를 낼 때 함께 보인다.
- 가이드가 다 완성되기 전에는 레슨 작업을 하지 않는다. 이 세션에서 `production/` 폴더나 실제 레슨의 input 파일을 만들지 않는다. 사실을 확인하려고 레슨 자료를 읽는 것은 된다.

## 일하는 법
- 이 세션은 레슨 제작이 아니라 가이드 문서 작업이다. 그래서 CLAUDE.md §1-1의 예외가 적용되지 않는다. 의도 추측도, 레슨 폴더 안에서 승인 없이 고치는 것도 안 된다.
  - Ji의 의도는 추측하지 않고 묻는다(§6-2).
  - 파일을 만들거나 고칠 때는 Ji 확인을 받는다(Hard Stop 1, 5).
- 질문은 grilling 스킬로 한다. 라운드로 묶고, 번호와 추천 답을 붙인다. 번호는 I1부터 쓴다(production_guide 인터뷰의 Q번호와 섞이지 않게).
- 사실은 Agent가 직접 확인해서 질문에 붙인다. Ji에게 사실을 묻지 않는다.
  - 예: 자료 종류별 실제 파일 유무, lesson_topic_agent 빈칸 행
- 대사 판단 문장(예: outline_ji 행의 "번역하지 않는다")은 input_guide에 넣지 않는다. 대사_guide 소관이니 context §4-5로 넘길 것으로 보고만 한다.
- 매 답변을 conversation_log에 기록한다(hook marker 포함).

## 끝나는 조건
1. §4-2 "그 세션에서 정할 것" 네 가지가 Ji의 결정으로 정해졌다.
   - 입력 자료마다 근거인가 참고인가, 무엇을 찾는 데 쓰는가
   - `{L}_input.md` 형식
   - lesson_topic_agent 행이 비었거나 틀렸을 때의 처리
   - H열, I열을 근거로 쓸 수 있는가
2. input_guide 파일을 썼다. 위치와 파일명은 Ji에게 확인받는다. 추천은 [input_guide.md](../../../02_product/02_course_creation/instructions/01_input/input_guide.md).
3. 함께 손볼 곳을 보고하고, Ji 승인을 받아 고쳤다.
   - production_guide_v3: 가이드 표의 input_guide 상태와 링크, step 0 여섯 줄의 판별 질문
   - `02_course_creation.md`: 레슨 제작 가이드 표의 상태와 링크
   - context 문서 §4-2: 가이드로 대체(context 머리말 "각 가이드 세션을 시작할 때" 4번)
   - ji_intention의 관련 항목: "원칙 위치" 연결
   - outline_guide 세션으로 넘길 것: H열, I열 문제는 §4-3 Q32 문제와 이어진다
4. Ji에게 끝을 보고할 때는 맨 앞에 이 가이드의 의도가 결과의 어디서 이뤄졌는지 쓴다. 경로, 수치, dash 점검은 그 아래에 둔다(CLAUDE.md §6-4).
