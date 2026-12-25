# ji_edit 분석 (v3 → v4: Ji의 직접 수정과 외부 Claude 윤문)

목적은 대사 퀄리티의 지속적 최적화다. Ji가 v3 대사를 어떻게 고쳤는지, 그 뒤 외부 Claude(Claude desktop 채팅, 프로젝트 밖)가 무엇을 더 바꿨는지 규칙으로 뽑아 다음 초안부터 처음부터 맞게 쓰는 데 쓴다. 앞 라운드는 [1-1_draft_v2_ji_01_analysis.md](1-1_draft_v2_ji_01_analysis.md)다.

- 출처: [1-1_draft_v3.md](../../drafts/1-1_draft_v3.md)의 대사, [1-1_draft_v3_ji_02.md](../01_ji/1-1_draft_v3_ji_02.md)(v3 대사만 뽑아 Ji가 직접 수정), [1-1_draft_v4.md](../../drafts/1-1_draft_v4.md)(그 수정본을 외부 Claude가 윤문). v3와 Ji 수정본은 문장 단위로 직접 대조했다.
- Ji가 이번 라운드에 별도로 남긴 새 수정메모는 없다. 수정본 안의 수정메모 4개(눈치 문단, "Once we've established", "every single way", 어순 도입)는 v2→v3 라운드 것이 그대로 따라온 것이다. 그래서 아래 A는 **수정 결과의 차이에서 읽어낸 추론**이며, 추론인 곳은 그렇게 표시했다.
- 구성: A = Ji의 수정 규칙 / B = Ji가 손대지 않고 통과시킨 문장 / C = 외부 Claude 윤문에서 얻은 것과 막아야 할 것 / D = v2→v3 규칙과의 관계 / E = 다음 초안 지시 / F = 미결.
- 이 문서는 1-1 한 레슨 기준이다. 다른 레슨에서 반복되면 확정, 반대 사례가 나오면 충돌로 보고 Ji에게 묻는다. 적용 대상은 학생에게 말하는 대사다.

---

## A. Ji의 수정 규칙 (v3 → Ji 수정본)

### A1. 같은 말은 한 문장으로 합친다

**PATTERN: 같은 의미를 두 번 말하는 문장은 하나로 합친다**
- FINDING: v3는 뜻이 겹치는 문장을 이어 붙인 곳이 많았고, Ji는 거의 전부 한 문장으로 줄였다.
- EXAMPLE: "Welcome to the very FIRST lesson of Level one. Now that you've learned 한글, this is where you finally start learning Korean as an ACTUAL language, and this lesson is where it all begins." → "Welcome to the first lesson of Level one, where you'll finally start learning the Korean LANGUAGE." / "The ending is where conjugation happens. ... And this part can take hundreds..." → "This is where conjugation happens, and this part can take hundreds..." / 동사 도입의 "And that's true for every language, not just Korean." → 앞 문장 안으로 삽입.

**PATTERN: 이름을 풀어 쓰기만 하는 설명(동어반복)은 지운다**
- EXAMPLE: "called the topic marker, because it marks the topic of the sentence. Simply put, it marks who or what the sentence is ABOUT." → "It's called that because it marks who or what the sentence is ABOUT." (v2→v3의 "용어 설명은 한 절로"와 같은 방향)

**PATTERN: 뒤에서 어차피 다시 나오는 문장은 앞에서 지운다**
- EXAMPLE: 조사 개요의 "But keep in mind that each particle deserves a lesson of its own." 삭제(소주제 6 끝에서 같은 말을 함). 어순 설명의 "Just remember the acronym, S T L O H V, and you'll have it down." 삭제(바로 뒤 "So, there it is. S T L O H V."가 같은 역할).

### A2. 미래를 예측하는 문장은 현재의 사실로 바꾸거나 지운다

