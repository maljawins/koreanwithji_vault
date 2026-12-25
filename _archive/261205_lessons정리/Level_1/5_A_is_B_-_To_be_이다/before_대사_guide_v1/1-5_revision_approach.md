# 1-5 수정본(revision 1) 작업 접근 기록

대상 파일: [1-5_conti_script_revised.md](1-5_conti_script_revised.md)
작업일: 2026-11-16
작업 전 상태: Ji가 초안 v2([1-5_conti.md](1-5_conti.md))를 고친 수정본. 대사 일부는 Ji가 다시 쓴 영어였고, 일부는 한국어 설명이었다. 화면 지시와 주석은 v2 그대로였다.
초안 v2의 제작 기록: [1-5_approach.md](1-5_approach.md) (이번 작업으로 갱신하지 않음)

Ji의 요청은 두 번에 걸쳐 들어왔다.
1. Ji가 고친 대사의 영어를 다듬고, 한국어 설명을 자연스러운 영어로 옮긴다. equal sign 부분은 "think of it as" 없이 앞뒤가 맞게 살린다.
2. (작업 중 추가) 화면 지시와 주석도 수정된 대본에 맞춘다. 화면 지시를 고칠 때는 technical-video-script 스킬을 쓴다.

---

## 1. 작업 순서

| 순서 | 한 일 | 이유 |
|---|---|---|
| 1 | v2와 수정본을 diff로 비교하고, 수정본 전체를 읽었다 | Ji가 고친 곳을 빠짐없이 찾기 위해서다. 폴더 안의 1-5_conti.md도 v2 원본과 이미 몇 곳이 달라서(201, 209행 등), 그 파일만 기준으로 삼지 않고 Agent가 쓴 v2 원문과 직접 대조했다 |
| 2 | 대사만 고쳤다(번역, 영어 다듬기) | 첫 요청 범위가 대사였다 |
| 3 | 남은 한국어 문장, em dash, 곡선 따옴표, 단어 수를 스크립트로 셌다 | instruction §7 8단계 검증 |
| 4 | technical-video-script 스킬을 불러와 화면 지시를 고쳤다 | Ji의 추가 요청 |
| 5 | 대사가 크게 바뀐 §5는 화면 지시를 새로 짰고, 나머지는 타이밍 단어와 주석만 맞췄다 | §5는 BEAT와 대사의 짝이 무너져 있었고, 다른 곳은 단어만 어긋나 있었다 |
| 6 | 모든 "~ 발화 시" 타이밍 단어가 대사에 실제로 있는지 스크립트로 전수 확인했다 | instruction §6 "대사를 고치면 그 단어를 기준으로 삼은 화면 지시도 같이 고친다" |
| 7 | 머리 주석의 분량과 상태를 실측으로 갱신했다 | 수치 검증(CLAUDE.md §7) |

---

## 2. 대사: Ji 원문과 바꾼 결과

수정 전 Ji 원문은 이 표에만 남는다(1-4 approach §8-2와 같은 이유).

### 2-1. 한국어를 영어로 옮긴 곳

| 위치 | Ji 원문 | 결과 | 판단 |
|---|---|---|---|
| §1 에 (BEAT 6) | Lesson one에서는 "에"가 time을 mark 한다고 알려줬지만 사실은 "에"가 place를 mark할 때도 있어. Level 3에서 자세히 알아볼테니 지금은 그냥 "at"이라고만 알아둬. | In lesson 1-1, I told you that 에 marks time, but it can actually mark a place, too. We'll look at that in detail in level 3, so for now, just read it as "at." | "알아둬"를 "read it as"로 옮겼다. BEAT 6의 타이밍 단어("just read it as "at"")를 그대로 쓸 수 있고 뜻도 같다 |
| §1 끝 (BEAT 8) | 자, 이렇게 "이다"는 영어의 "be"가 가질 수 있는 여러 뜻 중의 하나일 뿐이야, where it basically means "equal sign." | So 이다 covers just one of the many meanings "be" has in English. Basically, it's the equal sign in A = B. | 아래 §3 |
| §5 전체 | marker 이름, 영어에 없는 개념, level 1 초반이라 간단히, 받침 규칙, 성함이를 쓰는 이유, 성함은의 뉘앙스, 키워드 두 개 | 파일의 §5 대사 | 아래 2-3 |

### 2-2. Ji가 쓴 영어를 다듬은 곳

