# 2단계: 실패 원인 진단 (2026-11-18, Ji 검토 전)

## 결론
품질 문제를 "에이전트의 글쓰기" 문제로 정의한 것 자체가 root cause다.
Ji 기준 1~5(핵심 틀, 흐름 판단, 학생 위치, 뺄 것·느끼게 할 것, 원어민 관점)는 Ji 머릿속 판단이고, 대부분 레슨에서 어떤 입력에도 적혀 있지 않다.
지금까지의 모든 시도는 지침·문체 도구·단계를 바꿔 에이전트가 이 판단을 "대신 만들어 내게" 하려 했다.

## 모든 시도에 깔린 공통 전제 3개
- P1. 문제는 에이전트의 쓰기 능력·지침·문체에 있다.
  근거: 261015 humanizer·get-to-the-point, 261111 Writing Style+humanizer+anti-slop+style_guide, Gemini "체크리스트 지옥", 1-5 v3 진단 "실행상 실패", draft_quality 계획 "집필·검수 분리". 모두 집필 단계 안.
- P2. Ji 입력은 0에 가까워야 한다 ("레벨-레슨 대사 작성해줘" 한 번, 대사quality_control 10/24).
  근거: 261114 "앞으로 Ji는 outline_ji를 쓰지 않음" -> 판단이 들어올 유일한 통로를 닫음.
- P3. Ji의 수정은 규칙으로 바꿔 저장한다.
  근거: 1-4 문답 -> instruction_v1 규칙. Ji 261114 21:04 "규칙은 표면 워딩이라 충돌·부자연스러움 우려", "규칙으로 만들지 말 것" 반복.

## 원인별 진단
R1. 입력 결손 (확신 높음)
- Ji 피드백 대부분이 설계 판단: 1-4 문답 16개 중 문장 표현은 3개. 1-3 피드백 txt 거의 전부 설계.
- V8 주제 칼럼은 "무엇을 다룰지" 목록. 틀(영어와 다른 지점)이 있는 건 1-5, 1-9 등 일부.
- Ji 10/24: Ji_draft·brainstorm 메모 수준, range_set은 agent가 정함, "내 의도를 유추해서 작업하다 보면 방향이 안 맞음".
- 안 고치면: 어떤 문체 개선도 Intro·구조를 Ji가 다시 쓰는 일을 못 없앤다.

R2. 역할 분담 역전 (확신 높음)
- 에이전트=저자(자료에서 내용을 뽑아 다 다룸), Ji=편집자(갈아엎음). 1-3 Claude v2: 쓰임 6개·기능 4개 나열 -> Ji가 "외우지 말고 클립으로". 1-10 "One says/The other says" 35회.
- 반대 방향은 잘 됨: Ji 글을 가볍게 옮기고 다듬을 때 (1-1_conti -> v2 최종본 채택, 1-4 revision -> v2). 실패는 과하게 다듬을 때(2-1_conti -> Ji가 원문 복원 지시).
- Ji는 판단을 한국어·한영 혼용으로 빠르게 씀 (2-1 revised, 1-3 v2 수정, 1-5 Ji revision).
- 1-10 반론(상세 outline_ji에도 실패)에 대한 답: outline이 있어도 에이전트가 "옮기기"가 아니라 "다시 쓰기"를 해서 판단이 빠짐 (10/24 "아니에요=아니다 활용형, outline에 explicitly 적었는데 없음", 1-3 S1 "outline_ji에 이미 address했음").
- 안 고치면: Ji가 판단을 줘도 대사에서 사라진다.

R3. 정체성 역전 (확신 높음 / 영향 중간)
- instruction_v1·v2 §0: "native English speaker who taught yourself Korean". Ji는 영어를 17세부터 뚫은 한국어 원어민 (brand §5).
- 기준 5("as a native speaker, I've found...", 개인 경험)는 이 persona로는 지어내지 않고는 쓸 수 없다.
- 안 고치면: 원어민 권위와 개인 경험이 빠진 "무난한 강사" 목소리가 기본값이 된다.