**PATTERN: "나중에 이렇게 될 것이다" 식 문장을 쓰지 않는다**
- EXAMPLE: "as you keep learning, you'll really feel the difference ... And at some point, you'll start to 'FEEL it' without having to think everything through." 삭제, "there's a huge difference between learning with this in mind and learning without it."이라는 현재 사실로 교체. 뒤에서 "FEEL"이 어순 소주제에서 다시 쓰이므로 중복도 함께 해소됐다.
- 참고: Summary의 "You now have a map of how a Korean sentence fits together..."도 Ji가 지웠다(Ji 본인 문장으로 교체). 학생이 실제로 겪을 상황을 말하는 "you'll probably get confused every now and then"은 Ji가 직접 쓴 문장이다. 즉 **막연한 약속이나 효과 예고는 지우고, 학생이 실제 겪을 상황은 허용**한다(추론).

### A3. 구조를 다시 짠 곳

**PATTERN: Disclaimer는 부정형 대신 긍정형 목표로 쓴다**
- EXAMPLE: v3 "I won't go too deep into any of them ... a deep explanation right now would only overwhelm you ... no more than that." → "I'm going to explain them in a simplified version to give you just enough ... without getting overwhelmed. Our goal right now is to understand how the language works as a whole." "most, if not all, of these pieces"도 삭제.
- 마지막 문장은 속담의 동사를 그대로 받는다: "focus on the forest" → "**look at** the forest, not the trees." 앞에서 쓴 표현을 callback에서 바꾸지 않는다(추론).

**PATTERN: 개요는 가리킬 수 있는 구체적인 대상으로 끝낸다**
- EXAMPLE: "the smaller pieces that make it up, one by one" → "break down our example sentence and learn how each piece comes together to form a sentence." 주의: 개요 시점에는 예문이 아직 나오지 않았다(F1).

**PATTERN: 오해를 바로잡는 흐름은 "이유 → 대안"으로 이어 쓴다**
- FINDING: 어순 도입 세 문장이 끊긴다는 수정메모를 받고 Ji가 세 문단으로 다시 썼다. 각 문단이 앞 문단의 결과나 대안이 되게 했다.
- EXAMPLE: "You might have heard that Korean is just English backwards. But this is absolutely not true. You're not going to get anywhere if you try to translate English word-for-word ..." (왜 틀린지) → "Instead, what you should do ... is learn the logic ..." (대안) → "Unlike English, where you state the main action first ..., Korean sets the stage first ...: context first, action last." (그 logic의 한 줄 요약)

**PATTERN: 앞에서 가르친 개념과 모순되어 보이는 지점은 한 줄로 연결한다**
- EXAMPLE: 저는 설명 앞에 "As we saw earlier, you can omit the subject when the context is clear. But if we were to stick to the logic, 'I' has to exist ..." 복원. v2→v3에서 뺀 것은 "저는 생략" 문단 전체였고, 이번에 되살린 것은 모순을 풀어주는 한 줄이다. 새 개념을 소개하지는 않는다.

**PATTERN: 오해 시리즈는 "Another"로 묶는다**
- EXAMPLE: "a lot of people say that Korean word order doesn't really matter" → "Another misconception is that the word order doesn't really matter in Korean." 어순 도입의 "English backwards" 오해와 한 줄로 이어진다.

**PATTERN: 비교 구문은 관계절 하나로 접는다**
- EXAMPLE: "English word order isn't flexible like that, so to express the same idea, you verbally stress..." → "To do this in English, which isn't so flexible, you verbally stress a certain word..."

**PATTERN: 직관의 영역은 "learned vs taught" 대비와 안전한 출발점으로 끝낸다**
- EXAMPLE: "there's no rule to memorize here" 삭제, "So, this is something that's 'learned' intuitively rather than 'taught' logically. And you're going to have to 'FEEL' it yourself..." 로 교체. v2→v3의 "한계 인정 + 안전한 출발점"과 같다.

**PATTERN: Summary는 소주제 이름만 훑는 3문장, Closure는 "무엇을 꼭 가져가야 하나 + 헷갈리면 돌아와라"**
- FINDING: v3의 5항목 재설명 Summary("First, ... Second, ... You can move words around, but the verb always stays...")를 Ji가 통째로 지우고 직접 썼다. 다시 가르치지 않고 "we learned about / went over / looked at"으로 훑기만 한다. Closure는 context와 어순을 꼭 기억하라고 우선순위를 주고, particle과 verb는 별도 레슨이 있다고 밝힌다. v2→v3의 D 미결("Summary와 Closure")은 Ji의 이 안으로 해소됐다.

