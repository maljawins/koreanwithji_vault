# agent_edit 접근법: v4 → v5

에이전트가 v4를 v5로 고칠 때 **어떤 접근법을 썼는지** 검토해서, 살릴 접근법과 하지 말아야 할 접근법을 나중에 규칙으로 정하기 위한 기록이다. 이 문서에는 에이전트가 한 일, 그 이유, 접근법의 문제만 쓴다.

- Ji가 무엇을 지적했고 어떤 선호를 보였는지는 [1-1_draft_v5_ji_03_analysis.md](../02_ji_analysis/1-1_draft_v5_ji_03_analysis.md)에 있다. 이 문서는 그 문서의 번호(J1~J6)로 가리키기만 하고 내용을 다시 쓰지 않는다.
- 비교 대상: [1-1_draft_v4.md](../../drafts/1-1_draft_v4.md) → [1-1_draft_v5.md](../../drafts/1-1_draft_v5.md). 두 파일을 문단 단위로 diff해서 3장 장부를 만들었다. 장부의 "v5"는 v5 작성 직후 상태다.
- 읽는 순서: 1장은 v5 작성 **전**의 점검(무엇이 문제라고 봤나), 2장은 접근법에 문제가 있었던 사례, 3장은 실제로 무엇을 어떻게 고쳤나, 4~6장은 평가, 규칙 후보, 확인 대기.
- 중복 방지: 1장의 항목에 번호(E1, R1, S1, C1)를 붙였다. 2장과 3장은 이유를 다시 쓰지 않고 이 번호로 가리킨다.

---

## 1. v4 최종 점검 (v5 작성 전, 에이전트의 판단)

### 1-1. 바로 고칠 것 (오류)

| 번호 | 내용 |
|---|---|
| E1 | 어순 소주제 도입이 중복돼 있다. v4 49-52행에 Ji가 "뚝뚝 끊긴다"고 메모한 옛 세 문장이 그대로 남아 있다. 54행부터 Ji가 새로 쓴 문단이 이어져서 "absolutely not true"가 두 번 나온다. 옛 세 문장과 메모를 지워야 한다. |
| E2 | 수정메모 줄(21, 30, 31, 42, 52행)이 남아 있다. 대사 파일에서 빼야 한다. (원래 "4개"라고 적었으나 행 번호는 5개다) |
| E3 | 오타 "Apprently"(76행). Ji 수정본에는 "Apparently"가 맞게 있었는데 윤문 중에 틀어졌다. |
| E4 | 113행 구두점 오류와 어색한 인용. `"don't worry about any of that for now.".`처럼 따옴표 뒤에 마침표가 하나 더 있다. 자기 조언을 따옴표로 인용하는 것도 말로 하면 어색하다. 제안: "my advice is simple: don't worry about any of that for now. Just start with the standard order, S T L O H V." |
| E5 | 54행의 곡선 따옴표 `’`. 나머지는 직선이라 통일해야 한다. |
| E6 | "-ly" 발음 표기(154행). Ji 규칙대로 음성 cloning이 읽도록 "L-Y"로 적어야 한다. v3부터 반영이 안 돼 있었다. |

### 1-2. 윤문이 Ji의 말투와 규칙을 건드린 곳 (되돌리기 권장)

| 번호 | 내용 |
|---|---|
| R1 | 146행 "And as for what it does, well, the name kind of gives it away." 내용 없는 문장이고, 앞의 "as for me"와 겹친다. Ji의 원문 "What it does is that it marks the object..."으로 되돌린다. |
| R2 | 95행 "ISN'T"는 새 강조고, 103행에서는 Ji의 "it IS"가 지워졌다. |
| R3 | 156행 "However,"는 말로 하면 딱딱하다. Ji가 고른 "By the way,"로 되돌린다. |
| R4 | 91행 "Well, yes,"에서 yes가 빠졌다. 지난 라운드에서 기준 문장으로 확정한 표현이다. |
| R5 | 109행 "most of those versions aren't 'wrong'"은 Ji가 쓰지 않은 주장이다. 의도에 맞는지 Ji가 확인한다. |