R4. 도구와 브랜드 충돌 (확신 중간~높음)
- anti-slop Tier A: "Not X, but Y", "Not just X" 예외 없이 금지. Ji 핵심 화법이자 brand §2 "통념과의 정면 대비": 2-2 l.94 "not in the meaning but in the linguistic wiring", 1-1 "just English in reverse. But that's not entirely true", Ji 1-3 Intro "isn't going to be about just HOW to say it".
- 261114 Ji 결정 "충돌 시 anti-slop 전면" -> instruction_v2에서 일부 되돌림. 도구가 Ji 판단을 계속 흔듦.
- technical-video-script "화면 없이 들어도 이해되는 대사"(2-1_conti 문서 정보, 1-4 approach §4-4) vs Ji 1-4 #3 Show don't tell.
- 도구는 모두 에이전트 출력에 사후 적용 (내용이 틀린 글의 표면만 손봄).

R5. 학습 루프 부재와 피드백 소실 (확신 높음)
- Process_Prompts의 엔진은 STEP 4~6 (AI 초안 vs 최종본 diff -> 원리 -> 가이드·예시집 갱신, 매 대본). vault는 STEP 3만 1회.
- Ji 수정본(최고의 학습 데이터)은 레슨별 approach에 흩어졌다가 draft_reset 두 번에 _archive로. 261021 Ji "_archive는 agent가 직접 참조하지 않는 보관용".
- 안 고치면: 같은 실수가 세션마다 재발 (1-5 v3 진단표: BTS "hasn't changed" -> 1-5 "name hasn't changed").

R6. 기준 자료 오염과 분석 방법 한계 (확신 중간)
- brand_voice_analysis 인용 38개 중 8개가 AI 작성 부분# 1-2 대사 v1 이어서 작업 (핸드오프)

Lesson 1-2는 골든 샘플 4개 중 하나다. 판단 기준은 대사_guide_v1.md다. 1-1의 결정을 1-2의 규칙으로 가져오지 않는다.

## 먼저 읽을 것 (vault에 있음)
1. [대사_guide_v1.md](../261201_대사_프로세스_update/instructions/대사_guide_v1.md)
   - 2026-11-23에 두 줄이 추가됐다.
   - §0: 쓰거나 고친 대사는 Ji에게 보여 주기 전에 §2~§5 확인 질문으로 먼저 점검한다.
   - §3: 영어 원어민 설정을 지켜서 쓴다.
2. [1-2_v1_agent_approach.md](../261205_lessons정리/Level_1/2_Showing_Respect/1-2_v1/1-2_v1_agent_approach.md)
   - 결정 기록이다.
   - §8 "Ji에게 묻는 방식": 대화 방식 규칙이 있다.
   - §9: 제목과 용어 변경이 있다.
3. [1-2_introduction_to_politeness_level.md](../261201_대사_프로세스_update/examples/1-2_introduction_to_politeness_level.md)
   - Ji 원문이다. approach 파일의 "L숫자"는 이 파일의 행 번호다.
4. 01_inbox/conversation_log/conversation_log.md
   - 2026-11-22~23 항목에 턴별 요약이 있다.
5. 02_product/02_course_creation/glossary.md
6. 1-1 v7 draft: [1-1_v7](../261205_lessons정리/Level_1/1_How_Korean_works/after_대사_guide_v1/1-1_v7/)

## 작업 범위와 금지 (처음 handoff에서 정한 것)
- 만들거나 고치는 파일은 1-2_v1 폴더 안의 1-2_v1_agent_approach.md와 1-2_draft_v1.md 두 개뿐이다.
  - 2026-11-23에 대사_guide_v1.md를 고친 것은 Ji가 직접 지시해서다. 앞으로도 Ji가 지시할 때만 고친다.
- 읽지 않는 것:
  - 02_product/01_raw/의 1-2 매핑 자료
  - 1-1의 before_대사_guide/ 폴더
- 고치지 않는 것:
  - examples/
  - 1-1 레슨 폴더의 파일
  - production_guide.md
- 그 밖의 금지:
  - 새 규칙 목록을 만들지 않는다.
  - Ji의 경험, 감정, 의견을 지어내지 않는다. 없으면 묻는다.
