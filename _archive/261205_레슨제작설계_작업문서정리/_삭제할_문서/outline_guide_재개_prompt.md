# outline_guide 작성 세션 재개 prompt (한글 섹션을 재료로)

작성: 2026-12-04. 맥락 절("input 자료(레슨 계획)는 어떻게 만들었나")은 2026-12-03 한글 섹션 레슨 계획 세션이 썼고, 나머지는 2026-12-04 다른 세션이 Ji의 요청으로 채웠다. 같은 날 outline_agent_필요사항.md와 함께 최신 결정에 맞췄다.
대상: outline_guide(레슨 제작 step 1 outline 1차, step 2 outline 2차의 가이드)를 쓰는 세션의 Agent.

**시작 조건**: [input_guide_갱신_plan.md](input_guide_갱신_plan.md)을 실행한 뒤에 시작한다. 아래 맥락 절은 그 계획이 고친 뒤의 input_guide와 레슨 계획 머리를 전제로 쓰였다. 시작할 때 input_guide 상태 줄에 "2026-12-04 검토 반영"이 있는지 본다. 없으면 시작하지 않고 Ji에게 알린다.

## 이 세션의 일

outline_guide를 Ji와 grilling 인터뷰로 설계하고 쓴다. 이미 Ji 확인을 받은 한글 섹션(Hangul-1~7)의 레슨 계획과 outline_ji를 재료로 쓴다. 가이드 초안을 한글 레슨에 대어 보며 시험하고, 시험에서 걸린 곳으로 가이드를 고친다.

## 지금까지