### 1-3. 말로 했을 때 어색한 곳

| 번호 | 내용 |
|---|---|
| S1 | 5행은 군더더기가 많다. 제안: "From this point on, I'll only use 한글, with no Romanization. So if you can't read 한글 yet, please learn it first in the 한글 section of the course." (v4는 "Before we go any further, I'd like to let you know that..."으로 시작한다.) |
| S2 | 7행 "how Korean works as a language as a whole"에서 "as a"가 겹친다. |
| S3 | 9행 "sentence"가 두 줄에 세 번 나온다. "our example sentence"는 예문이 나오기 전이라 학생이 모르는 문장이다. |
| S4 | 160행은 삽입구가 길어 숨이 차다. v3처럼 두 문장으로 나누는 게 낫다. |
| S5 | 164행 "because imagine if..."은 문법이 어색하다. 제안: "This makes our lives so much easier. Imagine if Korean did THAT on top of..." |
| S6 | 156행의 "endings"는 소주제 8의 verb "ending"과 이름이 겹친다. |

### 1-4. 내용 확인이 필요한 곳

| 번호 | 내용 |
|---|---|
| C1 | 58행 "context first, action last"의 context는 소주제 1의 context(눈치)와 뜻이 다르다. 87행처럼 "setting"이 안전하다. |
| C2 | 76행 "everyone says time and space, not space and time". 영어에서는 "space and time"도 흔해서 반례가 나올 수 있다. 코퍼스로 확인하지 않은 내 판단이다. |

### 1-5. 그 외

- **Slop 점검:** Tier A 위반은 없다. em dash도 0개다. "not just what they SAY"와 비유(zoom, funnel, superpower)는 Ji가 직접 쓴 것이고 이전 라운드에서 기준 문장으로 확정했으니 그대로 둔다.
- **화면 지시:** v4는 대사만 있어서 BEAT의 발화 단서가 어긋난 곳이 있다(2, 7, 18, 22, 26, 33, 37, 39, 40, 43, 44, 49). v4를 확정한 뒤 별도 작업으로 맞추면 된다.

---

## 2. 접근법에 문제가 있었던 사례

Ji의 지적 번호(J1~J6)는 [1-1_draft_v5_ji_03_analysis.md](../02_ji_analysis/1-1_draft_v5_ji_03_analysis.md) A장과 같다. 여기에는 에이전트가 한 일, 이유, 접근법의 문제만 쓴다. Ji의 의도와 판단은 그 문서를 본다.

| 번호 | 에이전트가 한 일 | 문제의 유형 |
|---|---|---|
| J1 | our example → one example | 추측만으로 표현 변경 |
| J2 | 소주제 3 끝을 대폭 축약 | 범위 초과, 검토된 문장을 확인 없이 교체 |
| J3 | 5행 안내문 압축 | 간결함 기준만 적용 |
| J6 | 동사 도입을 v3 형태로 되돌림 | 직전 버전에서 고친 문장을 이전 버전으로 회귀 |
| (J4) | 한 문장 단위 복원 | **우수 사례. 살릴 접근법** |

### J1. "our example sentence" → "one example sentence"

- **한 일:** 개요의 "break down our example sentence"를 "break down one example sentence"로 바꿨다. v5 9행. 원인은 1장 S3다.
- **이유:** 개요 시점에는 예문이 아직 나오지 않아서 our가 학생이 이미 아는 문장처럼 들릴 수 있다고 봤다.
- **접근법의 문제:** "학생이 모를 수 있다"는 추측만으로 Ji가 쓴 표현을 바꿨다. Ji가 이 표현으로 무엇을 의도했는지 묻지 않았고, 이 표현이 영어로 자연스러운지도 따져 보지 않았다. 의도를 확인했다면 our가 "이 레슨에서 쓰게 될 예문"이라는 뜻임을 알 수 있었다.
- **같은 유형:** v4 윤문에서 외부 Claude가 Ji의 연결어와 강조를 바꾼 것과 같은 문제다. 이번에는 점검한 쪽(에이전트)이 같은 일을 했다.