- 진행 순서:
  - 1단계: 원문 순서대로 한 자리씩 묻고, Ji의 답을 approach 파일에 기록한다.
  - 2단계: 전부 확정된 뒤 1-2_draft_v1.md를 쓴다.
    - 화면 지시는 넣지 않는다.
    - CLEAR/4MAT는 HTML 주석에 적는다.
    - 가이드 §2~§5로 자체 점검한다.
    - 소리 내어 읽듯 흐름을 점검한다.
    - 1-1 v7에서 1-2로 이어 읽기를 한다.
    - anti-slop/humanizer는 보조 도구로만 쓴다. 판단은 가이드가 한다.
    - em dash 0개와 단어 수는 직접 센다.

## 지금 위치
2026-11-23 Ji가 재구성을 지시했다(approach §9). 범위는 Intro, Terminology Simplified, 현대에 안 쓰이는 speech level 세 개, Formality와 High/Low 구분까지다. 이 구간을 새 흐름과 대사로 다시 쓰는 중이다.
- 마지막으로 Ji에게 보여 준 재작성안은 아래 [재작성안]이다. 확정되지 않았다.
- Ji가 아직 답하지 않은 질문이 있다. "거리(formality)와 높이(politeness level) 비유를 중심으로 한 이 흐름으로 가도 되는가?"
- 이 재작성안은 새 §0 점검 규칙이 생기기 전에 쓴 것이다. 다시 보여 줄 때는 §2~§5로 먼저 점검하고 고친 뒤에 보여 준다.
- approach §8의 질문 순서 표에서 5~9행(L64~L130)은 이번 재구성 범위와 겹친다. 이 행들이 재구성에 흡수됐다는 판단은 이전 Agent의 가정이다. Ji에게 확인한다.
- approach 파일 상단 상태 줄(2026-11-21)은 오래된 정보다.

## Ji의 재구성 지시 세부 (approach §9에 없는 부분)
Ji는 섹션별로 넣을 내용을 줬다. 단, 다른 자리가 흐름상 더 자연스러우면 무조건 따르지 말고 Agent가 판단해 제안하라고 했다.
- 도입: "That's why..." 뒤에 disclaimer를 넣는다. 이 레슨은 verb ending 바꾸는 법이 아니라 respect 개념을 다룬다는 내용이다.
- Terminology:
  - 영어에서 formal, polite, respectful이 거의 동의어처럼 쓰인다.
  - respect도 뜻이 여럿이다: "Respect your elders" / "I respect your opinion" / "Treat people with respect".
  - 그래서 정의 없이 배우면 헷갈린다. 이 레슨에서 respect는 첫째 뜻으로 쓴다.
  - formal/polite 정의는 뒤 speech level에서 한다.
- "There are three ways to show respect in Korean"을 말한 다음 첫 번째인 speech level로 들어간다. 이때 TO(말 듣는 상대)를 강조한다.
- 일곱 개 speech level:
  - SEVEN을 강조한다. 셋은 잊어도 된다고 하고, 하나씩 보면서 어느 셋인지 알려 준다.
  - 일곱 개 이름을 한국어와 영어로 보여 준다.
  - 한국어 이름은 몰라도 되니 영어 이름을 쓴다고 말한다. 예: 해요체 대신 Informal High.
  - "보다시피 Formal/Informal 구분과 Extra High~Low 구분이 있다."
  - Formality와 High/Low 설명을 먼저 하고, 옛 말투 세 개가 왜 안 쓰이는지는 넌지시 알게 한다.
- Formal vs Informal (Ji가 준 재료):
  - Social Distance & Setting.
  - Formal은 polite가 아니다.
  - public, official, structured setting에서 쓴다.
  - rigid, official, emotionally distant하다.
  - 예: news broadcast, military, business presentation.
  - psychological wall이 있다. objective, disciplined, ceremonial하다.
- Extra High~Low = level of politeness:
  - High는 듣는 사람을 높인다. 대상은 older, higher rank, stranger다.
  - Low는 impolite가 아니다. 높이지 않을 뿐이다.
