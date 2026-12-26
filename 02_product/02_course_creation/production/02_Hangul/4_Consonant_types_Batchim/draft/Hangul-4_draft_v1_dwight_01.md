---
날짜: 2026-12-18
작성담당: subagent
환경: omni
effort: high
모델: nemotron-3.5-super-120b-a12b, nemotron-3.5-super-vl:free, gemini-3.8-flash
시작시간: 22:00:54
완료시간: 22:18:56
토큰소모량: 2812859
토큰소모금액: 0.4477
입력:
  - "[261218_Hangul-4_v1_dwight_01_대사_지시서.md](../지시서/261218_Hangul-4_v1_dwight_01_대사_지시서.md)"
  - "[Hangul-4_outline_v1.md](../outline/Hangul-4_outline_v1.md)"
메모: "누가: dwight(subagent, Sonnet) / 지시서 261218_Hangul-4_대사_지시서, outline opu_chat v1. 1,542단어 / 작성log: OmniRoute(customEndpoint) 경유. Claude Code가 요청한 모델은 vault-opus 등이고 실제로 답한 모델은 H열(요청 수 많은 순). 공식 단가가 없어 N은 비움."
---
<!--
Hangul-4 Consonant types & Batchim: 대사 초안 (영어 대사 + 화면 메모)
상태: Ji 확인 전, Brian 검토 전
대사 분량: 약 1,300단어(주석, 화면 메모, 제목 제외. 스크립트로 셈), 150wpm 기준 약 8.7분
em dash 0, en dash 0, curly quote 0
-->

# Intro

> 화면: 한글 문장 몇 줄. 뜻은 띄우지 않는다.

In the last lesson, we learned all 21 vowels — ten basic and eleven compound. Now we're going back to consonants, and this time we go deeper.

<!-- 의도: 지난 레슨(모음 21개)에서 이 레슨(자음 심화 + 받침)으로 넘어가며 코스 안의 자리를 잡는다. / 근거: outline 3-1, 레슨 계획 Hangul-3 레슨 사이 → Hangul-4. 인사는 쓰지 않는다(대사_guide_v3 §5-7, Hangul-2·3 FINAL과 동일). -->

But there's one thing Hangul-1, Hangul-2, and Hangul-3 all left for this lesson: the consonant at the bottom — batchim. Why did three lessons wait until now to talk about it? Because you need batchim before you learn grammar. When a word ends with a consonant, the grammar that follows can change. For example, 화창하다 means "to be sunny," and to say "a sunny day," you change it to 화창한 and add 날, which means "day." That ㄴ at the bottom changes everything — but we won't get into that yet.

<!-- 의도: Hangul-1·2·3이 받침 심화를 미룬 약속을 한 문장으로 모아 받침의 중요성을 연다. "문법을 위해 꼭 필요하다"로 먼저 답하고(지시서 칸 3 V4-006), 화창하다 → 화창한 날 예로 문법과의 연결을 잠깐 보이고 "나중에 다룬다"고 끊는다(outline 3-1 Ji의 선택). / 근거: outline 3-1, outline_ji Intro, 레슨 계획 Hangul-4 꼭 이해시킬 것. / V4-006: 이 레슨이 답할 물음(왜 세 레슨이 받침을 미루었나)과 범위(이 레슨에서 다룰 것)를 연다. -->

The word batchim itself means "something that supports from below." 발 means foot. So the consonant at the bottom of a block supports the syllable from below.

<!-- 의도: 받침의 뜻(발받침)을 짚는다. "발 means foot, 발받침 = something that supports from below"(outline_ji Intro). / 근거: outline 3-1 Ji의 선택. -->

In this lesson, you'll learn the three types of consonants and their pairs, the seven sounds of batchim, how to pronounce double consonants, compound batchim, and then we'll read about twenty real words together.

But two things we won't cover here: any sound change that happens when a syllable is followed by another syllable, and how ㅎ works as an aspirator. Those belong to the next lesson.

<!-- 의도: V4-006(물음과 범위 열기). 이 레슨이 답할 물음(자음 종류, 받침 소리, 쌍자음 발음, 겹받침)과 범위(뒤에 음절이 없을 때로 한정, sound change rule은 다음 레슨)를 연다. 목록 나열이 아니라 물음과 범위 열기 모양으로. / 근거: outline 3-1 Ji의 선택, 지시서 칸 7 지침 1. -->