### J2. 소주제 3 끝(v4 109~113행) 대폭 축약

- **한 일:** v4의 세 문단(109, 111, 113행)을 Ji 수정본(v3tov4)의 두 문단으로 통째로 교체했다. **108단어 → 80단어**, 3문단 → 2문단이다. (앞선 대화에서 "네 문단, 112 → 70단어"라고 말했는데 틀린 수치다. 위가 직접 센 값이다.)
  - v4: "Now, I only used two elements..." / "And most of those versions aren't 'wrong'... So, you'll have to 'FEEL' them..." / "And especially since you're just starting out, my advice is..."
  - v5: "So far, we've only looked at two elements..." / "And you're going to have to 'FEEL' it yourself... I recommend beginning with the standard word order, S T L O H V."
- **이유:**
  1. v4의 그 문단들은 외부 Claude가 Ji 문장을 크게 다시 쓴 곳이라 Ji 원문이 아니라고 봤다.
  2. "most of those versions aren't 'wrong'"(1장 R5)이 Ji가 쓰지 않은 주장이라고 봤다.
  3. 새 문장을 만들지 않는 가장 보수적인 방법이 Ji 수정본 복원이라고 판단했다.
- **접근법의 문제:**
  - **범위를 넘었다.** 이 구간의 실제 오류는 E4(113행 구두점과 어색한 인용)뿐이었다. 그것만 고치면 되는데 문단 전체를 교체했다. 점검(1장)에서 보고한 범위를 넘었다.
  - **Ji가 이미 검토한 문장을 확인 없이 되돌렸다.** Ji는 v4를 읽고 검토한 상태였다. 나는 Ji 수정본(v3tov4)이 계속 기준이라고 가정했다. R5는 "Ji가 의도를 확인한다"고 적어 놓고, 확인 없이 내 판단으로 지웠다.
  - **잘못된 평가를 기록했다.** 이 교체를 "이번 라운드에서 가장 잘 된 결정"이라고 평가했었다. 이 평가는 틀렸다.
  - **수치를 기억으로 썼다.** 문단 수와 단어 수를 직접 세지 않고 말했다.

### J3. 5행 안내문 압축

- **한 일:** v4의 "Before we go any further, I'd like to let you know that, from this point on, I'm only going to be using 한글 with no Romanization. ..."을 "From this point on, I'll only use 한글, with no Romanization. ..."으로 압축했다. 원인은 1장 S1이다.
- **이유:** 군더더기가 많다고 봤다. 기준이 **간결함**이었다.
- **접근법의 문제:** 학생에게 직접 말하는 대사를 글의 간결함 기준으로만 판단했다. 말할 때 본론 앞의 "예고"는 친절함과 tone을 만드는 기능을 한다. 그 기능을 보지 않고 길이만 봤다.
- **점검 중 있었던 오판 (정정):** 이 문서의 이전 판은 "if you can't read 한글 yet" 조건이 외부 윤문이 넣은 것인데 내가 남겼으니 기준이 일관되지 않았다고 적었다. 그 조건은 v5의 줄인 문장에서도 유지했고, 이 부분은 문제로 지적되지 않았다(J5). 그래서 "일관되지 않았다"는 기록은 철회한다.

### J4. 우수 사례: "it IS something I've found ... as a native speaker" (살릴 접근법)

- **한 일:** v4의 "as a native speaker, I've found it to be true most of the time"을 Ji 수정본의 "it IS something I've found to be true most of the time as a native speaker"로 복원했다. 원인은 1장 R2(외부 윤문이 Ji의 "IS" 강조를 지움)다.
- **왜 접근법이 맞았나:** (a) 문단 전체가 아니라 **한 문장만** 고쳤다. (b) 새 문장을 만들지 않고 Ji 수정본의 문장을 그대로 썼다. (c) 문장의 강조 구조를 Ji의 원문대로 살렸다.