- 옛 말투 세 개 (Ji가 준 내용. 각각 왜 Extra-High/Mid/Medium-Low인지 다룬다):
  - 하소서체: 왕이나 신 같은 절대 권위에게 썼다. 완전한 복종이다. 예배와 기도 느낌이다. 비교 문구는 "Hallowed be thy name".
  - 하오체: 귀족과 고위 관리가 동등하거나 약간 아래인 사람에게 썼다. 윗사람에게는 절대 쓰지 않았다. formal, composed, stoic, emotionally distant하다. 비교 문구는 "I shall take my leave"("I'm leaving" 대신).
  - 하게체:
    - Ji 의도: "성인으로서의 대우는 해주되, 너무 casual하게 들리는 걸 피하지만, 누가 더 어른인지는 확실하게 보여준다."
    - 비교 문구: "Well done, my boy."
    - 현재형으로 쓴다. 셋 중 유일하게 아주 가끔 들을 수 있지만 거의 안 쓰인다고 말한다.
    - Ji의 원어민 판단: "자네"는 아주 가끔 들리지만 "~하게나", "~일세"는 요즘 어른도 안 쓴다.
  - 마무리: "Basically, it's safe to say that these three are the Korean equivalent of Bible-speak ... And obviously, no one talks like that anymore. So, that leaves us with only four speech levels."
- Politeness vs Respect:
  - Politeness는 outward behavior다. Respect는 a deeper regard for someone's dignity다.
  - "You can be polite to someone you don't respect. And you can still respect someone without necessarily being 'polite' to them."
  - Ji는 위치를 물었다. 이전 Agent는 politeness level 정의 바로 뒤를 추천했다.
  - 이 레슨 뒤쪽에 다시 짚을 수 있는 예가 둘 있다. 이건 그 자리에 가서 묻는다.
    - 반말 섹션: Ji가 엄마에게 반말을 쓰는 예. respect하지만 polite하지 않은 경우다.
    - honorific 섹션: 친구에게 할머니 얘기를 하는 예. 그 자리에 없는 사람을 respect하는 경우다.

## Ji가 직접 고친 도입~Terminology 문장 10개 (2026-11-23)
아래 [재작성안]에 반영돼 있다.
- Ji가 그대로 OK한 것:
  - "Before we get started, you've probably noticed that everyone seems to use different terms for this. I mean, they throw around words like "formal," "polite," and "honorifics" without even defining them clearly."
  - "That's why we're going to settle on one set of terms and clear this up once and for all."
  - "So, there are three ways to show respect in Korean."
- Ji 제안을 이전 Agent가 다듬은 것. Ji가 아직 확인하지 않았다.
  - Ji안 "Instead, we're going to learn the concepts and get the fundamentals you need to know BEFOREHAND to do that."
    → "Instead, we're going to go over the key concepts you need to know FIRST."
  - Ji안 "I can only imagine how confusing that must be. And the fact that English uses words like ~ almost like synonyms doesn't really help with that, either."
    → "And it doesn't help that ~"
  - Ji안 ""Respect" in English, has many meanings."
    → "In English, "respect" can mean a few different things."
  - Ji안 "Now, I want you to know that what I mean by "respect" in this lesson is the first one."
    → "Now, when I say "respect" in this lesson, I mean the first one."
- Ji가 짚은 이전 Agent의 실수 네 가지는 approach §8에 기록돼 있다. 가이드와 어긋난 사례이니 같은 실수를 하지 않는다.

## [재작성안] (마지막으로 보여 준 것, 미확정)
When you learn a new language, the first thing you usually learn after the alphabet is basic phrases like "hello," "bye," or "thank you." But like I mentioned in the last lesson, in Korean, the way you say these changes depending on your relationship with the person you're talking to.

So, the way you say "hi" to your boss is completely different from the way you say it to your best friend.

That means even these "basic phrases" come with grammar built in, because we use different endings to show different levels of respect. That's why, before we learn any of those phrases, we're going to learn about the different ways Koreans show respect in their speech.

Just so you know, though, we're not going to cover how to change those endings in this lesson. Instead, we're going to go over the key concepts you need to know FIRST.

