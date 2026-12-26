---
날짜: 2026-12-18
작성담당: subagent
환경: omni
effort: high
모델: kimi-k3.1-pro, nemotron-3-ultra-550b-a55b, step-5-preview
시작시간: 22:25:02
완료시간: 00:09:34
토큰소모량: 6868442
토큰소모금액: 5.3941
입력:
  - "[Hangul-4_draft_v1_dwight_01.md (Brian이 고친 원본)](Hangul-4_draft_v1_dwight_01.md)"
  - "[261218_Hangul-4_v1_dwight_01_대사_지시서.md](../지시서/261218_Hangul-4_v1_dwight_01_대사_지시서.md)"
  - "[Hangul-4_outline_v1.md](../outline/Hangul-4_outline_v1.md)"
메모: "누가: Brian(subagent, Opus) / dwight판(v1_dwight_01)을 Brian이 고침(B1-01~21) + 메인 최종 대조로 찾은 오류를 같은 판에서 고침. Ji 수정의 바탕 / 작성log: 메인 최종 대조 뒤 같은 판 안 수정 포함. 메인 세션이 직접 고친 몫은 빠짐. OmniRoute(customEndpoint) 경유. Claude Code가 요청한 모델은 vault-opus 등이고 실제로 답한 모델은 H열(요청 수 많은 순). 공식 단가가 없어 N은 비움."
---
<!--
Hangul-4 Consonant types & Batchim: 대사 초안 (영어 대사 + 화면 메모)
상태: Brian 수정본 v1, Ji 확인 전
예측 목록: [261218_Hangul-4_v1_dwight_01_예측.md](../self-check/261218_Hangul-4_v1_dwight_01_예측.md)
대사 분량: 1,699단어(HTML 주석, 제목, 화면 메모, 독립 마크업 줄 제외. 공백 기준 스크립트 셈), 150wpm 기준 약 11.3분
em dash 50, en dash 0, curly quote 0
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

But two things we won't cover here: the full sound change rules that happen when a syllable is followed by another syllable — consonant assimilation, nasalization, and more — and how ㅎ changes the sounds of neighboring consonants. Those belong to the next lesson. Here, we only preview how batchim tension creates double consonants (like 악기 → 아끼) as a pronunciation technique.

<!-- Brian 수정 B1-09·B1-16: sound change rule 전체는 다음 레슨으로 넘기되, 쌍자음 발음 요령은 이 레슨에서 미리 보인다고 범위를 명시한다. ㅎ은 이 레슨에서 자음의 한 종류로 분류하고, 뒤 음절의 자음에 영향을 주는 역할은 다음 레슨으로 넘긴다. / 기준: 레슨 계획 Hangul-4 레슨 사이, 대사_guide_v3 §1 층 2, raw Hangul-02_types_of_consonants_ji_draft 30~34행. / 확신: 높음. / Ji가 받을까: 예. -->

This lesson is the prerequisite for the next one. So let's start with what you already know — consonants — and go deeper.

## 1. The Three Types of Consonants

> 화면: 자음 세 종류(Plain 9 / Aspirated 5 / Tense 5)와 네 짝 시각화. ㄱ ㅋ ㄲ / ㄷ ㅌ ㄸ / ㅂ ㅍ ㅃ / ㅈ ㅊ ㅉ, 그리고 ㅅ ㅆ과 ㅎ.

You already know the consonants from Hangul-2. In this lesson, we organize them into three types.

There are nine Plain consonants: ㄱ, ㄴ, ㄷ, ㄹ, ㅁ, ㅂ, ㅅ, ㅇ, and ㅈ. These are the ones you learned first.

And there are five Aspirated consonants: ㅋ, ㅌ, ㅍ, ㅊ, and ㅎ. Aspirated means a puff of air comes out when you say them — like Strong consonants.

This classification is about ㅎ's own sound. Its effect on a neighboring consonant is a separate sound-change rule for the next lesson.

<!-- Brian 수정 B1-16: dwight판은 Aspirated를 ㅋ ㅌ ㅍ ㅊ 넷으로 적어 전체 자음이 18개가 됐다. raw Ji_draft와 한글 19개에 맞춰 ㅎ을 넣고, 자음 자체의 분류와 뒤 음절에서의 sound change 역할을 구분한다. / 기준: raw Hangul-02_types_of_consonants_ji_draft 30~34행, 대사_guide_v3 §1-1 1, 레슨 계획 코스 개요 Hangul-1(자음 19개). / 원인: 실행. / 확신: 높음. / Ji가 받을까: 예. -->

And there are five Tense consonants: ㄲ, ㄸ, ㅃ, ㅆ, and ㅉ. These are strong, emphasized sounds with no puff of air.