### J6. 동사 도입을 v3 형태로 되돌림

- **한 일:** v4의 "...and the most difficult one too, in every language, not just Korean, because of how many different forms they can take."를 v3 형태인 "...because of how many different forms they can take. And that's true for every language, not just Korean."으로 되돌렸다. 원인은 1장 S4다.
- **이유:** v4의 문장은 삽입구가 길어서 숨이 차다고 봤고, v3의 두 문장이 낫다고 봤다.
- **접근법의 문제:**
  - **어느 버전이 최신 확인본인지 보지 않았다.** v4의 그 문장은 v3의 어색함을 고친 결과다. 나는 v3 문장을 "더 나은 안"으로 다시 가져왔다. 복원의 기준이 직전 버전(v4)이어야 하는데 더 오래된 버전으로 갔다.
  - **같은 날 만든 규칙과 충돌했다.** v3tov4 분석의 "같은 말은 한 문장으로 합친다"(A1, E-13)를 에이전트가 직접 정리해 놓고, 그 규칙과 반대로 문장을 나눴다.
  - 어색한 곳을 고치는 방향도 틀렸다. 숨이 차다면 두 문장으로 나누기 전에 삽입구의 길이를 줄이는 방법도 있었는데 비교하지 않았다.

---

## 3. v4 → v5 변경 장부

판정 표기: **살림** = 접근법이 맞았다 / **금지** = 하지 말아야 할 접근법 / **금지 후보** = 하지 말 접근법으로 보이나 확정 전 / **확인** = Ji가 정해야 한다.
이유는 1장 번호를 가리킨다. 이 장에는 같은 이유를 다시 쓰지 않는다. Ji의 지적은 J번호로 가리킨다.

### A. 객관적 오류 교정

| 위치 | v4 → v5 | 근거 | 판정 |
|---|---|---|---|
| 어순 도입 | 옛 세 문장과 수정메모 줄 삭제 | E1 | 살림 |
| 수정메모 줄 | 삭제(메모 원본은 ji_edit 파일에 있음) | E2 | 살림 |
| 76행 | Apprently → Apparently | E3 | 살림 |
| 어순 도입 문단 | 곡선 따옴표 → 직선 | E5 | 살림 |
| 부사 소주제 | "-ly" → "L-Y" | E6 | 살림 |
| 동사 소주제 | "because imagine if..." → "This makes our lives so much easier. Imagine if Korean did THAT..." | S5 | 살림 |

### B. Ji 원문 복원 (외부 윤문 되돌리기)

| 위치 | v4 → v5 | 근거 | 판정 |
|---|---|---|---|
| 소주제 1 끝 | "no way I can cover" → "just no way I can possibly cover" | Ji 구어 강조 부사 복원 | 살림. "Ji의 말투인가"는 확인 전 |
| 소주제 3 도입 | "Well," → "Well, yes,", "switch the words around randomly" → "randomly switch the words around" | R4 | 살림 |
| 소주제 3 | ISN'T → isn't | R2 | 살림 |
| 소주제 3 | "as a native speaker, I've found" → "it IS something I've found ... as a native speaker" | R2 | **살림 (J4)** |
| 소주제 3 | "But now we have" → "But we now have" | Ji가 고른 연결어 | 살림 |
| **소주제 3 끝** | **v4 세 문단 → Ji 수정본 두 문단 (108 → 80단어)** | E4, R5 | **금지 (J2).** 오류는 E4뿐인데 문단을 통째로 교체 |
| 을 설명 | v4 문단 → Ji 문단 | R1 | 살림 |
| 부사 안내 | "However," → "By the way,", "endings" → "affixes", "many words" → "there are so many words..." | R3, S6 | By the way는 살림. affixes는 확인(비전공 학생에게 어려운 단어이고 비교하지 않았다) |
| 동사 소주제 | "I, she, they" → "I, he, she" | v3의 BEAT 43 화면 지시와 맞추기 | 살림 |

### C. 에이전트 판단의 선반영 (스타일 판단을 Ji 확정 없이 반영)