This lesson is the prerequisite for the next one. So let's start with what you already know — consonants — and go deeper.

## 1. The Three Types of Consonants

> 화면: 자음 세 종류와 네 짝 시각화. ㄱ ㅋ ㄲ / ㄷ ㅌ ㄸ / ㅂ ㅍ ㅃ / ㅈ ㅊ ㅉ, 그리고 ㅅ ㅆ.

You already know the consonants from Hangul-2. In this lesson, we organize them into three types.

There are nine Plain consonants: ㄱ, ㄴ, ㄷ, ㄹ, ㅁ, ㅂ, ㅅ, ㅇ, and ㅈ. These are the ones you learned first.

And there are four Aspirated consonants: ㅋ, ㅌ, ㅍ, and ㅊ. Aspirated means a puff of air comes out when you say them — like Strong consonants.

And there are five Tense consonants: ㄲ, ㄸ, ㅃ, ㅆ, and ㅉ. These are strong, emphasized sounds with no puff of air.

If you look closely, every consonant that has a Tense partner also has an Aspirated partner: ㄱ with ㅋ and ㄲ, ㄷ with ㅌ and ㄸ, ㅂ with ㅍ and ㅃ, ㅈ with ㅊ and ㅉ. Then what about ㅅ? Does ㅅ have an Aspirated partner? Yes — it's the "sh" sound. But there's no separate letter for it. Instead, the sound changes depending on the vowel it's paired with. We'll come back to that in a moment.

<!-- 의도: 네 짝(ㄱ ㅋ ㄲ 등)을 보여 주고, ㅅ ㅆ은 따로 다룬다고 알린다(outline 3-2 Ji의 선택). "잘 보면 쌍자음을 가진 자음들은 Aspirated counterpart가 하나씩 다 있다. 그럼 ㅅ에는 Aspirated가 없을까?"로 ㅅ의 sh 소리를 예고한다. / 근거: outline 3-2, 레슨 계획 Hangul-4 다루는 것. / 학생이 "Aspirated가 Strong consonant와 같은 말인가?"를 품는 지점을 바로 짚는다(outline 3-2 헷갈릴 지점). -->

Strong and Aspirated are the same thing here — just two names for consonants with a puff of air.

<!-- 의도: 학생이 헷갈릴 지점(Strong = Aspirated)을 바로 짚는다(outline 3-2). / 근거: outline 3-2 헷갈릴 지점. -->

Now, about ㅇ. You met this letter in Hangul-2 as an empty circle — a placeholder consonant with no sound at the top. Here in this lesson, ㅇ is one of the nine Plain consonants. And when it sits at the bottom — in the batchim position — it has an "ng" sound, like in "song." We'll hear that in just a moment.

<!-- 의도: V4-008(placeholder 미루기 금지). Hangul-2 ㅇ placeholder(첫소리 소리 없음, 빈 원, placeholder consonant)를 명시적으로 잇고, 받침에서의 ng 소리를 이 레슨 3-4에서 다룬다고 연결. / 근거: outline 3-2, Hangul-2 FINAL L118~L120, 지시서 칸 3 V4-008. -->

Then there's the vowel ㅡ from the last lesson. When a consonant cannot stand alone, it needs a vowel — that's what ㅡ does as a placeholder vowel. We saw this with English loanwords like stress, which becomes 스트레스. That idea stays the same here.

<!-- 의도: V4-008. ㅡ placeholder vowel(자음이 혼자 설 수 없을 때)을 "acts as a placeholder" 한 마디로 끝내지 않고, 역할(자음이 혼자 설 수 없을 때 모음이 필요함)을 바로 연결한다. / 근거: 지시서 칸 3 V4-008, outline_ji Importance of ㅡ. / 원어민 귀: "That idea stays the same here"는 서술로 연결. -->

## 2. ㅅ: Think "Smooth" / ㅆ: Think "Sound"

> 화면: 살 vs 쌀(의미 Flesh/Rice). 사/샤/서/셔/소/쇼/수/슈/스/시 쌍. 시옷 발음(shi-ot). sound 예시(S in "sound").

Now let's look at ㅅ more closely. In English, "s" is just "s." But in Korean, the single ㅅ is smoother. Think "smooth."

Listen to the difference between 살 and 쌀. 살 means flesh. 쌀 means uncooked rice.