| Ji 원문 | 결과 | 이유 |
|---|---|---|
| This time, "I" is 나. You don't have to lower yourself when you speak in casual speech. | This time, "I" is 나, because you don't need to lower yourself in casual speech. | 두 문장의 인과를 because로 이었다. "speak in casual speech"는 speak이 겹친다 |
| Now, you can use 이다 to introduce yourself. Before that, though, let's first talk about... | ...But first, let's talk about... | before that, though, first가 같은 뜻으로 세 번 겹쳤다 |
| 뭐, "what", plus 이다 | 뭐, "what," plus 이다 | 미국식 문장부호(쉼표는 따옴표 안) |
| like at party | like at a party | 관사 |
| or to a customer because it can... | or to a customer, because it can... | 이유절 앞 쉼표 |
| from the numbers section but the more polite way | from the numbers section, but the more polite way | 등위접속 앞 쉼표 |
| you'd say 저는 native number + 살이에요 | you'd say 저는, then the native Korean number, then 살이에요 | "+"는 소리 내어 읽을 수 없다. §4 첫 문장("it's 제 이름은, then your name, then 이에요 or 예요")과 같은 틀로 맞췄다 |
| In lesson one, I briefly explained... | In lesson 1-1, I briefly explained... | 레슨 번호 표기를 파일 전체와 통일 |
| “interchangeable,” / “correct” | "interchangeable," / "correct" | 곡선 따옴표를 곧은 따옴표로(anti-slop §6) |
| But they do not have the same meaning. | But they don't mean the same thing. | 말할 때의 축약형 |
| So the first one focuses on the information ABOUT James. So this answers... | So the first sentence gives you information ABOUT your name, which means it answers... | So 두 번 연속을 하나로. ABOUT의 대상은 아래 §4 |
| So the second sentences EMPHASIZES James making it sound like... | So the second sentence puts the emphasis on 제 이름, "my name." It sounds like... | 복수형 오타(sentences). 강조 대상은 아래 §4 |
| like "MY name is James, no one else's." | like "MY name is James, not anyone else's." | 더 자연스러운 구어 |
| 제 이름*은*, 저*는* 스물 다섯살이에요 | 저*는* 스물다섯 살이에요 | 맞춤법(수와 단위 띄어쓰기). Ji의 이탤릭 강조는 유지 |

그대로 둔 Ji 표현: "It's not grammatically wrong to use 나 instead, but it can sound A LITTLE rude"(대문자는 낭독 강세), "And here, we're using 성함 since we're asking ABOUT the other person's name.", "Let's look at the first one."

### 2-3. §5 번역에서 내린 판단