If you look closely, every consonant that has a Tense partner also has an Aspirated partner: ㄱ with ㅋ and ㄲ, ㄷ with ㅌ and ㄸ, ㅂ with ㅍ and ㅃ, ㅈ with ㅊ and ㅉ. Then what about ㅅ? Does ㅅ have an Aspirated partner? Yes — it's the "sh" sound. But there's no separate letter for it. Instead, the sound changes depending on the vowel it's paired with. We'll come back to that in a moment.

<!-- 의도: 네 짝(ㄱ ㅋ ㄲ 등)을 보여 주고, ㅅ ㅆ은 따로 다룬다고 알린다(outline 3-2 Ji의 선택). "잘 볼 때 쌍자음을 가진 자음들은 Aspirated counterpart가 하나씩 다 있다. 그럼 ㅅ에는 Aspirated가 없을까?"로 ㅅ의 sh 소리를 예고한다. / 근거: outline 3-2, 레슨 계획 Hangul-4 다루는 것. / 학생이 "Aspirated가 Strong consonant와 같은 말인가?"를 품는 지점을 바로 짚는다(outline 3-2 헷갈릴 지점). -->

Strong and Aspirated are the same thing here — two names for consonants with a puff of air.

<!-- Brian 수정 B1-15: "just"를 빼 같은 뜻을 더 간결하게 했다. / 기준: 대사_guide_v3 §1-1 3, §5-1. / 원인: 실행. / 확신: 중간. / Ji가 받을까: 예. -->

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

Now, ㅅ has one more sound. When ㅅ meets ㅣ or a vowel with a y sound — ㅑ, ㅕ, ㅛ, ㅠ — it becomes "sh."

<!-- Brian 수정 B1-21: y 소리 모음 목록에 ㅣ가 다시 들어가 있던 중복만 제거했다. ㅣ와 ㅑ ㅕ ㅛ ㅠ에서 sh가 난다는 Ji의 설명은 그대로다. / 기준: outline 3-3, 대사_guide_v3 §1-1 1. / 확신: 높음. / Ji가 받을까: 예. -->

Compare 사 and 샤. 서 and 셔. 소 and 쇼. 수 and 슈. 스 and 시.

Even the name of this letter, 시옷, is pronounced "shi-ot."

<!-- 의도: ㅅ의 aspirated 소리 'sh'는 ㅣ와 y 소리 모음을 만날 때 난다. 시옷 이름 자체가 'shi-ot'임을 짚는다. / 근거: outline 3-3 Ji의 선택, 레슨 계획 Hangul-4 다루는 것. / Calibrate: 영어 화자가 이미 아는 "sh" 소리에 한국어 원리를 잇는다(실례집 §11-4 Calibrate). -->

## 3. 받침의 7개 대표음 (음절이 혼자 있을 때의 출발점)

> 화면: 표준 발음법 제9항 예시 표(악/앜/앆, 앋/앗/았/앚/앛/앝, 앞/압). 7개 대표음 요약 카드.

So far we've talked about consonants at the top of a block. Now, the consonant at the bottom — batchim.

In principle, there can only be seven sounds for batchim: ㄱ, ㄴ, ㄷ, ㄹ, ㅁ, ㅂ, and ㅇ.

Among these, ㄴ, ㄹ, ㅁ, and ㅇ are self-explanatory — they keep their own sound. 안, 알, 암, 앙.

And now we're left with ㄱ, ㄷ, and ㅂ.

ㄱ, ㅋ, and ㄲ are all pronounced as ㄱ when they're in the batchim position. So 악, 앜, 앆 — they all sound like 악.

<!-- Brian 수정 B1-01: ㄱ 그룹 예시가 ㄷ 그룹 글자(앚=ㅈ, 앛=ㅊ, 앝=ㅌ)로 잘못 배치됨. outline과 표준 발음법 제9항에 따라 악/앜/앆 = 악으로 고침. / 기준: outline 3-4, 표준 발음법 제9항, 대사_guide_v3 §1-1 1, 실례집 §11-4. / 원인: 실행. / 확신: 높음. / Ji가 받을까: 예. -->

And ㄷ, ㅌ, ㅅ, ㅆ, ㅈ, and ㅊ are all pronounced as ㄷ. So 앋, 앗, 았, 앚, 앛, 앝 — they all sound like 앋.

<!-- Brian 수정 B1-02: ㄷ 그룹 규칙·예시가 통째로 누락됨. outline 3-4와 표준 발음법 제9항(ㄷ ㅌ ㅅ ㅆ ㅈ ㅊ → ㄷ)에 따라 추가. / 기준: outline 3-4, 표준 발음법 제9항, 대사_guide_v3 §1-1 3. / 원인: 기준 빈 곳. / 확신: 높음. / Ji가 받을까: 예. -->