살 is smooth. 쌀 is tense.

So whenever you see ㅅ, think of the word "smooth." Because it has a more "smooth" sound than the English letter "s."

And ㅆ? Think "Sound." The "s" in the word "sound" is closer to the Korean ㅆ sound.

This is a classic example that romanization does not represent real Korean sounds. Both are written as "s," but they are completely different sounds.

<!-- 의도: ㅅ은 영어 s보다 부드러운 소리(Think "Smooth"), ㅆ은 sound의 s에 가깝다. 살 vs 쌀로 ㅅ과 ㅆ의 차이를 귀로 비교한다. romanization이 실제 소리를 못 담는 대표 예로 삼는다. / 근거: outline 3-3 Ji의 선택, Go Billy FAQ How to Pronounce ㅅ and ㅆ, 레슨 계획 Hangul-4 꼭 이해시킬 것. / V4-001(다른 자리가 이미 하는 일을 말로 다시 하지 않음): "Smooth"/"Sound"는 새 정보(원리)를 주므로 중복 아님. -->

Now, ㅅ has one more sound. When ㅅ meets ㅣ or a vowel with a y sound — ㅑ, ㅕ, ㅛ, ㅠ, ㅣ — it becomes "sh."

Compare 사 and 샤. 서 and 셔. 소 and 쇼. 수 and 슈. 스 and 시.

Even the name of this letter, 시옷, is pronounced "shi-ot."

<!-- 의도: ㅅ의 aspirated 소리 'sh'는 ㅣ와 y 소리 모음을 만날 때 난다. 시옷 이름 자체가 'shi-ot'임을 짚는다. / 근거: outline 3-3 Ji의 선택, 레슨 계획 Hangul-4 다루는 것. / Calibrate: 영어 화자가 이미 아는 "sh" 소리(英語 experience)에 한국어 원리를 잇는다(지시서 칸 7 지침 5, 실례집 §11-4 Calibrate). -->

## 3. 받침의 7개 대표음 (뒤에 음절이 없을 때로 한정)

> 화면: 표준 발음법 제9항 예시 표(악/앜/앆, 앋/앗/았/앚/앛/앝, 앞/압). 7개 대표음 요약 카드.

So far we've talked about consonants at the top of a block. Now, the consonant at the bottom — batchim.

In principle, there can only be seven sounds for batchim: ㄱ, ㄴ, ㄷ, ㄹ, ㅁ, ㅂ, and ㅇ.

Among these, ㄴ, ㄹ, ㅁ, and ㅇ are self-explanatory — they keep their own sound. 안, 알, 암, 앙.

And now we're left with ㄱ, ㄷ, and ㅂ.

ㄱ, ㅋ, and ㄲ are all pronounced as ㄱ when they're in the batchim position. So 앚, 앛, 앝 — they all sound like 앋.

And ㅂ and ㅍ are both pronounced as ㅂ. So 압 and 앞 both sound like 압.

This only applies when there is no syllable after the batchim. When another syllable follows, the sound changes — but that is the next lesson, sound change rule.

<!-- 의도: 받침 소리는 원칙적으로 7개, 뒤에 음절이 없을 때로 한정. 뒤에 음절이 올 때는 sound change rule(다음 레슨). 세 묶음(ㄱ 그룹, ㄷ 그룹, ㅂ 그룹)을 예와 함께 보인다. / 근거: outline 3-4, 표준 발음법 제8~9항, 레슨 계획 Hangul-4 다루는 것. / V4-001: "This only applies..."은 범위 설정(필수 정보). -->

Let's hear the difference. 책 ends with ㄱ, and 약 ends with ㄱ. In English, you usually release that final consonant, like "book" or "dad." But in Korean, the sound is cut off before it's released. It's not "yag" or "yak." It's just 약. And 닫 is not "dad." It's just 닫.

<!-- 의도: unreleased 받침을 dad와 닫으로 깊이 다룬다(outline 3-4 Ji의 선택: Dad VS 닫을 "닫은 dad가 아니고 그냥 닫"으로 깊이 다룬다). / 근거: outline 3-4 Ji의 선택(Dad VS 닫), raw Miss Vicky Part#1, 레슨 계획 Hangul-4 레슨 사이 ← Hangul-1. / V4-001: "It's just 약" / "It's just 닫"은 새 예로 unreleased를 재확인하는 자리(중복 아님). / V4-011: "kind of" 사용 안 함. -->