| Ji 원문 | 결과 | 판단 |
|---|---|---|
| 좀 전에 ... "이/가"는 "subject marker"라고 하는 particle이야. 반면에 ... "은/는"은 "topic marker"라고 하는 particle이야. | The 이 and 가 you saw after 성함 and 나이, in ..., are a particle called the "subject marker." The 은 and 는 after 이름 and 저, in ..., are a different particle, called the "topic marker." | "반면에"를 on the other hand로 옮기면 대비가 과하다. 두 marker를 처음 소개하는 자리라 "a different particle"로 구분만 했다 |
| 영어로 딱 한마디로 정의를 하는것 자체가 불가능해 | there's no way to sum up ... in a few English words | "한마디"는 one word보다 a few words가 영어에서 자연스럽다 |
| 이번 레슨에서는 ... 아주 간단하게만 알려주도록 하고 자세한 심화 내용은 Level 2 lesson 1에서 | I'm only going to give you a very simple version ... We'll go into the details in lesson 2-1. | 레슨 번호 표기 통일 |
| 일단 그전에 ... 알아차렸겠지만 | Before we get to that, though, as you may have noticed | "그전에"는 바로 앞 문장의 "차이점 설명"을 가리킨다 |
| 받침 뒤에는 "은", 모음 뒤에는 "는" 규칙 설명 + 예문 두 줄 (이/가도 같음) | It's 은 after a 받침 and 는 after a vowel, like in ... And it's 이 after a 받침 and 가 after a vowel, like in ... | Ji의 "규칙 설명" 메모를 대사로 풀고, 아래에 적힌 예문을 like in으로 문장 안에 넣었다 |
| 자 그럼 "성함이 어떻게 되세요?"에 이를 써주는 이유는 뭐냐면 ... | The 이 in 성함이 어떻게 되세요? works the same way. When you ask for someone's name, ... | "이유는 뭐냐면"을 그대로 옮기면 스스로 묻고 답하는 문장이 된다(anti-slop Tier A). 앞 문단의 원리를 질문에 적용하는 연결로 바꿨다 |
| 마치 성별, 나이, 전화번호와 같은 다른 정보는 다 알려줬는데 이름만 쏙 빼고 말해준것 처럼 | as if they'd already told you everything else, like their gender, age, and phone number, and only left out their name | 뜻 그대로 |
| 아직은 이런 미묘한 뉘앙스 차이가 어렵게 들리겠지만 더 많이 들을수록 익숙해질거야 | This is a subtle difference, and English doesn't have anything like it, so it may sound tricky this early in level 1. The more you hear it, the more natural it'll feel. | "I know this sounds hard"처럼 학생 감정을 앞서 달래는 꼴(1-4 approach §8-3 #13)을 피하려고, 어려운 이유(영어에 없음)를 사실로 말하는 문장으로 옮겼다 |
| topic marker의 키워드는 "ABOUT" subject marker의 키워드는 "focus on the subject" | just remember one keyword for each: ABOUT for the topic marker, and "focus on the subject" for the subject marker | Ji의 키워드 두 개를 바꾸지 않았다 |

---

## 3. equal sign 문장

Ji 지시: "think of it as"를 쓰지 않고, 앞뒤가 맞는 자연스러운 영어로 살린다.

- 앞 문장은 Ji의 한국어 뜻("이다는 be가 가질 수 있는 여러 뜻 중 하나일 뿐")을 옮겼다. §1 전체가 "be는 여러 일을 하고 한국어는 각각 다른 단어를 쓴다"를 보여 준 뒤라 결론으로 이어진다.
- 뒷 문장 "Basically, it's the equal sign in A = B."는 이다를 다른 것에 빗대지 않는다. 화면의 A = B 기호를 이름으로 가리킬 뿐이라 patronising analogy("think of it as")에 걸리지 않는다.
- "equal sign"이라는 말을 남겨 BEAT 8의 타이밍(= 기호가 커지는 순간)을 유지했다.

---

## 4. Ji 원문의 논리를 바꾼 곳 (Ji 확인 대기)

| Ji 원문 | 결과 | 이유 |
|---|---|---|
| focuses on the information ABOUT James | gives you information ABOUT your name | 은이 붙은 말은 "제 이름"이다. 2-1 example의 리사는(= 리사에 대한 정보)과 같은 틀로 보면 대상은 "제 이름"이다 |
| EMPHASIZES James | puts the emphasis on 제 이름, "my name" | 이가 붙은 말도 "제 이름"이다. 같은 문장의 "MY name is James, not anyone else's"도 강조가 my name에 있다. 화면 지시(BEAT 30)도 "제 이름"이 커지도록 맞췄다 |

Ji의 화면 지시 수정본은 "제임스"가 커지게 되어 있었다. 이 판단이 Ji 의도와 다르면 대사와 BEAT 29·30을 함께 되돌려야 한다.

---

## 5. 화면 지시와 주석

### 5-1. technical-video-script 스킬에서 가져온 것과 가져오지 않은 것

가져온 것:
- 한 BEAT에는 생각 하나만 담는다. §5의 대사 열네 문단을 BEAT 열 개(25~34)로 나눴다.
- 화면 글자는 라벨이나 짧은 구절로만 쓰고, 대사를 그대로 옮기지 않는다. 대사는 화면을 설명하고, 화면은 대사를 받아 적지 않는다. 예: BEAT 27 칸 제목은 "받침 + 은 / vowel + 는"까지만.
- 글자가 떠오르는 것보다 상태가 바뀌는 애니메이션으로 지시한다. 예: BEAT 25에서 이/가가 문장에서 떠올라 "subject marker" 라벨로 모이고, BEAT 28의 빈 말풍선을 BEAT 29·30이 채운다.

가져오지 않은 것:
- 2열 표(Visual / Narration) 형식, starting state, 예상 초, core/cuttable 표시, 챕터 목록, 녹화 brief. 이 vault의 콘티 형식은 instruction §6과 1-4 수정본이 정본이라 형식은 바꾸지 않았다. cut 목록과 챕터는 Ji가 요청하지 않았다.
- deictic 금지("As you can see" 등). 이 레슨은 학생이 화면을 본다고 전제한다(1-4 approach §8-3 #3, instruction 규칙 1). 스킬 기준과 반대이므로 vault 규칙을 따랐다.
- 6분 미만 분할 권고. 실측(약 11분 50초)만 보고하고 나누지 않았다. 분할은 Ji가 정한다.

### 5-2. §5를 새로 짠 이유

수정본 §5는 대사와 BEAT의 짝이 무너져 있었다.
- 옛 BEAT 25(두 칸 표)가 한국어 대사 앞에 있었고, BEAT 26(Ji 화면)·27·28은 따라오는 대사가 없었다.
- BEAT 27은 "제임스"와 "미국 사람"이 섞인 지시였고, 주석 하나는 지워진 리사 예문을 설명하고 있었다.

새 구성 (BEAT 번호: 대사 내용):
25 marker 이름 → 26 영어에 없는 개념, 2-1 안내(Ji 화면) → 27 받침 규칙 → 28 두 문장은 문법상 둘 다 맞지만 다른 질문에 답한다 → 29 topic(ABOUT) → 30 subject(focus) → 31 자기소개에는 topic → 32 성함이 → 33 성함은(빈 이름 칸이 있는 프로필 카드) → 34 키워드 카드(Ji 화면).

### 5-3. 그 밖에 맞춘 곳

| BEAT (새 번호) | 어긋난 것 | 고친 것 |
|---|---|---|
| 8 | 주석이 "equal sign 비유를 남겼다, Ji 확인 필요" | Ji 결정으로 바꾼 사실을 적고, "one of the many meanings" 시점에 세 영어 문장 중 하나만 남는 화면을 추가 |
| 12 | 타이밍 "Using 나 instead" | Ji 대사에 맞춰 "use 나 instead" |
| 17 | 타이밍 "asking about" | 대사의 대문자 그대로 "asking ABOUT" |
| 18 | Ji가 지운 "You need both"에 화면 분할이 걸려 있었음 | "But you'd never say it"으로 옮김. 주석에 Ji가 두 조건을 예시로 묶었다고 적음 |
| 21 | Ji가 지운 "lesson 1-6"에 꼬리표가 걸려 있었음 | "의 means" 시점의 화면 꼬리표로만 남김(말로 하지 않고 화면으로 보여 줌). 주석도 수정 |
| 23 | 대사가 "저는, then the native Korean number, then 살이에요"로 바뀜 | 빈칸 틀 "저는 [native number] 살이에요"를 먼저 띄우고 예문이 채워지게 |
| 33 | 타이밍 "성함은 어떻게 되세요?"가 대사의 이탤릭(성함*은*) 때문에 글자가 일치하지 않음 | "If you said"로 |
| 35~40 | §5가 BEAT 6개 늘어남 | §6과 Closure를 다시 매김 |
| 머리 주석 | 상태 "초안 v2", 약 1,520단어, BEAT 34 | revision 1, 약 1,770단어(약 11분 50초), BEAT 40(Motion Graphic 32, Ji 화면 5, B-roll 2, Image 1) |

---

## 6. 검증

- 남은 한국어 설명 문장: 0 (스크립트로 확인, 예문 제외)
- em dash 0, 곡선 따옴표 0
- 타이밍 단어: 전 BEAT의 "~ 발화 시" 인용구가 해당 BEAT 대사에 글자 그대로 있는지 스크립트로 확인. 처음에 2곳(BEAT 17, 33)이 어긋나서 고친 뒤 0
- BEAT 번호 1~40 빈 번호 없음
- 단어 수: HTML 주석, 화면 지시, 제목을 빼고 셌다
- 남은 "리사" 표기는 BEAT 28 주석 한 곳뿐이다. 리사 예문을 이 레슨 문장으로 바꿨다는 기록이라 남겼다

---

## 7. 이번 작업에서 얻은 관찰

- Ji가 대사를 한국어로 적어 둔 곳은 대체로 새 내용이 들어간 곳이었다. 번역만으로 끝나지 않고 화면 지시를 새로 짜야 하는 경우가 많다. 다음부터는 대사 번역 요청을 받을 때 화면 정합도 같이 할지 처음에 묻는 편이 낫다.
- Ji 문장 가운데 스스로 묻고 답하는 꼴("이유는 뭐냐면")과 감정을 달래는 꼴("어렵게 들리겠지만")은 번역할 때 anti-slop에 걸리기 쉽다. 뜻은 살리고 문장 꼴만 바꿨다.
- 스킬과 vault 규칙이 부딪힌 곳(deictic 금지, 6분 분할)은 vault 규칙을 따랐다. instruction_v1 §5·§6에 "외부 스킬과 부딪히면 vault 규칙이 우선"이라는 한 줄이 있으면 다음 작업에서 다시 판단할 필요가 없다(수정하지 않음, 제안만).