And ㅂ and ㅍ are both pronounced as ㅂ. So 압 and 앞 — both sound like 압.

<!-- Brian 수정 B1-03: "앞 both sound like 압" 문장 구조가 어색해 "압과 앞 — both sound like 압"으로 고쳤다. / 기준: 대사_guide_v3 §1-1 1. / 원인: 실행. / 확신: 중간. / Ji가 받을까: 예. -->

These seven sounds are the starting point for reading a syllable on its own. When another syllable follows, the sound can change, and the rules for those changes are the next lesson.

<!-- Brian 수정 B1-18: "When another syllable follows, the sound changes"는 다음 음절이 오면 항상 바뀐다는 과잉 단언이고 Part 4와도 부딪혔다. 7개 대표음은 음절이 혼자 있을 때의 출발점이고, 뒤 음절에서 달라질 수 있는 규칙은 다음 레슨이라는 범위로 고쳤다. / 기준: 대사_guide_v3 §1-1 1, 레슨 계획 Hangul-4 레슨 사이 → Hangul-5. / 확신: 높음. / Ji가 받을까: 예. -->

Let's hear the difference. 책 ends with ㄱ, and 약 ends with ㄱ. In English, you usually release that final consonant, like "book" or "dad." But in Korean, the sound is cut off before it's released. It's not "yag" or "yak." It's just 약. And 닫 is not "dad." It's just 닫.

<!-- 의도: unreleased 받침을 dad와 닫으로 깊이 다룬다(outline 3-4 Ji의 선택: Dad VS 닫을 "닫은 dad가 아니고 그냥 닫"으로 깊이 다룬다). / 근거: outline 3-4 Ji의 선택(Dad VS 닫), raw Miss Vicky Part#1, 레슨 계획 Hangul-4 레슨 사이 ← Hangul-1. / V4-001: "It's just 약" / "It's just 닫"은 새 예로 unreleased를 재확인하는 자리(중복 아님). -->

This idea of stopping the sound before you release it — that's unreleased. And it matters because of tension.

When you say 악, your mouth forms tension — you prepare the sound but stop before releasing. That tension is the key to everything that follows.

<!-- 의도: 3-4의 "긴장" 개념을 소개하여 3-5 쌍자음 발음의 기반을 만든다(outline §6 나선형 구조). / 근거: outline 3-4, 3-5, 레슨 계획 Hangul-4 다루는 것. -->

## 4. 쌍자음 발음의 핵심: 받침 긴장 유지하고 다음 소리로

> 화면: 다섯 실단어 블록 분해(악+기, 닫+다, 압+박, 첫+사랑, 낮+잠). imaginary 받침 시각화(꼬리, 따로 등). tension 느낌 아이콘.

Now for the double consonants — also known as tense consonants. You heard them in Hangul-2: 가 까, 다 따, 바 빠, 사 싸, 자 짜.

The key to pronouncing double consonants is this: notice a tension formed in your mouth when you say 악, 압, or 앋? THIS is the key. You have to maintain that tension, and then move on to the next sound.

Let's practice with real words.

First, 악기. 악 has the ㄱ tension. 악 + 기 = 아끼.

Second, 닫다. 닫 has the ㄷ tension. 닫 + 다 = 다따.

Third, 압박. 압 has the ㅂ tension. 압 + 박 = 아빡.

Fourth, 첫사랑. 첫 ends with ㅅ, which sounds like ㄷ in the batchim position. So the tension becomes a ㄷ tension. 첫 + 사랑 = 처싸랑.

Fifth, 낮잠. 낮 ends with ㅈ, which also sounds like ㄷ in the batchim position. 낮 + 잠 = 나짬.

<!-- 의도: 쌍자음 발음의 핵심(받침 긴장 유지 → 다음 소리로)을 다섯 실단어로 연습시킨다. "notice a tension formed in your mouth... THIS is the key"를 살린다(outline 3-5 Ji의 선택). / 근거: outline 3-5 Ji의 선택, raw Hangul-02_types_of_consonants_ji_draft 4-2. / V4-008: 받침 긴장을 3-4의 7소리와 명시적으로 연결. -->

When a word starts with a double consonant, think of an imaginary batchim before you say it.

So 꼬리, 따로, 빠르다, 싸다, 짜다 — imagine a silent batchim before each word, and read it with the same tension.