1. **outline_guide 세션 1차**(2026-12-02, O1~O21): outline의 본질, Ji와 outline Agent의 역할, 쓰는 언어 등을 정했다. 그리고 "outline Agent가 input에서 무엇을 받아야 하나"를 Ji와 정리해 [outline_agent_필요사항.md](outline_agent_필요사항.md)로 넘겼다(Ji 확인). 경계(1차와 2차), 옛 산출물의 쓰임, 비교 분석은 보류했다(필요사항 §5).
2. **`input_guide` 세션**(2026-12-03): 필요사항으로 input을 기획했다. 레슨별 input 파일 대신 레벨(섹션)마다 레슨 계획 하나를 만들고 Ji가 레벨 묶음으로 확인한다(step 0). `input_guide` 초안과 레슨 계획 형식 초안을 썼다. 결정과 이유는 [가이드문서_작업_context.md §2](<가이드문서_작업_context.md#2. 가이드 체계와 제작 흐름>), [§4-2](<가이드문서_작업_context.md#4-2. input_guide>)에 있다.
3. **한글 섹션 레슨 계획 세션**(2026-12-03): 레슨 계획을 처음 실제로 채웠고, Ji 레벨 확인을 받았다. 아래 맥락 절.
4. **input_guide 갱신 계획**(2026-12-04): 한글 세션에서 Ji가 바로잡은 일을 공통 원인 넷으로 묶어 input_guide와 레슨 계획 머리에 반영한다. 이 세션 시작 전에 실행된다.

---

## input 자료(레슨 계획)는 어떻게 만들었나

작성: 2026-12-03, 한글 섹션 레슨 계획 세션(Agent)이 Ji의 요청으로 썼다. 2026-12-04에 지금 파일과 맞춰 네 곳을 고쳤다(코스 공통 표 행, Ji_draft를 부르는 말, input_guide 인용, 할 일은 아래 "이 세션에서 정할 것"으로). 이 절은 맥락만 담는다.

**무엇인가**
- outline Agent가 레슨 내용에 관해 받는 input은 레슨 계획 [02_product/02_course_creation/production/lesson_plan_input.md](../../../02_product/02_course_creation/production/lesson_plan_input.md) 하나다(production_guide_v3 §0 "읽는 것"). 출처는 레슨 계획이 가리키고, 필요할 때 연다.
- 칸, 구분, 짜임의 정의는 그 파일 머리에 있다. 만드는 법은 [input_guide.md](../../../02_product/02_course_creation/instructions/01_input/input_guide.md)(초안)다. 레슨 계획을 읽는 법은 outline_guide가 정한다(production_guide_v3 §0 가이드 표).
- 형식은 아직 확정이 아니다. 섹션을 채우면서 Ji와 검토해 고친다. outline_guide를 쓰다가 레슨 계획에서 받기 어려운 것이 보이면 형식을 고칠 일로 Ji에게 올린다.

**왜 만들었나**
- 레슨 제작의 목표는 outline 1차에서 Ji가 고치는 것이 Ji가 그 자리에서 새로 내리는 판단뿐이게 하는 것이다.
- Ji의 판단은 여러 곳(Curriculum Map V8, outline_ji, raw 첫머리 Ji 메모 등)에 흩어져 있었고, 지난 작업에서 Agent가 그것을 놓쳤다. 그래서 레벨(섹션)마다 그 섹션을 제작하기 전에 Ji의 판단을 레슨 계획 하나에 모으고 Ji 확인을 받는다(step 0).

**한글 섹션을 어떻게 채웠나**(2026-12-03, Ji 레벨 확인 2026-12-03)
- 출처: V8의 Title·brainstorm·비고, `02_product/lessons/02_Hangul/`의 outline_ji(Hangul-6은 없음), raw 첫머리 Ji 메모, Ji가 raw에 따로 복사해 온 블록. Agent가 만든 lesson_topic_agent 시트, Ji_draft(Ji가 예전에 쓴 초안. 지금 기준이 아니라 참고, glossary §2), raw 본문은 참고로만 썼다.
- 레슨마다 표 하나: 칸 넷(꼭 이해시킬 것, 다루는 것, 레슨 사이, 자료 지정), 한 행에 판단 하나, 행마다 구분과 출처. 표 아래 자료 메모(outline_ji가 있으면 "반드시 읽는다")와 상태.
- 레벨 확인에서 Ji가 행을 고치고 지운 뒤 전부 확정 근거가 됐다. 예외 하나: Hangul-5의 Amplifier·Nasal·ㅎ 받침 분류 행은 Ji가 참고로 두었다.
- 여러 레슨에 걸리는 결정은 코스 개요 표 아래 "코스 공통" 표에 있다. 지금 4행이다.
  - romanization을 쓰는 범위: Hangul과 Numbers는 쓰고 Level 1부터 안 쓴다.
  - 표준 romanization 대신 Ji 표기를 쓴다.
  - Hangul 레슨은 한국어를 처음 시작하는 생초보자를 위한 것이다.
  - 자음 세 종류는 Plain, tense, aspirated로 부른다.
- raw 재편성: 국립국어원 「한글 맞춤법 표준어 해설 규정」에서 레슨마다 해당 조항만 발췌해 Hangul-2~6의 raw `06_ext_sources/`에 넣었다(표준 발음법, Hangul-6은 한글 맞춤법의 띄어쓰기·사이시옷 표기도). 매핑 정본은 [02_product/02_course_creation/00_curriculum_and_index/06_ext_sources_index.xlsx](../../../02_product/02_course_creation/00_curriculum_and_index/06_ext_sources_index.xlsx)다.

**outline 단계로 넘어온 것**
- outline_ji는 Ji가 쓴 레슨의 큰 틀이다. outline Agent는 큰 틀을 outline_ji로 잡고 상세 논리를 한번 손본 뒤 대사로 넘긴다(Ji, 2026-12-03). Ji가 원한 흐름과 꼭 넣을 것·피할 것은 outline_ji에 있고 레슨 계획으로 옮기지 않았다.
- 레슨 계획은 설명 방식, 흐름, 넣고 뺄 것을 정하지 않는다. outline이 정한다(input_guide §1 "하지 않는 것"). 예: 사이시옷을 무엇에 빗대어 설명할지는 레슨 계획에서 묻지 않았다. 레슨 계획에는 Ji의 판단 "사이시옷은 소유격과 다른 개념이다"만 있다. 다만 Ji가 이미 정한 설명 방식(하라는 것이든 하지 말라는 것이든)은 레슨 계획에 옮겨져 있다.
- 대사 Agent는 레슨 계획을 읽지 않고 확정된 outline 2차만 읽는다. 그래서 outline Agent가 레슨 계획의 용어와 결정(코스 공통 표 포함)을 outline 2차에 담아 넘긴다(Ji 결정). 담는 모양은 이 세션이 정한다([가이드문서_작업_context.md §4-3](<가이드문서_작업_context.md#4-3. outline_guide>)).
- outline_ji는 Ji가 계속 고치는 문서다. 예: Hangul-7 끝 문장을 Ji가 지워 Numbers-1 연결이 사라졌고, Closure는 "outline agent가 기획한다"로 비워 두었다. 그래서 레슨 계획과 지금 outline_ji가 어긋날 수 있다.
- 레슨마다 다른 점(시험 재료로 쓸 때)
  - Hangul-1~4: outline_ji에 레슨 흐름 전체가 있다.
  - Hangul-5: outline_ji는 틀과 자료 지정만 있다. 가르칠 규칙의 종류는 표준 발음법 발췌가 기준이고, 설명 방식은 raw(Ji_draft, YouTube, Amira)를 우선한다.
  - Hangul-6: outline_ji가 없다. 레슨 계획과 raw만으로 outline을 짜야 한다.
  - Hangul-7: outline_ji 본문이 옛 Ji_draft이고, Closure는 Ji가 "outline agent가 기획한다"로 비워 두었다.
- golden sample은 한글 섹션에 없다.

**경위 원문**: conversation_log 2026-12-03 18:46부터의 항목(필요할 때만).

---

## 먼저 읽을 것 (이 순서)

1. [CLAUDE.md](../../../CLAUDE.md)
   - §6-5: output 전 본질 점검. hook이 매 turn 넣는다.
   - §3: Ji에게 묻는 방식.
2. [02_product/02_course_creation/instructions/production_guide_v3.md](../../../02_product/02_course_creation/instructions/production_guide_v3.md) 전체. 레슨 제작 전체 지도다. step 1·2만이 아니라 앞뒤 step과 Ji 확인 다섯 곳, 수정 고리까지 본다.
3. [outline_agent_필요사항.md](outline_agent_필요사항.md) 전체. outline의 본질(§1), Ji와 outline Agent의 역할(§2)이 Ji가 확정한 출발점이다. 다시 묻지 않는다. §3·§4는 레슨 계획이 생기기 전에 정한 "필요"와 그 "결과"다. 지금 어디서 받는지는 각 절의 "결과" 줄을 본다.
4. [가이드문서_작업_context.md](가이드문서_작업_context.md)
   - 최상단 정리 원칙, §1~§3
   - §4-3: 이 가이드 절. "이미 정한 것"은 다시 묻지 않는다. "그 세션에서 정할 것"이 할 일 목록의 뼈대다. "재료"(Agent 제안)의 "둘 다 한국어"는 그 뒤 Ji가 정한 쓰는 언어와 다르다. 필요사항 §2를 따른다: 뼈대는 한국어, 학생이 이해할 것·흐름·논리·설명 용어는 영어로 쓰되 대사 문장이 아닌 서술로, 전체는 두괄식.
   - §4-4: display_guide와의 경계
   - §4-6: 수정 고리와 레슨 계획에 미치는 영향
5. 레슨 계획 `production/lesson_plan_input.md`
   - 머리 전체
   - 코스 개요 표 가운데 Hangul 행
   - 코스 공통 표
   - Hangul 절
6. `input_guide.md` 전체. outline Agent는 읽지 않는 문서지만, 레슨 계획이 어떻게 만들어지고 무엇을 하지 않는지 알아야 읽는 법을 정할 수 있다.
7. [ji_intention.md §0](<../../../02_product/02_course_creation/instructions/05_self-improve/ji_intention.md#0. 이 문서를 읽는 법>)과 [§1](<../../../02_product/02_course_creation/instructions/05_self-improve/ji_intention.md#1. 논리 흐름 (outline)>)(논리-1~8).
   - 근거표는 CLAUDE.md §1-1 2가 정한 때에만, 그 항목의 절만 연다.
8. [02_product/02_course_creation/glossary.md §2](<../../../02_product/02_course_creation/glossary.md#2. 작업 용어>)의 근거, 참고, 땜질, 레슨 계획 행.

필요할 때만 열 것:
- 한글 레슨의 outline_ji: `02_product/lessons/02_Hangul/{레슨 폴더}/Hangul-N_outline_ji.md`
- raw: `02_product/01_raw/01_by_level_lesson/02_Hangul/`(읽기 전용)
- 옛 골든 샘플 판(형식 참고): [1-1_draft_FINAL.md](../../../02_product/02_course_creation/production/Level_1/1_How_Korean_works/draft/1-1_draft_FINAL.md)
- 옛 `outline_guide` 작업 prompt: [outline_guide_작업_prompt.md](outline_guide_작업_prompt.md). 1차 세션의 시작 지시다. 그 안의 `{L}_input.md`, "Ji 확인 네 곳", "판별 질문은 v3 문구로 맞춘다" 같은 것은 그 뒤 바뀌었다. 지금 기준은 이 prompt와 위 문서들이다.

열지 않을 것: 근거표 전체, 옛 레슨의 approach와 edit_log, conversation_log의 옛 항목. Ji가 열라고 할 때만 연다.

## 이 세션에서 정할 것

context §4-3 "그 세션에서 정할 것"을 뼈대로, 그 뒤 생긴 것을 더했다. 순서는 grilling의 frontier로 정한다.

1. **한글 섹션을 재료로 쓰는 방법**: 첫 라운드에 정한다.
   - 가이드 초안을 어느 레슨으로 먼저 시험할지
   - 시험 outline을 `production/`의 정식 판(Ji 확인 대상)으로 만들지, 시험용으로만 둘지
   - 추천: Hangul-6(outline_ji 없음)과 Hangul-1(outline_ji에 흐름 전체)처럼 성격이 다른 두 레슨으로 시험한다. 정식 판으로 만들지는 Ji가 정한다.
2. **outline 1차·2차**
   - 기획 원칙과 판별 질문, 산출물 형식, 체크리스트, Ji 확인 형식
   - 1차와 2차의 경계(필요사항 §5 보류)
   - ji_intention §1 항목을 1차와 2차에 나누기
   - 목적과 판별 질문은 이 가이드에만 둔다. production_guide_v3 step 1·2에는 가리키는 줄만 남긴다(v3 상태 줄).
3. **레슨 계획을 읽는 법**
   - 무엇을 읽나: 코스 개요 표, 코스 공통 표, 자기 항목, 레슨 사이로 이어진 항목, 반드시 읽을 outline_ji
   - 출처는 언제 여나
   - Ji 확인을 받은 다른 레슨의 산출물(상태 칸)은 어떻게 쓰나
   - 구분마다 받는 법은 레슨 계획 머리에 있다.
4. **넣고 뺄 것과 헷갈릴 지점의 판단 지침**: 판단하는 주체가 outline Agent라 이 가이드에 둔다(필요사항 §3-4, Ji). 지침이 레슨 계획에 새 칸을 요구하면 레슨 계획 머리와 input_guide를 함께 고칠 일로 Ji에게 올린다.
5. **여러 레슨에 걸친 개념의 학생 위치**: 레슨 계획의 레슨 사이 링크와 개요 표가 이 일을 일부 맡는다. outline이 그 위에서 무엇을 더 해야 하는지 정한다.
6. **레슨 계획의 용어와 결정을 대사 Agent에게 넘기기**: outline 2차의 어느 칸에 어떤 모양으로 담나. 화면 표기(romanization 등)는 display_guide와 어떻게 나누나(context §4-3).
7. **레슨 계획과 지금 outline_ji가 어긋날 때**: outline Agent가 어긋남을 보고하는 법. 레슨 계획을 고치는 일 자체는 수정 고리 몫이다(context §4-6, 잠정).
8. **수강생 전제의 자리**: 필요사항 §3-3의 수강생 공통 전제와 코스 공통 표의 "Hangul은 생초보자용"은 같은 종류의 결정인데, 앞의 것은 아직 자리가 없다. outline Agent가 받는 input의 범위라서 이 세션이 정한다(Ji, 2026-12-04).
9. **golden sample**
   - 1-1, 1-2: 확정 전 판이 출발점이라 outline을 새로 짜지 않는다.
   - 2-1, 2-2: Level 1 레슨 계획 뒤 이전 산출물을 출발점으로 outline부터 작업한다(Ji, 2026-12-03). 이전 산출물을 outline에서 어떻게 쓰는지 정한다. 옛 레슨 산출물의 쓰임(필요사항 §5 보류)도 여기서 정한다.
10. **비교 분석**(필요사항 §4의 4): 레슨 계획이 생겼으니 정확도 기준을 세울 수 있다. 할지, 언제 할지 Ji에게 묻는다.

## 일하는 법

- 이 세션은 가이드 문서 작업이다. CLAUDE.md §1-1의 레슨 제작 예외가 적용되지 않는다.
  - Ji의 의도는 추측하지 않고 묻는다(§6-2).
  - 파일을 만들거나 고칠 때는 Ji 확인을 받는다(Hard Stop 1, 5).
  - 시험 outline을 정식 판으로 만들기로 Ji가 정하면, 그 일은 레슨 제작이라 §1-1을 따른다.
- 질문은 grilling 스킬로 한다.
  - 라운드로 묶고, 질문마다 추천 답을 붙인다.
  - 번호는 O22부터 이어 쓴다. 번호는 이름표로만 쓴다. 질문마다 앞 대화를 다시 읽지 않아도 뜻이 통하게 내용과 예를 쓴다. 한 개념에는 이름 하나만 쓴다.
  - 질문마다 무엇을 풀려는 질문인지와 본질 점검 줄을 붙인다.
- 사실은 Agent가 직접 확인해서 질문에 붙인다. Ji에게 사실을 묻지 않는다.
- 대사 판단 문장은 outline_guide에 넣지 않는다. 대사_guide 소관이니 context §4-5로 넘길 것으로 보고만 한다. 화면 칸의 기준은 display_guide 소관이다(context §4-4).
- 가이드 본문에는 인터뷰 번호(O, I, Q)를 쓰지 않는다. 결정과 이유를 문장으로 쓴다(context 최상단 정리 원칙과 같은 이유).
- 매 답변을 conversation_log에 기록한다(hook marker 포함).

## 끝나는 조건

1. 위 "이 세션에서 정할 것"이 Ji의 결정으로 정해졌다.
2. `outline_guide` 파일을 썼다. 위치와 파일명은 Ji에게 확인받는다. 추천은 [outline_guide.md](../../261214_셀프지속개선_옛가이드/outline_guide.md).
3. 정한 방법대로 한글 레슨에 시험했고, 걸린 곳을 가이드에 반영했다.
4. 함께 손볼 곳을 보고하고, Ji 승인을 받아 고쳤다.
   - production_guide_v3: 가이드 표의 outline_guide 상태와 링크, step 1·2의 목적과 판별 질문을 가리키는 줄로, §7 여러 레슨
   - `02_course_creation.md`: 레슨 제작 가이드 표의 상태와 링크
   - context 문서 §4-3: 가이드로 대체(최상단 정리 원칙)
   - ji_intention §1 항목의 "원칙 위치" 연결
   - 레슨 계획 머리와 input_guide: 읽는 법이나 판단 지침 때문에 형식이 바뀌었으면 함께
5. Ji에게 끝을 보고할 때는 맨 앞에 이 가이드의 의도가 결과의 어디서 이뤄졌는지 쓴다. 의도는 outline 1차에서 Ji가 고치는 것이 새로 내리는 판단뿐이게 하는 것이다. 경로, 수치, dash 점검은 그 아래에 둔다(CLAUDE.md §6-4).