### A4. 강조와 말투

**PATTERN: CAPS 강조는 대조가 있는 자리에만 남기고, 장식용 강조는 Ji가 직접 지운다**
- EXAMPLE: 지운 것 = "very FIRST"(→ first), "just ONE person"(→ someone), "personally". 옮긴 것 = ACTUAL → "the Korean LANGUAGE". 남긴 것 = MEAN/SAY, HOME/CHICKEN, THIS, TENDS, FEEL.
- 반대로 구어 강조 부사는 Ji가 **더한다**: "there's no way I can cover" → "there's **just** no way I can **possibly** cover". 즉 Ji에게 just, possibly는 군더더기가 아니라 말투다(추론, F3).

**PATTERN: 경험 근거는 "as a native speaker" 하나면 충분하다**
- EXAMPLE: "I've personally found it to be true most of the time" → "it IS something I've found to be true most of the time as a native speaker." personally 삭제, 대신 "it IS something"으로 "공식 규칙은 아니지만 사실이다"를 강조.

**PATTERN: 새 정보가 되는 비교만 남기고, 영어 직독 설명은 줄인다**
- EXAMPLE: "plenty of words, like 조금 or 혼자, are adverbs" → "there are so many words, like 조금 or 혼자, that are adverbs all on their own."(구어적으로 풀어 씀)

**PATTERN: 문단 첫머리의 같은 접속어 반복은 만들지 않는다**
- EXAMPLE: Ji 수정본의 "And this plays a HUGE part... And this makes Korean..."는 외부 Claude가 "That's what makes"로 되돌렸다(C 참고). Ji 스스로도 "cover all of them의 them이 불명확"이라는 지난 수정메모로 대명사 모호성을 경계한다. 단, 이번 수정본에도 "place them in reverse"가 남았다. 즉 Ji의 초안에는 모호한 대명사와 반복 접속어가 **반복해서 나오는 약점**이다(추론).

### A5. 수정 방식에 대한 관찰 (에이전트가 가공할 때 주의)

- Ji는 수정할 때 **before 문장을 지우지 않고 그 아래에 after를 쓰고 수정메모를 단다.** 어순 도입 세 문장과 수정메모가 그 예다. 에이전트는 메모가 붙은 before 블록을 after로 교체해야 한다. (이번 v4에는 before 세 문장이 그대로 남았다. C 참고)
- Ji는 논리 연결이 복잡한 곳(Closure)을 **한국어와 영어를 섞어** 쓴다. "왜냐면 ... 거든. 그럴땐 feel free to come back"처럼 이유와 결과의 사슬이 담겨 있으니 그 사슬을 번역에서 살린다.

---

## B. Ji가 손대지 않고 통과시킨 문장 (기준 톤)

Ji가 v3에서 한 글자도 안 고친 문단이다. v3 대조로 확인한 것만 적는다.
- "Notice all these I's and you's?" 와 "In Korean, there's no need to repeat them. ..." (이전 라운드 수정 이후 그대로)
- K-drama 문단 ("If you're a K-drama or K-pop fan, you've probably heard '사랑해.' ...")
- "Of course, you CAN say the 'I' and the 'you' ... But most of the time, there's just no need."
- "I know this is a pretty long sentence, but it's just to show you the overall logic. ..."
- "Apparently, time is a bigger concept than space. ..." (내용 확인 필요, F3)
- "Then we have the object, 치킨을, because the object exists WITHIN time and space."
- "I ate chicken at HOME" 두 문단과 "Same sentence, different meaning. You get the idea."
- 부사 문단 "In our sentence, 맛있게 comes from ..." 와 동사의 "Every single Korean verb, without exception, ..." 사전형 문단
- "For example, endings can show the tense, ..." 와 "In fact, I'd go as far as to say that how well you use these endings is what decides your level of fluency." (v4에서 decides → determines로 윤문됨)

---

## C. 외부 Claude 윤문 (Ji 수정본 → v4)

### C1. 잘 된 것 (다음에도 그대로 한다)