<!-- 의도: 단어 처음에 쌍자음이 올 때는 상상의 받침을 두고 읽는다(꼬리, 따로, 빠르다, 싸다, 짜다). / 근거: outline 3-5 Ji의 선택. -->

<!-- Brian 수정 B1-04: 다섯 예는 받침 긴장을 유지해 쌍자음을 발음하는 요령으로만 제시하고, 이 현상의 이름과 전체 sound change 규칙은 다음 레슨으로 넘겼다. Intro B1-09에서 미리보기 범위를 명시하고 Part 3 B1-18에서 "can change"로 과잉 단언을 바꿨으므로, Part 4 본문에는 consonant assimilation이라는 새 문장을 더하지 않기로 했다. / 기준: 레슨 계획 Hangul-4 레슨 사이 → Hangul-5, 대사_guide_v3 §1 층 2, §5-2. / 확신: 높음. / Ji가 받을까: 예. -->

## 5. 겹받침: 10개, dominant letter 규칙

> 화면: 10개 겹받침 표(첫째/둘째 dominant 색 구분). 예시(넋/앉/않/넓/핥/잃/값/닭/읽/삶/읊). 닭은 ㄺ의 둘째 글자 dominant 예로 표시.

The last piece of 한글 is compound batchim — 겹받침. There are eleven in total, but ㄽ is only used in old Korean, so we leave it out. That leaves ten.

These only appear in batchim positions — you'll never see them at the beginning of a syllable.

Every compound batchim has one dominant letter. Except for ㄺ, ㄻ, and ㄿ, the first letter is dominant.

First letter dominant group: 넋 sounds like 넉. 앉 sounds like 안. 않 sounds like 안. 넓 sounds like 널. 핥 sounds like 할. 잃 sounds like 일. 값 sounds like 갑.

Second letter dominant group: 닭 sounds like 닥. 읽 sounds like 익. 삶 sounds like 삼. In 읊, the only common word with ㄿ, the second letter ㅍ is dominant. And since ㅍ is pronounced as ㅂ in batchim, 읊 sounds like 읍.

<!-- Brian 수정 B1-11·B1-17·B1-20: ㄿ는 ㄹ+ㅍ이고, 둘째 글자 ㅍ이 dominant다. 남은 ㅍ이 받침 대표음 ㅂ으로 발음되어 읊이 읍 소리가 난다. 첫 Brian 수정에서 "Second letter ㅂ"이라고 한 것을 바로잡았다. 닭은 예외가 아니라 ㄺ의 둘째 글자 ㄱ이 dominant인 규칙 예이므로 second dominant 그룹 안에 넣었다. / 기준: 표준 발음법 제11항(특히 217~222행), raw Miss Vicky 겹받침 27~35행, 대사_guide_v3 §1-1 1. / 확신: 높음. / Ji가 받을까: 예. -->

## 6. 한글 읽기 연습: 실제 단어 20개쯤

> 화면: 22개 항목·23개 단어 카드(살·쌀은 한 쌍으로 구성, 한 글자씩 강조, 규칙 색깔로 표시).

You've learned consonants, vowels, and batchim. Now let's read about twenty real words together — twenty-two items, twenty-three words.

[책] — ㄱ batchim. Unreleased. Just 책.

[부엌] — ㅋ batchim. Sounds like ㄱ, so 부엌 becomes 부억.

[밖] — ㄲ batchim. Also sounds like ㄱ, so 밖 becomes 박.

[옷] — ㅅ batchim. Sounds like ㄷ, so 옷 becomes 옫.

<!-- Brian 수정 B1-08: "ㅅ batchim. Sounds like ㄷ"를 소리 규칙과 실제 읽기 결과가 드러나는 문장으로 고쳤다. / 기준: 표준 발음법 제9항, 대사_guide_v3 §1-1 1. / 확신: 높음. / Ji가 받을까: 예. -->

[낮] — ㅈ batchim. Sounds like ㄷ, so 낮 becomes 낟.

[꽃] — ㅊ batchim. Sounds like ㄷ, so 꽃 becomes 꼳.

[앞] — ㅍ batchim. Sounds like ㅂ, so 앞 becomes 압.

<!-- Brian 수정 B1-07: "Sounds like ㅂ. Sounds like 압."의 반복을 소리 규칙과 읽기 결과가 이어지는 한 문장으로 고쳤다. / 기준: 대사_guide_v3 §1-1 3. / 확신: 높음. / Ji가 받을까: 예. -->

[밥] — ㅂ batchim. Unreleased. Just 밥.

[물] — ㄹ batchim. Keeps its own sound. 물.

[선물] — ㄴ in 선, ㄹ in 물. Both keep their own sounds. 선물.