Before we get started, you've probably noticed that everyone seems to use different terms for this. I mean, they throw around words like "formal," "polite," and "honorifics" without even defining them clearly. I can only imagine how confusing that must be. And it doesn't help that in everyday English, "formal," "polite," and "respectful" are used almost like synonyms.

That's why we're going to settle on one set of terms and clear this up once and for all.

The first word we're going to define is "respect," since it's in the title of this lesson. In English, "respect" can mean a few different things. In "Respect your elders," it means giving someone the regard they deserve because of their age or position. In "I respect your opinion," it means acknowledging the value of something. And in "Treat people with respect," it just means basic decency.

Now, when I say "respect" in this lesson, I mean the first one.

So, there are three ways to show respect in Korean. They're speech levels, honorifics, and humble speech, and each one works a little differently. Let's start with speech levels, which are all about how you talk TO the person in front of you.

Officially, there are SEVEN speech levels in Korean. I know that sounds like a lot. But the good news is, three of them you can pretty much forget about, because you'll never actually use them in real life. I'll point them out as we go.

Here are all seven. You don't need to memorize their Korean names, so I'll just call them by their English names from now on, like "Informal High" instead of 해요체.

If you look closely, each name has two parts. The first part tells you whether it's formal or informal. The second part tells you where it falls on a scale from Extra-High to Low. These are two separate things, and a lot of the confusion around words like "formal" and "polite" comes from mixing them up.

Let's take formality first. Formality is about distance. It depends on how official the setting is and how much space you keep between yourself and the listener. So you'd use formal speech in public, official, or structured settings, like reading the news or giving a presentation at work. It sounds stiff and emotionally distant, almost like there's a wall between you and the person you're talking to. That's why "formal" doesn't mean "polite." It just means you're keeping your distance. Informal speech is the opposite. There's no wall, so it sounds softer and more personal.

The scale from Extra-High to Low, on the other hand, is about height. This is what we'll call the politeness level, and it shows how high you put the listener. A high politeness level lifts them up above you, so you'd use it with someone older than you, someone higher up, or someone you've just met. A low politeness level doesn't lift them up. That doesn't make it rude, though. It's simply how you'd talk to a close friend or someone younger than you.

Now, you might be thinking, "Wait, I thought this lesson was about respect. Why are we talking about politeness?" That's because politeness and respect aren't the same thing. Politeness is what you do on the outside. Respect goes deeper. It's how you value someone as a person. So you can be perfectly polite to someone you don't respect at all, and you can deeply respect someone without being "polite" to them. Using a high politeness level is one way to show respect on the outside, but as you'll see later in this lesson, it's not the only way.

So now you know what both parts of each name mean. Let's use that to go back to the three speech levels you can forget about.

Formal Extra-High is the highest of all seven. It was used to speak to kings, or even gods. So it keeps the listener as far away and as high up as possible, while the speaker bows all the way down. That's why it sounds like a prayer, like "Hallowed be thy name."

Formal Mid was mainly used by nobles and high-ranking officials when they spoke to people of the same or slightly lower status, but never to anyone above them. It keeps a lot of distance, but it doesn't lift the listener up the way the higher levels do. It doesn't put them below the speaker, either, so it sits right in the middle. It sounds composed and a little cold, like saying "I shall take my leave" instead of "I'm leaving."

Formal Medium-Low is the only one of the three you might still hear today, but VERY rarely. It's what an older adult would use with a younger adult. It keeps just enough distance to treat the listener as a grown-up, so it doesn't sound too casual. But it's still on the low side, because it makes it clear who's the senior one. Picture an older gentleman saying, "Well done, my boy."

Basically, it's safe to say that these three are the Korean equivalent of Bible-speak in English. And obviously, no one talks like that anymore. So that leaves us with just four speech levels.

## 재작성안에서 이전 Agent가 판단한 것 (Ji 확인 전)
- formality = 거리(벽), politeness level = 높이라는 비유를 썼다.
  - formality를 setting만이 아니라 distance로도 정의한 이유가 있다. setting만으로는 Medium-Low(어른이 젊은 성인에게 쓰는 말)가 왜 formal인지 설명이 안 된다. Ji가 준 제목도 "Social Distance & Setting"이다.
