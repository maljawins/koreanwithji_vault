# ji_edit 분석 (v5 → v6: v5에 대한 Ji의 지적과 피드백)

Ji가 v5를 읽고 남긴 지적, 되돌림, 칭찬을 모았다. Ji의 선호 스타일을 에이전트에게 학습시키기 위한 기록이다. 앞 라운드는 [1-1_draft_v3_ji_02_analysis.md](1-1_draft_v3_ji_02_analysis.md)다.

- 출처: [1-1_draft_v5_ji_03.md](../01_ji/1-1_draft_v5_ji_03.md)(v5 대사에 Ji가 `**_ji**:` 줄과 수정메모를 붙인 것). 날짜: 2026-11-20.
- 이 문서는 **Ji가 무엇을 지적했고 왜 그렇게 판단했는지**만 쓴다. 에이전트가 그때 무엇을 했고 어떤 접근이 문제였는지는 [1-1_agent_edit_approach_v4tov5.md](../03_agent_edit_approach/1-1_agent_edit_approach_v4tov5.md)에 있다. 같은 사실을 두 곳에 쓰지 않는다.
- 구성: A = 지적 목록 / B = 지적에서 읽은 Ji의 규칙 / C = 미분석 및 미결.
- 번호 J1~J6은 agent_edit 문서가 같은 번호로 가리킨다.

---

## A. 지적 목록

| 번호 | 대상 | v5 위치 | Ji의 판단 |
|---|---|---|---|
| J1 | our example → one example | 9행 | 잘못 고침. "our example"로 되돌림 |
| J2 | v4의 109~113행 대폭 축약 | 소주제 3 끝 | 잘못 고침 ("멋대로 대폭 축약") |
| J3 | 5행 안내문을 너무 많이 자름 | 5행 | 잘못 고침. v4 원문으로 되돌림 |
| J4 | "it IS something I've found ... as a native speaker" | 소주제 3 | **우수 사례** |
| J5 | "So if you can't~" 수정 | 5행 | 만족 |
| J6 | 동사 도입을 v3 형태로 되돌림 | 소주제 8 도입 | 잘못 고침 ("왜 굳이 v3에서 가져왔나") |

---

## B. 지적에서 읽은 Ji의 규칙

### J1. "our example sentence"는 이 레슨에서 계속 쓸 예문을 가리키는 말이다

**PATTERN: 개요의 "our + 명사"는 레슨 내내 쓰게 될 그 예문을 가리키는 연결어다. 바꾸지 않는다**
- FINDING: Ji의 의도는 "본 레슨에서 이제 우리가 쓰게 될 example sentence를 break down 해주겠다"는 뜻이다. 영어로 부자연스럽다고 보지 않았다.
- EXAMPLE: "we'll break down our example sentence" 유지. one example로 바꾸면 "레슨 내내 쓰는 그 예문"이라는 의미가 사라진다. 뒤쪽 소주제 6의 "the particles in our example sentence"와도 같은 말로 이어진다.
- 참고: v3tov4 분석의 F1(개요 시점에는 예문이 아직 나오지 않았다)은 Ji가 문제로 보지 않았다. F1은 닫는다.

### J2. 소주제 3 끝은 v4 내용을 살려서 다듬는다

**PATTERN: 이미 검토한 직전 버전의 내용은 살린다. 다만 그대로 두지 않고 문장의 흐름, 맥락, clarity를 고려해서 다듬는다**
- 지적 원문: "왜 v4의 이 파트(line 109~113)를 멋대로 이렇게 대폭 축약했는지? 'Now, I only used two elements ~ S T L O H V'"
- Ji의 수정 지시 (v5tov6 150행): "v4내용을 살린다. 그대로 살리진 않고 문장의 흐름, 맥락, clarity를 고려해서 다듬는다." 수정메모: "agent가 멋대로 대폭 축약했음."
- FINDING: Ji는 v4의 세 문단(두 요소만 썼다는 말, "feel로 익힌다"는 말, "처음이니 표준 어순으로 시작하라"는 조언)을 구조째 유지하길 원한다. 문단을 통째로 줄이는 것도, v4를 글자 그대로 복원하는 것도 지시가 아니다. 다듬기의 기준은 흐름, 맥락, clarity 세 가지다.
- 에이전트가 이 구간에서 볼 수 있는 실제 오류는 113행의 구두점과 어색한 인용뿐이다. 나머지는 Ji가 확인하고 받아들인 v4 문장이다.

### J3. 학생에게 직접 하는 안내는 본론 앞에 맥락을 준다