[잼] — ㅁ batchim. Close your lips and stop. 잼.

[강] — ㅇ batchim. The "ng" sound, like in "song." 강.

<!-- Brian 수정 B1-05: 강의 받침은 ㅋ이 아니라 ㅇ(ㄱ+ㅏ+ㅇ)이다. ng 소리 설명으로 고쳤다. / 기준: 한글 음절 구조, 대사_guide_v3 §1-1 1, Hangul-2 FINAL ㅇ 받침. / 원인: 실행. / 확신: 높음. / Ji가 받을까: 예. -->

[한국] — ㄴ in 한 and ㄱ in 국. The ㄴ keeps its sound; the ㄱ is unreleased. 한국.

[닭] — ㄺ compound batchim. Second letter ㄱ is dominant, so 닭 becomes 닥.

<!-- Brian 수정 B1-13·B1-20: dwight판의 "Compound batchim exception"을 처음에는 유지하려 했으나, ㄺ의 둘째 글자 ㄱ이 dominant인 규칙 예이므로 예외 표시를 없앴다. / 기준: 표준 발음법 제11항, raw Miss Vicky 겹받침 27~35행. / 확신: 높음. / Ji가 받을까: 예. -->

[삶] — ㄻ compound batchim. Second letter ㅁ is dominant, so 삶 becomes 삼.

[값] — ㅄ compound batchim. First letter ㅂ is dominant, so 값 becomes 갑.

[살 / 쌀] — Plain ㅅ in 살: think "smooth." Tense ㅆ in 쌀: think "Sound."

[악기] — 악 has the ㄱ tension. 악 + 기 = 아끼.

[닫다] — 닫 has the ㄷ tension. 닫 + 다 = 다따.

[압박] — 압 has the ㅂ tension. 압 + 박 = 아빡.

[첫사랑] — 첫 ends with ㅅ, which sounds like ㄷ, so the tension becomes ㄷ. 첫 + 사랑 = 처싸랑.

[낮잠] — 낮 ends with ㅈ, which also sounds like ㄷ. 낮 + 잠 = 나짬.

<!-- Brian 수정 B1-06·B1-19: [삭]은 실제 낱말로 쓰기 어려운 항목이라 빼고, [압]·[읽]·[아끼]처럼 독립 단어가 아니거나 이미 변한 발음만 제시한 항목도 실제 단어 형태로 다시 구성했다. raw Miss Vicky 받침 영상의 책, 부엌, 밖, 옷, 낮, 꽃, 앞, 밥, 물, 선물, 잼, 한국과 Ji가 정한 닭, 삶, 값, 다섯 쌍자음 예, 살/쌀을 대조해 22개 실단어로 맞췄다. 각 항목의 글자 구성·받침·대표음·설명을 표준 발음법 제8~11항과 대조했다. / 기준: outline 3-7 "실제 단어 20개쯤", raw Miss Vicky Part#1 23~59행, 표준 발음법 제8~11항. / 확신: 높음. / Ji가 받을까: 예. -->

## 7. 맺음

> 화면: 한글 전체 복습 화면(자음, 모음, 받침, 겹받침). 다음 레슨 예고(sound change rule).

That was the last piece of 한글. You now know all nineteen consonants, all twenty-one vowels, the seven sounds of batchim, and compound batchim.

As for batchim, we'll take a much closer look at it from lesson five on — when a syllable is followed by another syllable and the sound changes.

And now that you know all the letters and how they work, you'll be able to read Korean words. I'll see you in the next one.

<!-- 의도: 맺음에서 "As for..." + "now that you know..." 약속 닫기 패턴(V4-002, 지시서 칸 7 지침 4). 첫머리 약속(받침 심화 예고, 문법 prerequisite)을 닫고, 다음 레슨(소리 변화)을 연다. "In this lesson, we..." 요약은 쓰지 않음. / 근거: 대사_guide_v3 §5-3, 프로필 §7·§8, Hangul-1 FINAL L166~L167, Hangul-2 FINAL L208~L214, Hangul-3 FINAL L280~L284. / 실례집 §11-4 맺음 잣대: 약속 닫기, 줄기 요약 한 구절, 다음 레슨 연결(What if). -->

---

<!-- Brian 수정 요약: 첫 검토 B1-01~15에 이어 메인 최종 대조에서 B1-16~21을 같은 v1에 반영했다. B1-11·12·13·14의 첫 처리는 B1-17·19·20의 최종 처리로 대체했다. 19개 자음(Plain 9 + Aspirated 5 + Tense 5), ㄿ의 ㅍ dominant→ㅂ 대표음, 닭의 ㄺ 규칙, 22개 실단어를 맞췄다. -->