- Ji 원문 "which changes depending on who you're speaking TO"를 "which are all about how you talk TO the person in front of you"로 바꿨다.
  - formality는 거리에 달렸다는 설명과 부딪히지 않게 하려는 것이다.
  - TO 대문자는 뒤 honorific(ABOUT)과의 대비를 위해 남겼다.
- 옛 말투 세 개를 영어 이름으로 불렀다. "from now on 영어 이름"이라고 한 말과 맞추기 위해서다.
- military는 formal 예시에서 뺐다. 뒤 formal speech 섹션의 군대 fun fact와 겹치기 때문이다.
- 이전에 확정됐던 "They're old, archaic ways of speaking, and you'll pretty much only hear them in movies and TV shows set in the old days."를 새 흐름에서 뺐다.
  - 이유: 넌지시 알리는 효과가 사라진다.
  - 되살릴지는 Ji가 정한다.
- Mid의 "올리지도 내리지도 않아 가운데"는 Agent의 해석이다. 원어민 감각에 맞는지 Ji가 확인해야 한다.
- Agent가 넣은 사실:
  - low는 close friend나 someone younger에게 쓴다.
  - informal은 "softer and more personal"하다.
- 도입의 "different levels of respect"는 그대로 두었지만 Ji에게 물어야 한다.
  - Ji는 "respect level"이라는 용어를 없앴다. 그런데 "levels of respect"라는 표현이 남아 있다.
  - 학생이 이 level을 politeness level과 헷갈릴 수 있다.

## 제목·용어 변경의 연쇄 영향 (보고만 했고 손대지 않음)
- 이 레슨 뒤쪽:
  - Plain Form 섹션의 "low respect level", "the respect level is low"
  - 그래프 Y축 이름
  - 존댓말/반말에 이름을 붙이는 문단
  - 위치에 도착하면 Ji에게 묻는다.
- 작업 범위 밖이라 1-2가 끝난 뒤 Ji가 정한다:
  - xlsx의 레슨 제목 "Intro to Politeness Level"
  - 폴더명 2_Showing_Respect
  - 1-1 v7 마지막 문장의 "called the politeness level"
- approach §6의 오해 메모("Formal은 Respectful이구나")는 이제 "Formal doesn't mean polite"가 대부분 담당한다.

## 첫 행동
위 파일들을 읽는다. 그다음 [재작성안]을 가이드 §2~§5로 점검하고 고친다. 고친 안을 Ji에게 이어서 보여 주고, 아직 답을 받지 않은 질문 하나만 묻는다. "거리와 높이 비유를 중심으로 한 이 흐름으로 가도 되는가?"(2-1 Closure, 2-2 Summary). "설명을 닫는 방식" 3개 중 2개, "예문·비유 다시 불러오기" 2개 모두 AI.
- STEP 3: YouTuber 문체 범주(리듬·어휘·대명사·여닫기), 관찰 1문장+예시, "비판·개선 금지" -> 판단의 이유를 못 담음. 기준 1~5가 들어갈 칸이 없다.

부차 요인 (확신 중간)
- 노력 배분: 10~11월 worklog 대부분이 자료 발췌·Ref_No·커리큘럼 동기화와 도구 교체(Superpowers, Taskmaster, Codex->Claude). 품질 루프에는 적게 들어감.
- 낭독 검수 "미실시"가 거의 모든 산출물 기록에 반복.

## 이전 진단과의 관계
- workflow_diagnosis_1102 / 1-5_v3_problem: 원인을 집필 실행(의도·관계 손실, 정형 문장, 문체 분리, 부분 수정)으로 봄. 증상은 맞게 짚었으나 P1 안. 뒤에 지침 4단계 보강 -> 재발.
- Gemini: 과부하 가설, 템플릿 강제 제안. P1 안. 실험 미실시.
- 공통: "Ji가 더 자세히 쓰게 하지 말라"(1-5 진단 §3)는 P2를 굳힘.