- **문법, 철자 오류 교정**: listenening, "place them" → "put the words", "future lessons to come"(중복) → "lessons to come", "This doesn't exist in English, but the closest thing you have would be" 정리.
- **모호한 대명사를 명사로**: "To do this in English" → "To do the same thing in English".
- **Ji가 만든 반복 해소**: "And this plays... And this makes" → "That's what makes".
- **어색한 구어 표현을 자연스럽게**: "tell through 눈치" → "pick it up through that 눈치", "verbally stress a certain word in the sentence" → "stress a certain word with your voice".
- **Ji의 한국어 Closure 번역**: 왜냐면 구조를 "so ... But ... So," 로 살렸고 의미와 우선순위가 맞다.
- **어색한 영어 gloss를 처음 나오는 곳으로 이동**: "deliciously"가 부자연스럽다는 설명을 부사 소주제에서 STLOHV의 맛있게 첫 등장으로 옮겼다. 좋은 판단이나 Ji가 이 이동을 알아야 한다(F5).

### C2. 막아야 할 것 (Ji의 말투와 규칙을 침범한 윤문)

- **Ji가 정한 강조를 바꾸지 않는다.** v4는 새 강조 "ISN'T"를 더했고, Ji의 "it IS something"을 지웠다. (A4, v2→v3 규칙 "새 강조 단어를 임의로 추가하지 않는다")
- **Ji가 고른 연결어를 바꾸지 않는다.** "By the way," → "However,"(말하는 글에서 딱딱하고 의도된 화제 전환이 사라짐), "Well, yes," → "Well,", "But we now have" → "But now we have".
- **새 내용이나 새 문장을 더하지 않는다.** 예: "And as for what it does, well, the name kind of gives it away."(실질 내용이 없는 문장, v2→v3 A2 위반, 앞에 나온 "as for"와 겹침), "And most of those versions aren't 'wrong'"(Ji가 쓰지 않은 주장), "if you can't read 한글 yet"(Ji 원문에 없는 조건).
- **Ji의 구어 강조 부사를 지우지 않는다.** just, possibly를 삭제했다(A4).
- **용어 의미가 겹치는 단어로 바꾸지 않는다.** 부사의 "affixes" → "endings"는 소주제 8의 verb "ending"과 이름이 겹친다.
- **before 블록을 남기지 않고, 철자를 새로 틀리지 않는다.** v4는 어순 도입 before 세 문장과 수정메모 4개가 그대로 남았고, "Apparently" → "Apprently" 오타를 새로 만들었다.
- **화면 지시와 연동된 단어를 바꾸지 않는다.** he/she를 "she/they"로 바꾸면 BEAT 43의 I → he → she와 어긋난다(A6 규칙).

---

## D. v2→v3 규칙과의 관계

**반복 확인(확정으로 본다)**
- 이미 다룬 내용은 반복하지 않는다: 조사의 "lesson of its own" 문장, STLOHV 암기 문장 삭제.
- 앞서 가르친 개념과 연결한다: "As we saw earlier, you can omit the subject..."
- 비교 대상을 정확히 쓴다: "To do this in English, which isn't so flexible,"
- 짧은 두 문장은 합친다: 오프닝, ending, 동사 도입.
- Ji가 한국어로 적은 의도는 의미와 사슬을 살려 영어로 쓴다: Closure.

**수정이 필요한 규칙**
- "Ji의 강조 단어는 그대로 둔다" → **"Ji가 이번에 직접 지운 강조는 되살리지 않는다."** (very FIRST, just ONE, ACTUAL 이동)
- "I've personally found" 의 personally는 경험 자리라서 유지 → **이번에 Ji가 삭제했다.** personally는 쓰지 않는다. (규칙 갱신)
- "학생에게 줄 기억 장치(STLOHV acronym)를 직접 지시한다" → **한 번만 쓴다.** Ji가 설명 직후의 암기 문장을 지우고 마지막 "So, there it is. S T L O H V."만 남겼다.
- "예문 선행 순서" 해석(D 미결) → Ji가 예문 → "the standard Korean word order goes like this" 순서를 그대로 유지했다. 반대 증거는 없으므로 잠정 확정.