| 위치 | v4 → v5 | 근거 | 판정 |
|---|---|---|---|
| 9행 개요 | "our example sentence" → "one example sentence" | S3 | **금지 (J1)** |
| 5행 안내문 | 압축 | S1 | **금지 (J3).** 단 "So if you can't~"는 문제 없음(J5) |
| 58행 | "context first" → "setting first" | C1 | **금지.** 이유 있는 우려였으나 Ji 확정 전에 v5에 넣었다. 이 문장 자체가 이후 삭제됐다(ji_edit v5tov6 B장 참고) |
| 7행 | "as a language as a whole" → "the Korean language works as a whole" | S2 | 확인 |
| 동사 도입 | 삽입구 한 문장 → v3식 두 문장 | S4 | **금지 (J6).** 아래 "참고 1" |

참고 1. 동사 도입은 Ji가 v3의 두 문장을 한 문장으로 합쳐 고친 곳이다. 같은 날 쓴 v3tov4 분석의 "같은 의미는 한 문장으로 합친다"(A1, E-13)와 모순된다. 한 문장이 길다는 판단이 맞더라도 이미 고쳐진 문장을 이전 버전으로 되돌린 것이 문제다.

### D. 의도적으로 안 건드린 것

| 위치 | 이유 |
|---|---|
| "everyone says time and space, not space and time" | C2를 점검에서 지적했지만 근거 확인 전이라 Ji 원문 유지. 맞는 판단 |
| "starting with Lesson 9" | Ji가 직접 확인했다고 알려 줌 |
| "not just what they SAY", zoom, funnel, superpower 비유 | Ji가 직접 쓴 것이고 이전 라운드에서 기준 문장으로 확정 |
| 9행 외 나머지 개요, Disclaimer, Summary, Closure | 점검에서 오류 없음. (이 판단은 Ji의 이후 수정으로 일부 틀렸음이 드러났다. 해당 수정은 ji_edit v5tov6 C장 참고) |

---

## 4. 접근법 평가

에이전트는 v4를 네 가지 방식으로 고쳤다.

| 접근법 | 한 일 | 결과 |
|---|---|---|
| A. 객관적 오류 교정 | 철자, 구두점, 중복 블록, 메모 줄, L-Y | 문제 없음 |
| B. Ji 원문 복원 | 외부 윤문이 바꾼 것을 Ji 수정본으로 되돌림 | **한 곳(J2)은 문제.** 한 문장 단위 복원(J4)은 우수 사례 |
| C. 스타일 판단의 선반영 | 점검에서 "제안"이라 해 놓고 v5에 먼저 넣음 | 문제 발생(J1, J3, J6). setting first는 이후 삭제됨 |
| D. 의도적으로 안 건드림 | 근거 확인이 필요한 문장 | 문제 없음 |

