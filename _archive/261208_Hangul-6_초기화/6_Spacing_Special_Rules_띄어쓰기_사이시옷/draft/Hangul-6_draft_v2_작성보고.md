# Hangul-6 draft v2 작성보고

**누가 무엇을 썼나**
- 대사([Hangul-6_draft_v2.md](Hangul-6_draft_v2.md))와 아래 "작성 Agent의 보고서": 맥락 없는 별도 subagent(Sonnet)가 2026-12-07에 썼다. 시험이라는 것, 대사 v1, 한국어 outline은 모른 채 썼다. 보고서는 대사를 다 쓴 뒤에 요청해서 받았고, 원문 그대로 옮겼다. 보고서 안의 "v1 초안"과 scratchpad 경로(`Hangul-6_draft.md`, `Hangul-6_outline.md`)는 각각 이 폴더의 [Hangul-6_draft_v2.md](Hangul-6_draft_v2.md)와 `outline/Hangul-6_outline_v1.md`의 상태 줄 중립 사본을 가리킨다.
- 바로 아래 "진단": 이 세션의 메인 Agent(Opus)가 보고서를 읽고 썼다(2026-12-07). 대사 본문은 아직 직접 검토하지 않았고, 보고서에 근거한 진단이다.

---

## 진단 (메인 Agent, Opus)

이 시험은 outline 언어가 대사 퀄리티를 바꾸는지 보려는 것이다. 보고서로 보면 v2와 v1의 차이에는 언어 말고도 섞인 것이 있다.

1. **점검이 얕다.** 초안을 한 번에 쓰고 다시 읽지 않았다. 청자 점검도 하지 않았고, humanizer의 "쓰고, 표시하고, 다시 쓰는" 두 단계도 하지 않고 처음부터 피해 가며 썼다. 그래서 v2는 영어 outline만의 결과라기보다 점검을 거의 거치지 않은 첫 초안이다. v1과 비교할 때 이 차이를 같이 봐야 한다.
2. **"Relation to before" 칸이 가장 쓸모 있었다고 한다.** 연결어를 이 칸에서 그대로 골랐다. 이 칸은 영어 통합 outline에서 새로 생겼다(outline_guide §6을 따름, outline2 v4에는 없었다). v2의 연결이 낫다면 영어 덕분인지 이 칸 덕분인지 갈라지지 않는다.
3. **7-1은 outline 문장 구조를 거의 그대로 옮겼다.** 조건 서술이 Ji가 정한 표현이라고 표시돼 있어서, 바꾸다 뜻이 틀어질까 봐 그대로 따랐다고 한다. 그 결과 7-1이 가장 "글 같은" 문단이 됐다. 영어 outline의 위험으로 예상한 것(outline 문장을 그대로 가져와 글말 영어가 되는 것, ji_intention 대사-2)이 실제로 난 자리다.
4. **6-3은 outline 논리가 약하다고 봤다.** "ㅎ은 짝이 없어서 ㅅ을 쓰지 않는다"를 들은 학생은 "ㅅ 뒤에 ㅎ이 오면 실제로 어떻게 읽히나"를 떠올릴 수 있다. 그런데 outline이 그 얘기를 Don't say로 막아서, 결론이 근거 없이 단언처럼 들린다고 한다. 대사 문제가 아니라 outline 논리의 문제일 수 있다.
5. **작성 Agent가 스스로 짚은 흠**
   - 5-1: "a moment ago"라고 했는데 실제로는 세 부분 앞(2-2)이다.
   - 8-2: "Remember that article?"는 질문문이다. 서술로 바꿔 보기와 어긋난다.
   - 1-1: "That changed when John Ross..."가 Ross가 변화를 일으킨 것처럼 들린다. outline은 "처음 썼다"까지만 말하므로 인과를 더한 셈이다.

---

## 작성 Agent의 보고서 (subagent, Sonnet, 원문)

# Hangul-6 대사 초안 작성 보고 (v1 초안을 쓴 Agent의 자기 기록)

대상 파일: `C:\Users\Jigyo\AppData\Local\Temp\claude\s\793391566070\scratchpad\blind\Hangul-6_draft.md`
이 보고서는 대사 가이드를 만드는 세션의 재료다. 잘 된 것보다 내가 판단한 근거와 약한 곳을 적었다.