**PATTERN: 학생에게 직접 알리는 말은 간결함보다 tone과 친절함이 먼저다. 본론 앞의 예고를 지우지 않는다**
- Ji의 수정메모 원문 요지: (1) v4에서 v5로 올 때 너무 많이 잘랐다. (2) 학생에게 직접 얘기하는 대사인데 뉘앙스와 tone 고려가 부족하다. (3) 맥락 없이 바로 "From this point on, I'll only use 한글."이라고 통보하면 불친절하다. (4) "Before we go any further, I'd like to let you know"처럼 announcement를 하는 듯한 context를 먼저 주는 편이 더 자연스럽고 친절하다.
- EXAMPLE: "Before we go any further, I'd like to let you know that, from this point on, I'm only going to be using 한글 with no Romanization." 유지.
- 규칙: 말하는 대사의 "군더더기"(예고, 연결, 완충)는 tone을 만드는 기능이다. 줄이기 전에 그 기능을 먼저 본다.

### J4. 우수 사례: 한 문장 단위로 Ji의 강조 구조를 살린 복원

**PATTERN: Ji가 쓴 강조(CAPS) 구조를 되살릴 때는 한 문장만, 새 문장 없이 Ji 문장 그대로 복원한다**
- Ji의 메모: "v4에서 v5로 agent가 수정 시 아주 잘 수정한 우수사례."
- EXAMPLE: v4 "as a native speaker, I've found it to be true most of the time" → "it IS something I've found to be true most of the time as a native speaker".
- 읽은 점: Ji가 좋다고 본 이유는 세 가지로 추론된다. 문단이 아니라 한 문장만 고쳤다. 새 문장을 만들지 않고 Ji 문장을 썼다. "IS"의 대비 강조가 살아났다. (추론)

### J5. "So if you can't read 한글 yet, please learn it first..." 수정은 받아들인다

- Ji의 메모: "'So if you can't~' 수정은 만족."
- v4의 "please make sure you learn how to read it in the 한글 section"이 "please learn it first in the 한글 section"으로 줄었고, 조건절 "if you can't read 한글 yet"도 Ji가 받아들였다.
- 읽은 점: 줄이는 것 자체가 문제가 아니다. J3과 합치면, **본론 앞의 예고는 살리고 본론의 중복 표현은 줄이는 것**이 Ji의 기준이다. (추론)

### J6. Ji가 v4에서 이미 고친 문장을 v3 형태로 되돌리지 않는다

**PATTERN: Ji(또는 Ji가 확인한 v4)가 어색해서 고친 문장은 이전 버전으로 돌아가지 않는다**
- 지적 원문(요지): "And that's true for every language를 맨 뒤에 붙이는 게 어색해서 v4에서 수정한건데, 왜 굳이 v3 버전에서 가져와서 수정했는지? 작업 규칙 손볼 필요 있음. 일단은 Problem으로 note해놓음."
- 대상 문장: v4 "...and the most difficult one too, in every language, not just Korean, because of how many different forms they can take." → v5는 v3처럼 "...forms they can take. And that's true for every language, not just Korean."
- Ji가 이 도입부에서 직접 쓴 수정: "It's finally time to talk about verbs. They're probably the hardest part IN GENERAL, not only for Korean."
- 연결: v3tov4 분석의 A1("같은 말은 한 문장으로 합친다")과 같은 방향이다. Ji는 이 선택을 이미 두 번 했다(v3→v4 직접 수정, v4 확인).
- Ji의 작업 규칙 개선 요청이므로 규칙은 agent_edit 문서의 규칙 후보에서 다룬다.

---

## C. 미분석 및 미결

1. v5tov6에는 위 지적 외에 Ji 본인의 스타일 수정이 더 있다. 아직 규칙으로 분석하지 않았다. 목록만 남긴다.
   - Disclaimer 첫 문장: "Since you're just starting out, you'll obviously run into ... in this lesson" (메모 3개: obviously의 이유, "in this lesson", "lessons to come" vs "future lessons")
   - 소주제 1 마지막 문장: "That's what makes" → "And this makes" (대사는 문장, 문단, 레슨 세 단계에서 자연스러워야 함)
   - "Let me tell you why" 삭제 후 "Now, think of someone you love"
   - "That's why" vs "This is why" 뉘앙스 질문 (Ji가 에이전트에게 묻는 질문, 답 대기)
   - 소주제 2: "saves the action for last"(영어 쪽 "main action"과 통일), "Simply put: setting first, action last." 삭제
   - 는 설명의 "It's called that" (읽는 글이 아니라 말하는 대사라 어색)
   - 을 설명, 조사 마무리 문단 (고도화, 영어 자연스러움 검토 필요)
   - 부사: "By the way" → "But", "That's because" 삭제, "one word at a time" → "as a whole word"
   - 동사 도입 (J6에 연결)
   - Summary: "especially the context" (Context에 대해 배운 내용을 keep in mind하라는 뜻), 마무리 문장에 "Context나 어순 때문에 헷갈릴 때"를 명시
2. 위 1번의 분석은 Ji가 요청할 때 이 문서에 이어서 쓴다.