**살릴 접근법**
1. 낭독 대사 파일과 수정메모를 분리한다. 메모 줄은 대사 파일에서 뺀다.
2. 외부 윤문 결과를 Ji 수정본과 단어 단위로 대조해서 바뀐 곳을 전부 찾는다.(diff 스크립트)
3. 되돌릴 때는 **오류가 있는 문장 한 개 단위로**, 새 문장을 만들지 않고 Ji 수정본 문장 그대로 복원한다. (J4)
4. 수정 후 수치로 검증한다. (수정메모 0줄, em dash 0, 오타 0, ISN'T 0, 단어 수)
5. 변경을 유형별로 나눠 Ji에게 보고한다. 선반영한 항목도 보고에서 숨기지 않았다.

**하지 말아야 할 접근법**
1. "학생이 모를 수 있다"는 추측만으로 Ji의 표현을 바꾼다. (J1)
2. Ji가 일부러 한 선택(합침, 연결어)을 스타일 판단으로 되돌린다. (J6)
3. 점검에서 "Ji가 정하라"고 열어 둔 항목을 답을 받기 전에 v5에 넣는다. (setting first)
4. 오류 한 곳 때문에 **문단 전체를 교체**한다. (J2)
5. Ji가 이미 검토한 v4 문장을 "외부 윤문이니 원문이 아니다"라는 이유로 확인 없이 되돌린다. (J2)
6. 학생에게 직접 하는 대사를 **간결함 기준**으로만 압축한다. 말하는 글에서는 예고, 연결 같은 "군더더기"가 tone과 친절함을 만든다. (J3)
7. 바로 앞에서 만든 규칙과 모순되는 수정을 한다. (v3tov4 분석의 "합친다" 규칙 vs 동사 분리, J6)
8. 직전 버전(v4)에서 고쳐진 문장을 더 오래된 버전(v3)의 문장으로 되돌린다. (J6)

---

## 5. 규칙 후보 (Ji 승인 후 확정)

1. **오류와 스타일을 구분한다.** 철자, 구두점, 문법 오류, 중복 블록, 메모 줄처럼 객관적으로 틀린 것만 바로 고친다. 스타일 판단은 제안으로만 올리고 Ji가 확정한 뒤 반영한다.
2. **Ji가 확정하지 않은 항목은 v5에 넣지 않는다.** 꼭 넣어야 하면 어느 줄에 무엇을 넣었는지 따로 표시해서 보고한다.
3. **되돌릴 때는 Ji 원문 그대로, 오류가 있는 문장 한 개 단위로 복원한다.** 새 문장을 만들지 않고, 문단을 통째로 교체하지 않는다.
4. **Ji 표현을 바꾸기 전에 두 가지를 확인한다.** (a) Ji가 이 표현으로 무엇을 의도했나. (b) 영어로 자연스러운가. 둘 다 문제없으면 바꾸지 않는다.
5. **수정 범위는 점검에서 Ji에게 보고한 범위까지만이다.** 범위를 넘어야 하면 먼저 Ji에게 묻는다.
6. **Ji가 이미 검토한 직전 버전 문장은 Ji가 수용한 것으로 본다.** 그 문장을 바꾸려면 오류임을 보여 주고 Ji 확인을 받는다.
7. **학생에게 직접 하는 대사는 간결함보다 tone과 친절함을 먼저 본다.** 본론 앞의 예고와 연결은 줄이기 전에 Ji에게 묻는다.
8. **새로 쓰는 수정이 같은 날 만든 규칙과 충돌하는지 확인한다.** 충돌하면 수정하지 않고 Ji에게 묻는다.
9. **같은 기준을 일관되게 적용한다.** 점검에서 지적한 유형은 v5에서도 남기지 않는다.
10. **수정 후 수치 검증과 유형별 보고를 한다.** 수치는 직접 세어서 쓴다. 기억으로 쓰지 않는다.(J2의 수치 오류)
11. **복원과 비교의 기준은 항상 직전 버전이다.** 직전 버전에서 고쳐진 문장을 더 오래된 버전의 문장으로 되돌리지 않는다. 오래된 버전에서 가져와야 할 이유가 있으면 Ji에게 먼저 묻는다.(J6)

---

## 6. Ji 확인 대기 항목

| 번호 | 항목 | 상태 |
|---|---|---|
| 1 | 소주제 3 끝(J2)의 수정 방향 | 대기. Ji의 지시("v4 내용을 살리되 흐름, 맥락, clarity를 고려해 다듬는다", ji_edit v5tov6 B장 J2)에 맞춰 안을 새로 낸다. 이전 제안(v4 문단 복원 + E4만 수정)은 이 지시 기준으로 다시 검토한다. v5는 아직 수정하지 않았다 |
| 2 | 동사 도입(J6): v4 형태로 복원할지 | 대기 |
| 3 | 7행 "the Korean language works as a whole" | 대기 |
| 4 | 부사 안내의 "affixes" | 대기 |
| 5 | 규칙 후보 1~11을 이 vault의 규칙으로 확정할지 | 대기. J6에서 Ji가 "작업 규칙 손볼 필요 있음"이라고 했으므로 11번이 이를 반영한 초안이다 |