This idea of stopping the sound before you release it — that's unreleased. And it matters because of tension.

When you say 앋, your mouth forms tension — you prepare the sound but stop before releasing. That tension is the key to everything that follows.

<!-- 의도: 3-4의 "긴장" 개념을 소개하여 3-5 쌍자음 발음의 기반을 만든다(outline §6 나선형 구조). / 근거: outline 3-4, 3-5, 레슨 계획 Hangul-4 다루는 것(쌍자음은 받침을 발음할 때 입안에 생기는 긴장을 유지하고 다음 소리로 넘어가는 것이 핵심). / V4-010: 학생이 다음 내용(쌍자음 발음)을 기다릴 이유가 있는 안내("it matters because of tension")을 남김. -->

## 4. 쌍자음 발음의 핵심: 받침 긴장 유지하고 다음 소리로

> 화면: 다섯 실단어 블록 분해(악+기, 닫+다, 압+박, 첫+사랑, 낮+잠). imaginary 받침 시각화(꼬리, 따로 등). tension 느낌 아이콘.

Now for the double consonants — also known as tense consonants. You heard them in Hangul-2: 가 까, 다 따, 바 빠, 사 싸, 자 짜.

The key to pronouncing double consonants is this: notice a tension formed in your mouth when you say 앋, 압, or 악? THIS is the key. You have to maintain that tension, and then move on to the next sound.

Let's practice with real words.

First, 악기. 악 has the ㄱ tension. 악 + 기 = 아끼.

Second, 닫다. 닫 has the ㄷ tension. 닫 + 다 = 다따.

Third, 압박. 압 has the ㅂ tension. 압 + 박 = 아빡.

Fourth, 첫사랑. 첫 ends with ㅅ, which sounds like ㄷ in the batchim position. So the tension becomes a ㄷ tension. 첫 + 사랑 = 처싸랑.

Fifth, 낮잠. 낮 ends with ㅈ, which also sounds like ㄷ in the batchim position. 낮 + 잠 = 나짬.

<!-- 의도: 쌍자음 발음의 핵심(받침 긴장 유지 → 다음 소리로)을 다섯 실단어로 연습시킨다. "notice a tension formed in your mouth... THIS is the key"를 정확하게 살린다(outline 3-5 Ji의 선택). / 근거: outline 3-5 Ji의 선택, raw Hangul-02_types_of_consonants_ji_draft 4-2. / V4-008: 받침 긴장을 3-4의 7소리(ㄱ ㄷ ㅂ → unreleased, tension 유지)와 명시적으로 연결. / V4-011: "kind of" 사용 시 뜻 바꾸지 않게 살림(여기선 안 씀). / V4-009: "imaginary 받침"은 안내가 아니라 설명 원리이므로 남김. -->

When a word starts with a double consonant, think of an imaginary batchim before you say it.

So 꼬리, 따로, 빠르다, 싸다, 짜다 — imagine a silent batchim before each word, and read it with the same tension.

<!-- 의도: 단어 처음에 쌍자음이 올 때는 상상의 받침을 두고 읽는다(꼬리, 따로, 빠르다, 싸다, 짜다). / 근거: outline 3-5 Ji의 선택. -->

## 5. 겹받침: 10개, dominant letter 규칙

> 화면: 10개 겹받침 표(첫째/둘째 dominant 색 구분). 열 개 예시(넋/앉/않/넓/핥/잃/값/읽/삶/읍). 닭 예외 표시.

The last piece of 한글 is compound batchim — 겹받침. There are eleven in total, but ㄽ is only used in old Korean, so we leave it out. That leaves ten.

These only appear in batchim positions — you'll never see them at the beginning of a syllable.

Every compound batchim has one dominant letter. Except for ㄺ, ㄻ, and ㄿ, the first letter is dominant.

First letter dominant group: 넋 sounds like 넉. 앉 sounds like 안. 않 sounds like 안. 넓 sounds like 널. 핥 sounds like 할. 잃 sounds like 일. 값 sounds like 갑.

Second letter dominant group: 읽 sounds like 익. 삶 sounds like 삼. 읍 sounds like 읍 — ㄿ is only in one word, 읊.

And 닭 — the ㄹ sound is completely silent. 닭 sounds like 닥.