---

## 1. 전체 접근

**순서**
1. 입력을 한 번에 병렬로 읽었다: outline, humanizer SKILL, 1-1_draft_v7_FINAL, 대사_guide_v1, ji_intention(Grep으로 "## 2. 영어 대사" 위치를 찾고 76행부터 40줄 읽음).
2. 쓰기 전에 문단별 계획을 머릿속에서만 세웠다(파일로 남기지 않았다). 방식은 outline의 문단마다 Understand를 "학생이 이해할 것"으로 보고, 그것을 Ji가 학생 한 명에게 말하는 문장으로 옮기는 것이었다. 순서는 Relation to before를 보고 문단 사이 이음을 정했다.
3. 파일을 한 번에 다 썼다(초안 1회).
4. 점검은 스크립트로 한 것(단어 수, em/en dash, curly quote)과 내 머릿속 점검(humanizer 패턴, "서술로 바꿔 보기")뿐이다. 별도 청자(lesson-listener)나 두 번째 Agent에게 대사만 들려 주는 절차는 하지 않았다. 대사_guide_v1 §9가 말하는 "쓴 Agent 혼자서는 점검을 끝낼 수 없다"를 그대로 어긴 상태다. 그래서 이 초안의 "점검했다"는 신뢰 수준이 낮다.
5. 소리 내어 읽는 점검은 실제로 하지 않았다. 문장을 쓰면서 귀로 상상한 정도다.
6. 폴더에서 한 일은 파일 하나 쓰기, 단어 수 세기, 헤더 숫자 채우기가 전부다.

**쓰면서 잡은 큰 방향**
- 톤: 1-1 FINAL처럼 Ji가 학생 옆에서 짚어 주는 구어체. 단, 이 레슨은 설명 대상이 작고 논리가 outline에서 이미 정해져 있어서 1-1보다 차분하게 썼다.
- 대사가 논리를 새로 만들지 않는다는 지시를 지키려고 outline에 없는 이유와 주장은 넣지 않으려 했다. 넣은 것은 전부 `<!-- Agent: ... -->`로 표시했다.

---

## 2. 입력마다 어떻게 썼는가

### outline (내용의 유일한 근거)
- 가져온 것: 문단 순서와 번호, 각 문단의 Understand(내용), Examples(예문, 번역, 발음), Relation to before(연결어 선택), Likely confusion(답을 대사에 넣을지), Don't say(뺄 것), Screen(대사가 다시 읽지 않을 것을 구분).
- 가져오지 않은 것: outline의 영어 문장 자체는 거의 쓰지 않았다. outline은 "학생이 이해하는 것"을 설명하는 서술이지 대사가 아니라고 해서다. 예외는 5절에서 적는다.

### 1-1_draft_v7_FINAL (톤과 퀄리티 기준)
- 가져온 것: 구어체의 거리감, 한국어는 따옴표 없이 그대로 쓰고 영어 뜻은 "..." 안에 넣는 방식, 문단을 짧게 끊는 호흡, 번호나 라벨 없이 말로 이어 가는 구성, 말하는 사람의 지금 하는 일을 알려 주는 문장("Let's go through...").
- 가져오지 않은 것: 문장과 내용(지시대로). 그리고 CAPS 강조("THIS", "MEAN")는 쓰지 않았다. 이유는 이 레슨에서 강세를 줄 자리를 outline이 짚지 않아서였는데, 사실은 내가 강세 후보를 찾아보지 않고 결정했다. 4MAT, CLEAR 주석도 쓰지 않았다(지시가 그 형식을 요구하지 않았다).
- 1-1 FINAL은 Ji가 직접 쓴 문장이 많아서 "좋은 영어"의 기준으로는 그대로 쓰기 어렵다고 판단했고, 톤과 길이감만 봤다.