**새 규칙**
- 미래 예측이나 효과 예고 문장은 현재 사실로 바꾸거나 지운다(A2).
- Disclaimer와 개요는 부정형이 아니라 긍정형 목표로 쓴다(A3).
- 속담이나 앞 표현의 callback은 원문 동사를 그대로 쓴다(look at).
- Summary는 훑기만 하고 재설명하지 않는다. Closure는 꼭 가져갈 것의 우선순위와 "헷갈리면 돌아와라"로 쓴다(A3).
- 같은 접속어로 문단을 연달아 시작하지 않는다(A4).

---

## E. 다음 초안부터 적용할 지시 (v2→v3 문서 C의 12개에 이어서)

13. 쓰고 나서 같은 의미를 둘 이상의 문장으로 말하지 않았는지 점검하고 한 문장으로 합친다.
14. 미래 예측("you'll start to...")은 쓰지 않는다. 학생이 실제로 겪을 상황만 허용한다.
15. Disclaimer와 개요는 "무엇을 하지 않는다"가 아니라 "이 레슨의 목표는 이것이다"로 쓴다. 개요에서 가리키는 대상은 그 시점에 학생이 이미 아는 것이어야 한다.
16. 강조(CAPS)는 대조가 있는 자리에만 쓴다. "very", "just ONE" 같은 장식 강조는 처음부터 쓰지 않는다. personally는 쓰지 않는다.
17. 앞에서 쓴 표현을 callback할 때 단어를 바꾸지 않는다(look at the forest).
18. 이유와 결과로 이어지는 문단은 "왜 틀렸나 → 대안 → 한 줄 요약" 순서로 짠다.
19. Summary는 3문장 안에서 소주제를 훑기만 한다. Closure는 꼭 기억할 것과 "헷갈리면 이 레슨으로 돌아와라"를 쓴다.
20. 외부 Claude나 다른 도구에 윤문을 맡길 때는 "문법, 철자, 모호한 대명사, 어색한 표현만 고치고, 강조, 연결어, 내용, 문장 수는 바꾸지 않는다"를 지시에 넣는다. 윤문 결과는 반드시 Ji 수정본과 단어 단위로 대조해 바뀐 곳을 보고한다.
21. Ji의 수정 파일을 가공할 때는 수정메모가 붙은 before 블록을 after로 교체하고, 수정메모 줄은 대사 파일에서 뺀다.
22. 대사가 바뀌면 화면 지시의 발화 단서를 전부 다시 대조한다(F6).

---

## F. 미결 사항

1. **개요의 "our example sentence"**: 예문이 나오기 전이라 학생이 어떤 문장인지 모른다. 이대로 둘지, "one example sentence"로 바꿀지 Ji가 정한다.
2. **"context first, action last"의 context**: 소주제 1의 "context"(눈치, 공유된 맥락)와 의미가 다르다. 같은 소주제 끝에서 쓰는 "setting first"로 맞출지 Ji가 정한다.
3. **"everyone says 'time and space,' not 'space and time'"**: 영어에서 "space and time"도 흔해서 반례가 나올 수 있다. 근거로 삼을지 Ji가 정한다. 이번 라운드에서는 코퍼스로 확인하지 않았다.
4. **Ji의 말투 부사(just, possibly)**: 지우기를 원하는 것이 아니라 말투로 살리는 것이 맞는지 Ji가 확인한다(A4는 추론).
5. **맛있게 gloss 이동**: 외부 Claude가 "in a way that tastes good"을 STLOHV로 옮겼다. 이 위치를 유지할지 Ji가 정한다.
6. **화면 지시(BEAT) 동기화**: v4는 대사만 있다. 발화 단서가 바뀐 BEAT를 확인했다: 2, 7, 18, 22, 26, 33, 37, 39, 40, 43, 44, 49. 특히 BEAT 18과 49의 "S T L O H V" 단서, BEAT 33의 "lesson of its own", BEAT 39의 "L-Y"와 gloss, BEAT 43의 he/she가 사라지거나 달라졌다. v4를 최종 대사로 확정한 뒤 BEAT 갱신을 별도 작업으로 한다.
7. **규칙 범위**: 1-1 한 레슨에서만 나온 규칙이다. 다음 레슨 검수에서 반복되면 확정으로 본다.