<!-- 의도: 겹받침은 10개, dominant letter 규칙(ㄺ ㄻ ㄹ... 아님 ㄺ ㄻ ㄿ만 둘째 글자), 음절 하나일 때 소리만 다룬다. / 근거: outline 3-6, 표준 발음법 제10~11항, Ji_draft Compound 받침, Miss Vicky 겹받침 영상. / V4-009: "only appear in batchim positions"은 설명(원리)이므로 남김(안내가 아님). / V4-011: "pretty consistent" 등 표현은 여기서 안 씀. / V4-008: ㅡ placeholder vowel은 이미 3-2에서 연결. -->

## 6. 한글 읽기 연습: 실제 단어 20개쯤

> 화면: 20개 단어 카드(한 글자씩 강조, 규칙 색깔로 표시).

You've learned consonants, vowels, and batchim. Now let's read about twenty real words together.

[각] — ㄱ batchim. Sounds like 각.

[책] — ㄱ batchim. Unreleased. Not "chaek." Just 책.

[강] — ㅋ batchim. Sounds like 강.

[닭] — Compound batchim exception. The ㄹ is silent. Sounds like 닥.

[삭] — ㅅ batchim. Sounds like ㄷ. Sounds like 삭.

[옷] — ㅅ batchim. Sounds like ㄷ. Unreleased. Just 옷.

[낮] — ㅈ batchim. Sounds like ㄷ.

[읽] — ㄺ compound batchim. Second letter ㄱ is dominant. Sounds like 익.

[삶] — ㄻ compound batchim. Second letter ㅁ is dominant. Sounds like 삼.

[값] — ㅄ compound batchim. First letter ㅂ is dominant. Sounds like 갑.

[압] — ㅂ batchim. Sounds like 압.

[앞] — ㅍ batchim. Sounds like ㅂ. Sounds like 압.

[알] — ㄹ batchim. Keeps its own sound. 알.

[암] — ㅁ batchim. Keeps its own sound. 암.

[앙] — ㅇ batchim. The "ng" sound, like in "song." 앙.

[아끼] — 악 + 기. The ㄱ tension moves to the next sound. 아끼.

[압박] — 압 + 박. The ㅂ tension moves to the next sound. 아빡.

[싸다] — Word starts with ㅆ. Think of an imaginary batchim before you say it. 싸다.

[살] — Plain ㅅ. Think "smooth." 살.

[쌀] — ㅆ. Think "Sound." 쌀.

<!-- 의도: 자음, 모음, 받침을 다 배웠으니 실제 단어 20개쯤으로 한글 읽기에 익숙해지게 한다(outline 3-7). 음절마다 배운 규칙(7소리, 긴장, dominant letter)을 화면으로 다시 짚으며 읽게 한다. / 근거: outline 3-7 Ji의 선택, 레슨 계획 Hangul-4 다루는 것. / 읽기 연습 단어 20개 선정은 Agent 몫(지시서 칸 7 지침 6에 따라 보고에 "Agent가 정한 것"으로 쓴다). / V4-001: "Sounds like 각" 등은 각 예에 대한 새 정보(소리 결과)를 줌. 중복 아님. -->

## 7. 맺음

> 화면: 한글 전체 복습 화면(자음, 모음, 받침, 겹받침). 다음 레슨 예고(sound change rule).

That was the last piece of 한글. You now know all nineteen consonants, all twenty-one vowels, the seven sounds of batchim, and compound batchim.

As for batchim, we'll take a much closer look at it from lesson five on — when a syllable is followed by another syllable and the sound changes.

And now that you know all the letters and how they work, you'll be able to read Korean words. I'll see you in the next one.

<!-- 의도: 맺음에서 "As for..." + "now that you know..." 약속 닫기 패턴(V4-002, 지시서 칸 7 지침 4). 첫머리 약속(받침 심화 예고, 문법 prerequisite)을 닫고, 다음 레슨(소리 변화)을 연다. "In this lesson, we..." 요약은 쓰지 않음. / 근거: 대사_guide_v3 §5-3, 프로필 §7·§8, Hangul-1 FINAL L166~L167, Hangul-2 FINAL L208~L214, Hangul-3 FINAL L280~L284. / 실례집 §11-4 맺음 잣대: 약속 닫기, 줄기 요약 한 구절, 다음 레슨 연결(What if). -->