### 대사_guide_v1 (판단 기준, 참고용)
- 가져온 것: §2(Ji가 학생 한 명에게 말한다. 질문과 명령은 서술로 바꿔 본다), §3(말로 자연스러운 영어, 쉬운 영어와 같지 않다. 정확한 동사), §4(연결어와 한정어가 논리와 맞는지, That's why 같은 말이 처음 하는 말에 붙지 않게), §5(문장마다 정보나 이유나 연결을 준다), §6(용어: 받침, 존댓말 같은 예외).
- 가져오지 않은 것: §1-2의 "영어 원어민 독학자 + college professor" 설정을 그대로 불러오는 일은 하지 않았다. 지시에서 이미 같은 역할을 줬고, 설정 문단을 대사에 반영하려고 따로 시간을 쓰지는 않았다. §7 CLEAR/4MAT는 쓰지 않았다. §9 청자 절차는 위에 적은 대로 못 했다. v1은 옛 가이드라 §0의 단계 순서(레슨 구성을 먼저 세운다 등)는 따르지 않았고, 이 레슨은 outline이 그 구성이라고 봤다.

### ji_intention §2 (대사-1~3)
- 대사-1: "번역하지 말고 원어민 강사가 그 자리에서 할 말로". outline의 영어 서술을 줄마다 옮기지 않으려고 했고, 문장을 새로 짰다.
- 대사-2: "글이 아니라 말". "the degree to which" 같은 written English를 피했다. 예: 7-1의 조건을 "The first word ends in a vowel, because..."처럼 말로 풀었다.
- 대사-3: Ji가 영어를 물을 때 정직하게 판단한다. 이번 작업에서는 물을 영어가 없었다.
- 읽는 범위: Read가 76행부터 40줄이라 115행까지 읽었고 "## 3. 작업 방식 그 자체"의 방식-1, 방식-2 일부가 딸려 들어왔다. 허용된 절 밖이다. 대사 쓰기에는 쓰지 않았다.

### humanizer
- 적용한 것: §1(not X but Y), §2(한 줄 마무리), §4(run-up), §5(없는 반론), §6(삼중 나열), §7(문장 시작 반복), §8(dash 0), §12(AI 단어), §19(굵은 라벨 없음). 쓰는 도중에 걸러냈다.
- 하지 않은 것: SKILL이 말하는 "초안을 쓰고, 마크하고, 다시 쓰는" 두 단계 작업은 하지 않았다. 처음부터 패턴을 피해서 쓰는 방식이라 실제로 남은 tell을 찾아 고친 기록이 없다. 파일 모드의 "전체를 다시 읽고 요약을 낸다"도 하지 않았다. voice sample(1-1 FINAL)이 dash를 쓰지 않아서 dash 0은 샘플과도 맞다.
- 일부러 남긴 contrast: 3-1의 "Spacing does matter, as the sign showed. But the standard is..."와 7-1의 "These conditions only show where a ㅅ can go. Whether one is actually there..."는 독자가 실제로 품을 오해를 다룬다고 봐서 남겼다. 6-1의 "it isn't something you use to make words of your own"은 Ji의 frame을 전하려고 남겼다. 세 곳 다 humanizer §1이 "독자가 실제로 품은 믿음이면 유지"라고 허용한 쪽으로 내가 해석한 것이다.

---

## 3. outline을 대사로 옮긴 방법

### 위층
- **Lesson core**: 문단 어디에 무엇을 놓을지의 지도로 썼다. 핵심 frame("읽는 도구이지 만드는 도구가 아니다")은 6-1 끝에서 한 번, 7-3에서 예외를 보인 뒤 한 번 다시 짚었다. 두 번 짚는 것은 outline이 "6에서 처음 말하고 7에 이어진다"고 해서다.
- **What goes in**: 문단별 내용의 정본으로 썼다. 이상규, John Ross, 독립신문의 사실은 outline에 있는 것만 말했다.
- **What stays out**: 대사에서 뺀 목록의 근거로 썼다. 특히 소리에서 철자로 가는 설명, 다른 Sino-Korean 예외, "예외는 드물다"는 말, 조사, 중국어와 일본어 비교를 쓰지 않았다. 쓰는 동안에 체크하고 마지막에 다시 대조하지는 않았다.
- **학생**: 초급이라 한글 읽기가 아직 유창하지 않다고 봤다. 그래서 한국어 단어마다 영어 뜻을 붙였고, 6-2의 빗물과 깻잎처럼 outline이 뜻을 주지 않은 단어에는 내가 뜻을 더했다. 해장국은 음식 문화를 모른다고 가정하고 풀었다.
- **용어**: tense partner, native Korean, Sino-Korean, loanword, 받침, 사이시옷을 outline 용어 칸대로 썼다. particle, marker, 조사는 쓰지 않았다. 로마자는 쓰지 않았다.
- **이 레슨의 틀(7)**: 세 가지를 지켰다. 문맥이 먼저(2-1에서 간판을 먼저 보이고 단어는 그 뒤), 글자에서 소리로(6-2, 6-3, 7-3 모두 글자를 먼저 놓고 읽는 법을 뒤에 둠), 앞 레슨에서 배운 것은 짧게 가리킨다(Hangul 1, 4, 5를 "the Hangul 4 and Hangul 5 lessons"로 한 번씩만).

### 아래층 칸
- **Understand**: 문장의 내용. 거의 모든 문단에서 이 칸의 사실을 빠짐없이 옮겼다.
- **Why now**: 문단 첫 문장을 정하는 데 썼다. 예: 1-1 끝은 "which makes you wonder..."로 2-1의 "Here's a sign that answers that"를 받게 했다. 5-1은 "But 뼈해장국 has no space in it, even though we split it..."로 4-1과 2-2 사이 긴장을 먼저 놓았다.
- **Relation to before**: 연결어를 고르는 데 썼다. Answer는 "Here's a sign that answers that", Addition은 "And"나 "Now", Contrast는 "The exception in the other direction", Restating은 "Remember that article?" 식이다. 이 칸이 가장 쓸모 있었다.
- **Examples**: 그대로 썼다. 번역과 발음은 outline에 있는 것만, 빗물과 깻잎의 뜻만 내가 더했다.
- **Screen**: 대사가 읽지 않을 것을 정했다. 연도, 기사 헤드라인, 출처, 간판의 글자, 사전 검색 결과의 한자를 말하지 않았다. 대신 화면이 맡은 것을 주석에 한 줄씩 적었다.
- **Likely confusion**: 2-3(장식인가)과 3-1(건너뛰어도 되나)은 대사에서 답했다. 5-1(무엇이 한 단어인가)도 답했다. 6-3과 7-3은 예고하거나 답했다.
- **Don't say**: 목록으로 쓰고 쓰기 전과 후에 확인하려고 했다. 쓴 뒤에 다시 대조하지는 않았다.

### outline 문장을 그대로 가져온 곳
- 이상규 관련 사실, John Ross, 독립신문, 숫자와 횟수의 분해(수 + 자, 회 + 수), 나뭇잎 풀이, 간판의 두 뜻: 말을 영어로 풀어 썼지만 내용과 순서는 outline 그대로다.
- 7-1의 조건 서술("The first word ends in a vowel... at least one native Korean... neither a loanword... starts with a consonant that has a tense partner, or ㄴ, ㅁ, an 이 sound")은 outline 문장 구조를 거의 그대로 따랐다. 이유는 outline이 "조건 서술"에 Ji가 정한 표현(outline2 v2)이라고 표시해서 바꾸다가 의미가 틀어질까 봐서다. 그 결과 7-1이 가장 "글 같은" 문단이다.
- 6-3의 "ㅎ would have no tense sound to be read as, and that's why no ㅅ is written"도 outline 논리를 따랐다. 아래 5절에서 짚는다.

---

## 4. 좋은 대사의 기준으로 내가 세운 것

문장마다 이 질문을 했다. 실제로 쓰는 중 머릿속에서 한 것이지 점검표를 파일로 남긴 것은 아니다.
1. 이 문장이 없으면 학생이 무엇을 잃는가. 아무것도 잃지 않으면 뺐다(2-1 "answers that" 같은 자리는 잃는 것이 있어서 남겼다).
2. 서술로 바꿔 볼 수 있는 질문과 명령인가. 바꿔도 학생이 스스로 결론에 닿는 과정이 안 사라지면 서술로 썼다.
3. 화면이 이미 맡은 것을 다시 읽는가. 읽으면 뺐고, 소리로 들려줘야 하는 것(발음, 한국어 단어)만 남겼다.
4. 연결어가 글자 그대로 맞는가. "That's why", "So", "But"를 Relation to before와 맞췄다. 예: 2-3의 "That's why spacing matters in Korean today"는 outline이 역사적 이유로 읽히지 말라고 해서 "today"를 붙였다. 6-3의 "that's why no ㅅ is written"은 앞 문장에서 이유를 말한 뒤에만 썼다.
5. 개념을 정확한 단어로 말하는가. 막연한 말(a thing, kind of)을 피했다. "kind of 해장국"만 outline이 "a kind of 해장국"이라 써서 남겼다.
6. 학생이 "왜 이 얘기?"를 하는가. 단어 설명 앞에 간판, 규칙 앞에 disclaimer, 예외 앞에 조건 정리를 둔 것이 이 질문의 답이다.
7. Ji 입에서 나오는 말인가. Ji의 경험은 outline이 준 것(3-1 "As a native speaker, I've felt the same way")만 썼다.

이 기준이 실제로 먹혔는지는 모르겠다. 읽는 사람이 Ji와 나 둘뿐이라 외부 청자가 없다.

---

## 5. 어려웠던 곳, outline이 모자라거나 거슬렸던 곳

**6-3 (ㅎ에 짝이 없어서 ㅅ이 안 쓰인다)**
- 이 논리가 가장 약하다고 느꼈다. "even if a ㅅ were there, ㅎ would have no tense sound to be read as"는 outline이 정한 설명이고, 소리에서 철자로 가는 설명을 쓰지 말라는 지시를 지키려고 그대로 썼다. 그런데 학생이 "ㅅ 받침 뒤에 ㅎ이 오면 실제로 어떻게 읽히나"를 떠올릴 수 있다. outline이 "any other sound change that would come from a ㅅ meeting ㅎ"를 Don't say로 막아서 답을 줄 수 없다. 대사로 풀면 "그래서 ㅅ이 안 쓰인다"는 결론이 원인 없이 단언처럼 들릴 수 있다.
- 6-3 Understand의 "ㅅ 받침 뒤 자음은 된소리로 읽힌다"는 문장은 6-2에서 읽기 규칙을 다시 가르치지 말라는 Don't say와 부딪힌다. 6-2에 "tense after 받침"을 가르치지 않고, 6-3에서 한 번 상기시키는 형태로 풀었다. 내가 고른 해법이고 outline이 그렇게 하라고 하지는 않았다.

**7-1**
- 조건이 4개이고 예시가 outline에서는 화면 몫이다. 대사에서 조건을 모두 말로 풀면 한 문단이 길고 귀에 빽빽하다. 줄이면 outline의 "gathers the conditions"를 어긴다. 줄이지 않았고, 글 같은 느낌이 남았다.
- "ㄱ ㄷ ㅂ ㅅ ㅈ"와 "ㄴ, ㅁ, 이 소리"를 소리로 읽을 때 낭독자가 어떻게 읽을지 outline에 없다. 낭독 방식(자음 이름으로 읽는지)이 정해지지 않았다.

**2-2, 2-3**
- 2-2에서 할머니와 뼈의 뜻을 말할지가 판단이 서지 않았다. Screen이 이미 뜻을 붙이므로 Show, don't tell이면 빼야 하고, 귀로만 들으면 따라가기 어렵다. 말하는 쪽을 골랐다.
- 2-3의 농담은 outline에 없다. 두 번째 뜻이 기이하다는 걸 학생이 느끼게 하려는 판단인데, Ji의 브랜드 톤에 맞는지는 모른다.

**5-1**
- "a moment ago"라고 썼는데 2-2에서 5-1까지는 3개 절 떨어져 있다. 정확하지 않은 연결이다. 4-1의 뼈해장국 한 단어 설명 때문에 놓친 곳이다.

**8-2**
- "Remember that article?"는 학생에게 하는 질문이다. 내가 따르려 한 §2(서술로 바꿔 본다)와 어긋난다. "That article puts 사이시옷 right next to spacing..."로 바꿔도 잃는 것이 크지 않은데 못 고쳤다.
- 이 문단이 "기사 소제목에 사이시옷이 있다"는 outline의 Agent 표시 근거에 기대는데, 소제목이 사이시옷을 "복잡한 것"으로 말하는 것과 disclaimer("외우지 마라")가 같은 방향인지는 outline이 확인하지 않았다. 내가 "complicated"라고 풀었다. 소제목 번역이 정확한지는 검증하지 못했다.

**1-1**
- "Later, 독립신문... eventually, spacing became an official rule"에서 연도를 빼서 시간 순서가 모호해진다. "For more than 400 years" 외에는 시간 감각이 없다. 연도를 화면에만 맡긴 선택이 귀로만 들으면 약하다.
- "That changed when John Ross..."는 Ross가 변화를 일으켰다고 말하는 것처럼 들린다. outline은 "처음 썼다"까지만 말한다. 인과를 더했을 수 있다.

**7-2, 7-3**
- 7-2에서 "the ones you're most likely to run into"는 outline의 "the ones the student will actually meet"를 옮겼지만, "다른 예외가 있다"는 암시와 "예외 수를 말하지 않는다"는 Don't say 사이가 좁다. "there are exceptions"까지만 말했다.
- 7-3의 마지막 "That's what they're for"에서 that이 가리키는 것이 모호하다.

**기타**
- "tense partner"가 outline의 용어인데 1-1 FINAL이나 다른 레슨 자료에 어떻게 나오는지는 보지 않았다. 학생이 Hangul 4에서 이 이름으로 배웠는지는 모른다.
- 사실 확인은 하지 않았다. 깻잎이 perilla leaf라는 것, 간판 뼈해장국이 pork bone이라는 것(outline에 있음), 이상규의 직함은 내 지식이나 outline에 의존한다.
- 소리 내어 읽기, 청자 점검, 두 번째 패스를 하지 않아서 문장이 어색한지 판단이 내 귀 하나에 의존한다.
- 단어 수 1,554는 공백 분리 토큰이라 한국어 단어와 영어 단어를 같은 1로 센다. 실제 낭독 시간(10.4분)은 한국어 발음 구간이 있어서 더 길 수 있다.

---

## 6. 열람한 파일 전체

내가 연 것:
1. `C:\Users\Jigyo\AppData\Local\Temp\claude\s\793391566070\scratchpad\blind\Hangul-6_outline.md` (전체)
2. `c:\vault\koreanwithji_vault\.claude\skills\humanizer\SKILL.md` (전체)
3. `c:\vault\koreanwithji_vault\02_product\lessons\Level_1\1_How_Korean_works\1-1_draft_v7_FINAL.md` (전체)
4. `c:\vault\koreanwithji_vault\_archive\261201_대사_프로세스_update\instructions\대사_guide_v1.md` (전체)
5. `c:\vault\koreanwithji_vault\02_product\02_course_creation\instructions\ji_intention.md`: Grep으로 "## 2. 영어 대사"의 줄 번호만 확인한 뒤, 76행부터 40줄(115행까지)을 읽었다. 116행 이후는 읽지 않았다. 115행까지 중 "## 3. 작업 방식 그 자체"의 방식-1, 방식-2가 포함되어 허용 절(대사-1~3) 밖을 읽은 것이다.
6. 내가 쓴 산출물 `Hangul-6_draft.md`: Write 후 Bash로 단어 수를 세고 헤더 숫자를 sed로 고쳤다. 내용을 다시 읽은 적은 없다.

허용 목록 밖에서 연 것: 없다. 단, 시스템 알림으로 `c:\vault\koreanwithji_vault\_archive\261201_대사_프로세스_update\CLAUDE.md`의 내용이 자동으로 대화에 들어왔다. 내가 연 것은 아니고 작업에 쓰지 않았다.

Hard Stop과 지시상 열지 않은 것: conversation_log, worklog, Hangul-6 레슨 폴더, 대사_guide_v2, 다른 가이드, 다른 레슨 자료, 02_product/01_raw. CLAUDE.md의 세션 시작 루틴(conversation_log 읽기)과 기록은 하지 않았다.
