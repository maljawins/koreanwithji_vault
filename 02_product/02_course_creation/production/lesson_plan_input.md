# 레슨 계획 (lesson_plan_input)

상태: 2026-12-03 형식 초안, 2026-12-04 머리 정리. 코스 개요 표의 식별자, 레슨, Title은 Curriculum Map V8에서 옮겼고, 레슨 핵심은 1-2, 1-3, 1-10과 Hangul-1~7을 채웠다. 코스 공통 표에 한글 섹션에서 정한 행을 썼다. 레슨 항목은 한글 섹션(Hangul-1~7, Ji 확인 2026-12-03)과 형식을 보이려고 쓴 Level 1 예시(1-2, 1-3, 1-10, Ji 확인 전)다.
형식(칸, 구분, 짜임)은 초안이다. 섹션마다 채우면서 Ji와 검토해 고친다(input_guide §2). 2026-12-04 머리를 정리했다: 만드는 절차는 input_guide로 옮기고, 읽는 법과 고치는 모양만 남겼다.

## 이 파일

- 레슨마다 Ji가 이미 내린 판단(핵심, 꼭 이해시킬 것, 다룰 것, 레슨 사이)을 출처와 함께 모은 파일이다. outline Agent가 레슨 내용에 관해 받는 input은 이 파일 하나다. 출처는 필요할 때 연다.
- 레벨마다 그 레벨 제작 전에 채우고, Ji가 레벨 묶음으로 확인한다.
- 경계: 이 머리는 칸과 구분의 뜻, 적는 모양, 누가 고치든 따를 "고칠 때"를 정한다. outline Agent와 이 파일을 고치는 모든 Agent가 읽는다. 만드는 법은 input_guide, 무엇을 언제 읽는지는 outline_guide가 정한다.
- 레슨 순서, 식별자, Title의 정본은 Curriculum Map V8이다. 이 파일의 Title은 사본이고, 커리큘럼이 바뀌면 curriculum-update 스킬이 함께 맞춘다.
- golden sample(1-1, 1-2, 2-1, 2-2)은 이 파일로 계획을 만들지 않는다. 1-1과 1-2는 확정 전 판을, 2-1과 2-2는 이전 산출물을 출발점으로 쓴다(Ji, 2026-12-03). 그래서 이 네 레슨의 항목에는 다른 레슨과 이어지는 레슨 사이 행, 출발점 위치, 상태만 둔다. 개요 표의 레슨 핵심은 다른 레슨이 관련 레슨을 찾을 수 있게 채운다.

## 칸 정의

**코스 개요 표**(맨 위, 전 레슨 한 줄씩)
- 식별자: V8의 레슨 식별자
- 레슨: 레벨-레슨 번호
- Title: V8 Title의 사본
- 구분: 아래 "구분"의 넷 중 하나
- 레슨 핵심: 학생이 이 레슨을 다 듣고 무엇을 이해하게 되는지 한 문장. outline Agent는 이 표를 다 읽고, 레슨 사이에 적히지 않은 연결도 뜻으로 찾는다.
- 출처: 아래 "구분"의 출처와 같다.

**코스 공통 표**(코스 개요 표 바로 아래, 코스 전체에 하나)
- 여러 레슨에 걸리는 Ji 판단(표기, 용어 등)을 모은다. 한 섹션 안의 여러 레슨에 걸리는 것과, 한 섹션에서 정했는데 다른 섹션까지 걸리는 것을 다 여기 쓴다. 레슨 항목에는 다시 쓰지 않는다.
- 열: 적용 범위 | 결정 | 출처 | 확인 상태.
  - 적용 범위: 이 결정이 걸리는 섹션이나 레슨(예: Hangul 전체, Level 1~12).
  - 확인 상태: 적용 범위의 섹션마다 구분을 쓴다(예: `Hangul: 확정 근거 2026-12-03 / Numbers, Level 1~12: 확인 전`). "확인 전"은 그 섹션에서 아직 Ji와 확인하지 않은 결정이라는 뜻이다.
- outline Agent는 코스 개요 표와 함께 이 표를 다 읽고, 자기 레슨이 적용 범위에 들면 따른다. 자기 섹션이 "확인 전"이면 아직 Ji와 확인하지 않은 결정이다.

**레슨 항목**(레벨별, 레슨마다 표 하나)
- 표의 열: 칸 | 구분 | 내용 | 출처. 한 행에 판단 하나를 쓴다.
- 칸은 넷이다.
  - 꼭 이해시킬 것: Ji가 이 레슨에서 학생에게 꼭 이해시키고 싶은 것. Ji의 말에 가깝게 쓴다.
  - 다루는 것: 이 레슨에서 다룰 개념과 표현. 표준 용어 목록이 아니라 자유롭게 쓴다. 관련 레슨을 찾는 열쇠로 쓰지 않는다.
  - 레슨 사이: 다른 레슨과 이어지는 곳을 문장으로 쓴다. `→ 1-10:` 이 레슨이 다른 레슨으로 넘기거나 다른 레슨이 이어받는 것, `← 1-2:` 앞 레슨에서 받는 것. 행 끝의 `영향:` 목록은 이 결정이 다른 섹션 레슨에 걸린다는 뜻이고, 그 레슨 항목에는 이 행을 가리키는 확인 필요 행이 있다. 여러 레슨에 걸리는 결정은 코스 공통 표에 있다.
  - 자료 지정: Ji가 이 레슨에서 어떤 자료를 어떻게 쓰라고 정한 것(예: 무엇을 뼈대로 쓴다).
- 표 아래에 두 줄을 둔다.
  - 자료 메모: 출처와 참고 자료의 위치, 출처마다 무엇이 있는지. 판단은 여기 쓰지 않고 표에 쓴다. outline_ji가 있으면 outline Agent는 반드시 읽는다. Ji가 원한 흐름과 꼭 넣을 것·피할 것이 거기 있고, 이 파일로 옮기지 않는다.
  - 상태: 계획 상태(초안, 확인 요청만, Ji 확인 날짜)와 제작 상태(Ji가 확인한 산출물과 판, production_guide_v3 §3). "확인 요청만"은 아직 채우지 않은 섹션에, 다른 섹션 결정을 가리키는 확인 필요 행만 들어 있는 항목이다.

## 구분

행마다 하나를 쓴다. 이름과 뜻은 [glossary.md §2](<../glossary.md#2. 작업 용어>)의 근거와 참고를 따른다.

| 구분 | 뜻 | outline Agent가 받는 법 |
|---|---|---|
| 확정 근거 YYYY-MM-DD | Ji가 지금 기준으로 확인한 판단. 확인한 날짜가 있다(레벨 확인, 갱신안에 대한 Ji의 "응", 제작 중 Ji 확인, Ji의 별도 지시). 정의는 [glossary](../glossary.md) 근거 | Ji의 확정 판단이다. 다르게 하려면 Ji에게 묻는다 |
| 기록 근거 | Agent가 Ji의 예전 판단 기록에서 가져온 것(V8 Title·brainstorm·비고, outline_ji, raw 첫머리 Ji 메모, golden sample의 판 등). Ji의 판단이지만 지금 기준으로 다시 확인하지 않아 바뀔 수 있다. Ji가 확인하면 그 날짜로 확정 근거가 된다 | Ji의 판단으로 받되, 확정 근거 행과 다르면 확정 근거를 따른다 |
| 참고 | Agent가 참고 자료나 추론으로 쓴 것(추측) | 결정의 이유로 쓰지 않는다 |
| 확인 필요 | Ji에게 물어야 하는 것. 기록 근거끼리 갈림, 레슨 순서가 맞지 않음, 기록 근거가 참고 자료(예: Ji_draft)를 base로 쓰라고 지정함, 다른 섹션의 결정이 이 레슨에 영향을 줌(이 섹션 계획 때 확인) | Ji의 답을 받기 전에는 어느 쪽으로도 정하지 않는다 |

- 레벨 확인을 받은 섹션의 행은 확정 근거다. Ji가 참고로 두라고 한 행만 참고로 남는다. 그래서 기록 근거와 확인 필요는 대개 아직 레벨 확인을 받지 않은 섹션에 있다.
- 출처: 확정 근거와 기록 근거 행은 다시 찾을 수 있는 출처(파일과 절, V8의 열). Ji의 별도 지시는 `Ji 별도지정(날짜): 요약`으로 쓴다. 참고 행은 단서가 된 참고 자료나 추론. 확인 필요 행은 무엇과 무엇이 갈리는지.

## 고칠 때 (잠정)

누가 고치든 이 절을 따른다. 언제 고치는지는 그 일을 하는 Agent가 읽는 문서가 정한다(레벨 확인은 input_guide, 수정 고리는 revision_guide, 레슨마다의 Ji 확인 표시는 production_guide_v3 §3, 커리큘럼 변경은 curriculum-update 스킬). revision_guide를 쓸 때 확정한다.
- 확정 근거가 아닌 행은 바로 고친다. 확정 근거 행의 내용을 바꿀 때는 갱신안을 내고 Ji의 "응"을 받는다([CLAUDE.md §1-1](<../../../CLAUDE.md#1-1. 레슨 제작>) 3).
- 갱신안은 한 줄에 하나씩 쓴다: 어느 레슨 항목의 어느 칸에, 무엇을 넣거나 바꾸는지, 출처.
- 제작 중 Ji가 내린 판단은 Ji가 "응"한 날짜로 구분을 `확정 근거 날짜`로 쓰고, 출처 열에 그 레슨 산출물의 판을 쓴다. 예: `1-2 outline v2`.
- 출처 열은 그 내용이 처음 나온 곳이고, 구분 칸의 날짜는 Ji가 확인한 날이다. 이미 있던 판단을 Ji가 확인하면 출처는 그대로 두고 구분만 바꾼다. 제작 중 새로 생긴 판단은 그 산출물의 판이 출처다.
- 한 칸 안의 행 순서는 확정 근거 → 기록 근거 → 확인 필요 → 참고다. 한 행에 구분이 다른 판단을 섞지 않는다. 섞이면 행을 나눈다. 행을 넣는 Agent는 누구든 이 순서를 따른다.
- 같은 섹션 안의 레슨 사이 링크는 고칠 때도 양쪽 항목에 다 쓴다. `영향:` 목록이 있는 행을 바꾸거나 지우면 그 목록의 확인 필요 행도 고치거나 지운다.
- 상태 칸의 제작 상태는 산출물, 판, 날짜, 경로로 쓴다. outline은 1차와 2차가 파일 하나라 어느 step의 확인인지 적는다. 예: `outline v2(1차) Ji 확인 2026-12-10 (production/Level_1/3_Yes_No/outline/1-3_outline_v2.md)`.
- 한 레슨의 산출물이 Ji 확인을 받으면 그 레슨에 관해서는 Ji 확인을 받은 산출물이 정본이다. 항목 내용을 그 산출물에 맞춰 다시 쓰지 않는다. 다른 레슨의 outline Agent는 상태 칸을 보고 그 산출물을 읽는다.

---

## 코스 개요

| 식별자 | 레슨 | Title | 구분 | 레슨 핵심 | 출처 |
|---|---|---|---|---|---|
| KWJ-L0001 | VSL-1 | Video Sales Letter_The Korean Language Core | | | |
| KWJ-L0002 | Intro-1 | How to use this course | | | |
| KWJ-L0003 | Intro-2 | How to study vocabulary | | | |
| KWJ-L0004 | Hangul-1 | Introduction to Hangul | 확정 근거 2026-12-03 | 한글이 어떻게 짜여 있는지(syllable block: 자음과 모음, 받침)와 영어 알파벳·영어 발음과 다른 점을 이해하고, 한글을 꼭 먼저 배워야 하는 이유와 Romanization은 한글을 배울 때만 쓰고 버린다는 것을 안다. | V8 Hangul-1 비고·brainstorm, Hangul-1 outline_ji |
| KWJ-L0005 | Hangul-2 | Consonants | 확정 근거 2026-12-03 | 자음 19개(기본 14, 쌍자음 5)의 모양과 소리를 visual 연상으로 익히고, 받침 자리의 소리를 맛보기로 접하며, ㄴ이 ㄷ처럼·ㅁ이 ㅂ처럼 들리는 이유를 안다. | V8 Hangul-2 brainstorm, Hangul-2 outline_ji |
| KWJ-L0006 | Hangul-3 | Vowels | 확정 근거 2026-12-03 | 모음 21개(기본 10, compound 11)의 소리와 쓰는 자리를 익히고, 외래어를 읽게 해 주는 ㅡ의 역할과, 영어 diphthong과 다른 compound vowel(같은 소리로 나는 묶음 포함)을 이해한다. | Hangul-3 outline_ji |
| KWJ-L0007 | Hangul-4 | Consonant types & Batchim | 확정 근거 2026-12-03 | 자음의 세 종류와 짝, 받침이 무엇이고 뒤에 음절이 없을 때 받침 자리에서 나는 7개 소리, 받침의 긴장으로 쌍자음을 발음하는 법, 겹받침에서 소리 나는 자음을 이해한다. | V8 Hangul-4 brainstorm·비고, Hangul-4 outline_ji |
| KWJ-L0008 | Hangul-5 | Sound Change rules | 확정 근거 2026-12-03 | 받침과 다음 음절이 만나 소리가 바뀌는 규칙(연음, 자음동화, 비음화 등)과 예외를, 한글을 어렵게 하는 것이 아니라 발음을 편하게 하려는 현상으로 이해한다. | V8 Hangul-5 brainstorm, Hangul-5 outline_ji 1 |
| KWJ-L0009 | Hangul-6 | Spacing & Special Rules: 띄어쓰기 & 사이시옷 | 확정 근거 2026-12-29 | 띄어쓰기는 어디까지가 한 단어인지 보여 준다는 것과, 한국인도 자주 틀리니 외우지 않아도 된다는 것을 이해한다. 사이시옷을 보고 compound word를 알아차려 나눠 이해하고 바르게 소리 낸다. | V8 Hangul-6 Title·brainstorm, Hangul-6 대사 FINAL |
| KWJ-L0010 | Hangul-7 | How to practice 한글 | 확정 근거 2026-12-03 | 한글을 억지로 외우지 않고 타자 연습으로 손가락이 기억하게 하는 Ji의 방법과 연습 순서를 알고, 컴퓨터로 공부하라는 권장을 받는다. | Hangul-7 outline_ji, V8 Hangul-7 brainstorm |
| KWJ-L0011 | Numbers-1 | 2 Number systems | | | |
| KWJ-L0012 | Numbers-2 | Sino-Korean numbers | | | |
| KWJ-L0013 | Numbers-3 | Native Korean numbers | | | |
| KWJ-L0014 | Numbers-4 | How to count | | | |
| KWJ-L0015 | Numbers-5 | Dates & Time | | | |
| KWJ-L0016 | Numbers-6 | Doing Math in Korean | | | |
| KWJ-L0017 | Numbers-7 | Age | | | |
| KWJ-L0018 | 1-1 | How Korean works | | | |
| KWJ-L0019 | 1-2 | Showing Respect | 기록 근거 | Speech level의 전체 그림(Formal/Informal × High/Low)과 용어를 잡고, 어떤 관계에서 어느 speech level을 쓰는지 사회·문화적으로 이해한다. | V8 1-2 brainstorm |
| KWJ-L0020 | 1-3 | Yes & No | 기록 근거 | Yes와 No를 한 단어 번역이 아니라 존댓말(네/예, 아니요)과 반말(응/어, 아니)로 나눠, 상황에 따라 어떻게 쓰이는지 이해한다. | 1-3 outline_ji 1) |
| KWJ-L0021 | 1-4 | Short response | | | |
| KWJ-L0022 | 1-5 | A is B - To be 이다 | | | |
| KWJ-L0023 | 1-6 | Pronouns & Possessive & Plural | | | |
| KWJ-L0024 | 1-7 | To NOT be-아니다 | | | |
| KWJ-L0025 | 1-8 | You in Korean | | | |
| KWJ-L0026 | 1-9 | Verb 101 | | | |
| KWJ-L0027 | 1-10 | Present & Past tense Conjugation | 기록 근거 | 규칙 동사를 polite·casual·formal로, present와 past를 함께 conjugate하고, 요와 니다를 언제 쓰는지 이해한다. | 1-10 outline_ji Intro, 요 VS 니다 |
| KWJ-L0028 | 1-11 | SOV Sentence Structure | | | |
| KWJ-L0029 | 1-12 | Irregular Verbs #1 | | | |
| KWJ-L0030 | 1-13 | Honorific & Humble Speech | | | |
| KWJ-L0031 | 1-14 | Questions | | | |
| KWJ-L0033 | 1-15 | Negative Sentences | | | |
| KWJ-L0034 | 1-16 | Suggestions & Commands | | | |
| KWJ-L0032 | 1-17 | Basic Phrases - Greetings, Thank you, Sorry, Excuse me | | | |
| KWJ-L0035 | 1-18 | Context markers #1 - Statements | | | |
| KWJ-L0036 | 1-19 | Context markers #2 - Questions | | | |
| KWJ-L0037 | 1-20 | Plain Form | | | |
| KWJ-L0038 | 2-1 | 은는 & 이가 | | | |
| KWJ-L0039 | 2-2 | TSV Sentence Structure #1 - The Rule of Three | | | |
| KWJ-L0040 | 2-3 | TSV Sentence Structure #2 - Expressing State | | | |
| KWJ-L0041 | 2-4 | TSV Sentence Structure #3 -To have & Not have | | | |
| KWJ-L0042 | 2-5 | TSV Sentence Structure #4 - To become | | | |
| KWJ-L0043 | 2-6 | TSV Sentence Structure #5 - To need | | | |
| KWJ-L0044 | 2-7 | TSV Sentence Structure #6 - Common Expressions | | | |
| KWJ-L0045 | 2-8 | Context markers #3 - Bypassing Rule of Three | | | |
| KWJ-L0046 | 2-9 | Also & Even | | | |
| KWJ-L0047 | 2-10 | Only | | | |
| KWJ-L0048 | 3-1 | Time & Place #1 - Particles | | | |
| KWJ-L0049 | 3-2 | Time & Place #2 - Postpositions | | | |
| KWJ-L0050 | 3-3 | Time & Place #3 - More particles | | | |
| KWJ-L0052 | 3-4 | Time & Place #4 (으)로 Pt .1 Direction | | | |
| KWJ-L0053 | 3-5 | With (a tool) (으)로 Pt .2 | | | |
| KWJ-L0054 | 3-6 | (으)로 Pt.3 – More Uses + (으)로서 | | | |
| KWJ-L0055 | 3-7 | Come and Go - 오다 & 가다 | | | |
| KWJ-L0056 | 3-8 | Bring and Take | | | |
| KWJ-L0057 | 3-9 | To & From people | | | |
| KWJ-L0058 | 3-10 | And, With, Like - 과/와, (이)랑, 하고, 같이, 함께, 처럼, 및 | | | |
| KWJ-L0059 | 3-11 | Particle (이)나 - Or #1 | | | |
| KWJ-L0060 | 3-12 | Contractions & Dropping Markers | | | |
| KWJ-L0061 | 3-13 | Particle Combinations | | | |
| KWJ-L0062 | 4-1 | Past Tense Pt.2 | | | |
| KWJ-L0063 | 4-2 | I am doing - Progressive | | | |
| KWJ-L0064 | 4-3 | I want to & don't want to | | | |
| KWJ-L0065 | 4-4 | Future Tense | | | |
| KWJ-L0066 | 4-5 | 겠다 | | | |
| KWJ-L0067 | 4-6 | Adverbs #1 - Time words | | | |
| KWJ-L0068 | 4-7 | Would have, Must have | | | |
| KWJ-L0069 | 4-8 | Should have | | | |
| KWJ-L0070 | 4-9 | Can & Can't | | | |
| KWJ-L0071 | 4-10 | Might be & Can't be | | | |
| KWJ-L0072 | 4-11 | Many uses of 잘 & 못 | | | |
| KWJ-L0073 | 4-12 | "Almost" 뻔하다 & 거의 | | | |
| KWJ-L0074 | 4-13 | It's doable - ㄹ/을 만하다 | | | |
| KWJ-L0075 | 4-14 | ㄹ/을 + noun expressions #1 | | | |
| KWJ-L0076 | 5-1 | Verb → Adjective #1 - Intro to Modifier (Present Tense) | | | |
| KWJ-L0077 | 5-2 | Verb → Adjective #2 - Future Tense Modifiers | | | |
| KWJ-L0078 | 5-3 | Verb → Adjective #3 - Past Tense Modifiers | | | |
| KWJ-L0079 | 5-4 | Expressing thought #1 - 것 같다 | | | |
| KWJ-L0080 | 5-5 | Expressing thought #2 - Guessing | | | |
| KWJ-L0081 | 5-6 | Expressing thought #3 - 다고 생각하다 | | | |
| KWJ-L0082 | 5-7 | Expressing thought #4 - I thought / I knew.. | | | |
| KWJ-L0083 | 5-8 | Some + noun #1 | | | |
| KWJ-L0084 | 5-9 | ㄴ/은/는 + noun expressions | | | |
| KWJ-L0085 | 5-10 | Time & Place #4 - Takes time, Has been time | | | |
| KWJ-L0086 | 5-11 | Comparison #1 - More, Less, Most | | | |
| KWJ-L0087 | 5-12 | Comparison #2 - as much as, compared to | | | |
| KWJ-L0088 | 5-13 | Like (as though) | | | |
| KWJ-L0089 | 6-1 | Adverbs #2 - Very, Really, Too, So much | | | |
| KWJ-L0090 | 6-2 | Adverbs #3 - A little bit, Not really | | | |
| KWJ-L0091 | 6-3 | Adverbs #4 - Intention words | | | |
| KWJ-L0092 | 6-4 | Adverbs #5 - Anyway, Any ways | | | |
| KWJ-L0093 | 6-5 | Adverbs #6 - Miscellaneous adverbs | | | |
| KWJ-L0094 | 6-6 | Onomatopoeia & Mimetic words + Verb | | | |
| KWJ-L0095 | 6-7 | Quantity & About (Approximately) | | | |
| KWJ-L0096 | 6-8 | Noun + 적이다 & 스럽다 & 롭다 | | | |
| KWJ-L0097 | 6-9 | Each & Every & All | | | |
| KWJ-L0098 | 6-10 | Some + noun #2 | | | |
| KWJ-L0099 | 6-11 | Any | | | |
| KWJ-L0100 | 7-1 | Types of Verbs - Pt.1 | | | |
| KWJ-L0104 | 7-2 | Compound Verb #2 - 아/어놓다 & 두다 | | | |
| KWJ-L0108 | 7-3 | Compound Verb #3 - 아/어보다 | | | |
| KWJ-L0105 | 7-4 | Compound Verb #4 -아/어내다 | | | |
| KWJ-L0106 | 7-5 | Compound Verb #5 -아/어대다 | | | |
| KWJ-L0107 | 7-6 | Compound Verb #6 - 아/어버리다 | | | |
| KWJ-L0110 | 7-7 | Passive Verbs #1 | | | |
| KWJ-L0111 | 7-8 | Passive Verbs #2 | | | |
| KWJ-L0103 | 7-9 | Compound Verb #7 - 아/어지다 | | | |
| KWJ-L0109 | 7-10 | Compound Verb #8 - 아/어보이다 | | | |
| KWJ-L0101 | 7-11 | Compound Verb #9 - 아/어있다 | | | |
| KWJ-L0112 | 8-1 | Intro to Sentence Connectors - And 고 | | | |
| KWJ-L0113 | 8-2 | But, However | | | |
| KWJ-L0114 | 8-3 | But then - 더니 | | | |
| KWJ-L0115 | 8-4 | Or #2 | | | |
| KWJ-L0116 | 8-5 | If & when | | | |
| KWJ-L0117 | 8-6 | While #1 | | | |
| KWJ-L0118 | 8-7 | Even If, Even though | | | |
| KWJ-L0119 | 8-8 | Only if | | | |
| KWJ-L0120 | 8-9 | May & Must | | | |
| KWJ-L0121 | 8-10 | So -서 & 가지고(갖고) | | | |
| KWJ-L0122 | 8-11 | Because - (으)니까, 기 때문에 | | | |
| KWJ-L0123 | 8-12 | 서 VS 니까 | | | |
| KWJ-L0124 | 8-13 | For & About | | | |
| KWJ-L0125 | 8-14 | In Order To, So That | | | |
| KWJ-L0126 | 8-15 | 려 + Connectors | | | |
| KWJ-L0127 | 8-16 | In case ~ | | | |
| KWJ-L0128 | 8-17 | More about 다가 & 니까 | | | |
| KWJ-L0129 | 8-18 | The more | | | |
| KWJ-L0130 | 8-19 | More about ~고 | | | |
| KWJ-L0131 | 9-1 | Verb → Noun #1 | | | |
| KWJ-L0132 | 9-2 | Easy & hard to do | | | |
| KWJ-L0133 | 9-3 | Before & After & Since | | | |
| KWJ-L0134 | 9-4 | Start & Stop doing | | | |
| KWJ-L0135 | 9-5 | Decide to do | | | |
| KWJ-L0136 | 9-6 | To hope | | | |
| KWJ-L0137 | 9-7 | 기 + Markers (는, 도, 만) | | | |
| KWJ-L0138 | 9-8 | Adverbs #7 - Descriptive Verb → Adverb - 게 | | | |
| KWJ-L0139 | 9-9 | End up doing | | | |
| KWJ-L0140 | 9-10 | So that - 게 other usages & 도록 | | | |
| KWJ-L0141 | 9-11 | Types of Verbs Pt.2 - Causative Verbs #1 | | | |
| KWJ-L0142 | 9-12 | Causative Verbs #2 | | | |
| KWJ-L0143 | 10-1 | Quoting Form #1 | | | |
| KWJ-L0144 | 10-2 | Quoting Form #2 - Short Quoting form | | | |
| KWJ-L0145 | 10-3 | Quoting Form #3 - 이다 & 한다 | | | |
| KWJ-L0146 | 10-4 | Quoting Form #4 - 단다 & 란다 | | | |
| KWJ-L0147 | 10-5 | Confirming Information | | | |
| KWJ-L0148 | 10-6 | Quoting Form + Grammar form #1 는 것 | | | |
| KWJ-L0149 | 10-7 | Quoting Form + Grammar form #2 니까 | | | |
| KWJ-L0150 | 10-8 | I can't believe - 다니 | | | |
| KWJ-L0151 | 10-9 | Quoting Form + Grammar form #3 다기보다는 | | | |
| KWJ-L0153 | 10-10 | Quoting Form + Grammar form #5 다면 | | | |
| KWJ-L0154 | 10-11 | Quoting Form + Grammar form #6 말이다 | | | |
| KWJ-L0155 | 10-12 | Whether / If | | | |
| KWJ-L0156 | 10-13 | Ever - (Whoever, Whatever, etc) & Regardless | | | |
| KWJ-L0157 | 11-1 | Hypothetical Past | | | |
| KWJ-L0158 | 11-2 | While #2 - While you're at it | | | |
| KWJ-L0159 | 11-3 | More 싶다 | | | |
| KWJ-L0160 | 11-4 | More Because | | | |
| KWJ-L0162 | 11-5 | "테" - 테니까 & 텐데 | | | |
| KWJ-L0163 | 11-6 | More even | | | |
| KWJ-L0164 | 11-7 | Not only | | | |
| KWJ-L0165 | 11-8 | As long as | | | |
| KWJ-L0166 | 11-9 | As soon as | | | |
| KWJ-L0167 | 11-10 | Bound noun-바 | | | |
| KWJ-L0168 | 11-11 | Particle 야 and 이야말로 | | | |
| KWJ-L0169 | 11-12 | 치다 - 치고(는) | | | |
| KWJ-L0170 | 11-13 | No matter | | | |
| KWJ-L0171 | 11-14 | Instead of | | | |
| KWJ-L0172 | 11-15 | Depending on (~에 따라서, 나름, 다르다) | | | |
| KWJ-L0173 | 11-16 | Rather | | | |
| KWJ-L0174 | 11-17 | ~다시피 & ~다시피 하다 "As you..." | | | |
| KWJ-L0175 | 11-18 | 반면에 "On the other hand" | | | |
| KWJ-L0176 | 11-19 | 커녕 "Let alone" | | | |
| KWJ-L0177 | 11-20 | Natural Occurrence - 법 & 마련 | | | |
| KWJ-L0178 | 11-21 | SO much that - 다 못해 | | | |
| KWJ-L0179 | 12-1 | 는 둥 마는 둥 Half heartedly | | | |
| KWJ-L0180 | 12-2 | "Unexpected Contrast" 건마는/건만 | | | |
| KWJ-L0181 | 12-3 | "Would you?" (으)려무나 & (으)렴 | | | |
| KWJ-L0182 | 12-4 | 즉(슨) | | | |
| KWJ-L0183 | 12-5 | ~기 짝이 없다 | | | |
| KWJ-L0184 | 12-6 | ~별(로) "By" | | | |
| KWJ-L0185 | 12-7 | ~건대 "I'll tell you..." | | | |
| KWJ-L0186 | 12-8 | 가운데 | | | |
| KWJ-L0187 | 12-9 | ~판 "Situation" | | | |
| KWJ-L0188 | 12-10 | ~이고 "Or Whatever" | | | |
| KWJ-L0189 | 12-11 | "Of course" ~고말고(요) | | | |
| KWJ-L0190 | 12-12 | ~바탕으로 "Based on" | | | |
| KWJ-L0191 | 12-13 | 십상이다 "It's bound to" | | | |
| KWJ-L0192 | 12-14 | "About to" ~락 말락 하다 & ~랑 말랑 하다 | | | |
| KWJ-L0193 | 12-15 | Particle (이)나마 | | | |
| KWJ-L0194 | 12-16 | 그지없다 - "Can't tell you how~" | | | |
| KWJ-L0195 | 12-17 | 위주 - Primarily, Mainly, Mostly | | | |

## 코스 공통

| 적용 범위 | 결정 | 출처 | 확인 상태 |
|---|---|---|---|
| 전 코스 | 수강생 공통 전제: 영어로 배운다. 국적과 문화를 모른다. 한국에 살지 않을 수 있고, 아는 한국 사람이 없을 수 있다 | Ji 확정 log 2026-12-02 20:40~22:45(outline Agent 필요사항 인터뷰, 수강생 공통 전제), 근거 ji_intention 논리-5 | 전 코스: 확정 근거 2026-12-02 |
| Hangul, Numbers, Level 1~12 | Romanization은 코스 전체에서 Hangul 섹션에서만 쓴다. Numbers 섹션과 Level 1부터는 쓰지 않는다 | Hangul-1 outline_ji Romanization, Ji 별도지정(2026-12-03), Ji 별도지정(2026-12-13): Numbers에도 쓰지 않는다, 코스 전체에서 Hangul 섹션 하나뿐 | Hangul: 확정 근거 2026-12-03 / Numbers, Level 1~12: 확정 근거 2026-12-13 |
| Hangul 전체 | 표준 romanization 대신 영어 화자가 읽는 대로 쓴 Ji의 표기를 쓴다(예: 어 = uh. 모음 표기 목록은 Hangul-3 항목). Hangul-4 outline_ji의 서(seo), 스(seu) 같은 표준 표기도 이 방식으로 맞춘다 | Hangul-3 outline_ji 어·기타 instruction, Ji 별도지정(2026-12-03) | Hangul: 확정 근거 2026-12-03 |
| Hangul 전체 | Hangul-1~7은 화면에 뜨는 한국어 예시 단어마다 Ji 표기로 romanization을 붙인다. 소리 변화 규칙을 설명할 때는 바뀌기 전과 바뀐 뒤를 둘 다 붙인다. 적는 법은 [Ji_romanization.md](02_Hangul/Ji_romanization.md) | Hangul-1 FINAL의 약속(romanization은 이 섹션에서만 본다), Ji 별도지정(2026-12-29) | Hangul: 확정 근거 2026-12-29 |
| Hangul 전체 | Hangul 레슨은 한국어를 처음 시작하는 생초보자를 위한 것이다 | Ji 별도지정(2026-12-03, Hangul-6 레벨 확인) | Hangul: 확정 근거 2026-12-03 |
| Hangul 전체 | 자음 세 종류는 Plain, tense, aspirated로 통일한다. Hangul-4 outline_ji의 Basic, Aspirated, Tense (Double)와 Hangul-2 outline_ji의 double consonants도 이 용어로 맞춘다 | V8 Hangul-4 brainstorm, Ji 별도지정(2026-12-03) | Hangul: 확정 근거 2026-12-03 |
| Hangul-5, Level 1~12 | 동사가 활용할 때 생기는 fortition(신고 → 신꼬, 갈 거예요 → 갈 꺼예요, 남도록 → 남또록)은 Hangul-5에서 소리만 들려준다. 그 문법을 가르치는 레슨에서 발음도 같이 가르친다 | Hangul-5 draft v4_ji_02(Ji 2026-12-27 확인). 예 남도록은 Hangul-5 draft FINAL(Ji 2026-12-29 확정) | Hangul: 확정 근거 2026-12-28 / Level 1~12: 확인 전 |
| Hangul-5, Hangul-6, Level 1~12 | particle은 문장에서 단어의 역할을 나타낸다. Hangul-5는 화면에 obj., subj., topic으로 표시만 하고, Hangul-6는 그 표시가 역할을 나타낸 것이라는 데까지만 말한다. 정확히 어떻게 나타내는지는 Level 1부터 가르친다 | Ji 별도지정(2026-12-29), Hangul-5 draft FINAL | Hangul: 확정 근거 2026-12-29 / Level 1~12: 확인 전 |

---

## 레슨 항목

### Intro

#### Intro-2 How to study vocabulary

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 레슨 사이 | 확인 필요 | → Hangul-5: Hangul-5가 사전에서 Sino-Korean word를 알아보는 법(단어 옆 한자)을 이 레슨에서 자세히 다뤘다고 안내한다. 이 레슨에 넣을지 이 섹션 계획 때 확인한다 | Hangul-5 항목 레슨 사이 "← Intro-2" 행 |

- 상태: 확인 요청만

### Hangul

레벨 상태: Ji 확인 2026-12-03. golden sample 없음.

- 섹션 자료: [02_product/02_course_creation/production/02_Hangul/](02_Hangul/) 루트에 How to Read Korean in 20 Minutes.mp4, How to Write Korean in 20 Minutes.mp4가 있다. 편집용 클립이라 입력이 아니다(Ji 2026-12-02).

#### Hangul-1 Introduction to Hangul

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 꼭 이해시킬 것 | 확정 근거 2026-12-13 | 한국어를 배우려면 가장 먼저 알아야 하는 것이 한글이다. 알파벳 없이 영어를 배울 수 없다는 비유는 쓰지 않는다 | outline_ji Intro, V8 brainstorm 1. 비유를 뺌은 Hangul-1 draft FINAL(Ji 2026-12-13) |
| 꼭 이해시킬 것 | 확정 근거 2026-12-03 | 한글은 생긴 것과 달리 읽기 쉽다. 일부러 읽기 쉽게 설계됐다 | outline_ji 한글 탄생 배경 |
| 꼭 이해시킬 것 | 확정 근거 2026-12-13 | Romanization은 "비슷한" 소리일 뿐 "같은" 소리가 아니다. 처음에는 한글 소리를 Romanization으로 배울 수밖에 없지만, 한글을 배우고 나면 바로 버린다 | outline_ji Romanization, V8 brainstorm 1·비고. "비교하는 데만 쓴다"를 뺌은 Hangul-1 draft FINAL(Ji 2026-12-13, 대사퀄리티 지속개선 grilling 예비 R2 Q2) |
| 다루는 것 | 확정 근거 2026-12-13 | 첫머리를 인사로 연다. 코스를 산 학생이 처음 들어오는 레슨이라서다. 인사는 Ji가 따로 정한 레슨에만 쓴다 | Ji 별도지정(2026-12-13): Hangul-1 ji판(v8_ji_01) 메모, ji_01 grilling Round 2 Q3·Round 3 Q5 |
| 다루는 것 | 확정 근거 2026-12-13 | 한글이 생긴 배경(한글 전에는 Chinese character로 썼는데, 중국어와 한국어는 문장 구조부터 달라 읽고 쓰기가 아주 어려웠다. 그래서 1443년 세종대왕이 만듦), phonetic 문자 | outline_ji 한글 탄생 배경. 이유와 1443은 Hangul-1 draft FINAL(Ji 2026-12-13) |
| 다루는 것 | 확정 근거 2026-12-04 | native Korean word와 Sino-Korean word를 처음 소개한다. 한글이 생긴 배경에 이어(bridge), 오랫동안 Chinese character를 써 왔기 때문에 한국어에는 Sino-Korean word(약 60%)와 native Korean word가 있다고 설명한다. 한자는 배울 필요 없다 | outline_ji 한글 탄생 배경, Ji 별도지정(2026-12-04, Hangul-6 outline2 v3 피드백) |
| 다루는 것 | 확정 근거 2026-12-10 | native Korean word는 pure Korean이라고도 한다. 두 이름을 같이 소개한다 | Hangul-1 outline v2 (Ji 2026-12-09) |
| 다루는 것 | 확정 근거 2026-12-03 | syllable block: 자음 19개와 모음 21개, block마다 자음 하나와 모음 하나는 반드시, 받침은 간략히(덴, 판, 인). 영어와 음절을 세는 기준이 다르다(strength, day → 데이, pie → 파이) | outline_ji syllable block·영어와 syllable, V8 brainstorm 2 |
| 다루는 것 | 확정 근거 2026-12-13 | 한국어 발음은 영어 발음과 다르다: 모음을 흘리지 않고 끊는다(영어 o와 ㅗ), toy VS 오이 | outline_ji 한글 발음, V8 비고. toy는 Hangul-1 draft FINAL(Ji 2026-12-13, outline_ji의 Oy를 바꿈) |
| 다루는 것 | 확정 근거 2026-12-13 | 받침 발음이 영어와 다른 점: 끝소리를 끝까지 내지 않고 멈춘다(unreleased sounds, ㄱ ㄷ. ㄱ은 약·책, ㄷ은 dad VS 닫). ㄴ 받침은 다루지 않는다. 이 부분만 발췌한다 | raw `02_yt_md` Miss Vicky 받침 영상(YT-Hangul-1-14) 첫머리 Ji 메모. ㄱ ㄷ과 예는 Hangul-1 draft FINAL(Ji 2026-12-13) |
| 레슨 사이 | 확정 근거 2026-12-03 | → Hangul-2, Hangul-3: 글자마다 어떤 소리가 나는지는 다음 레슨부터 배운다. 여기서는 예시만 보인다 | outline_ji syllable block의 Disclaimer |
| 레슨 사이 | 확정 근거 2026-12-09 | → Hangul-3: Hangul-3은 이 레슨의 "block마다 자음 하나와 모음 하나"를 ㅇ, ㅡ placeholder 설명의 전제로 쓴다. stress 예는 Hangul-3이 직접 든다(Hangul-1의 음절 예는 strength, day, pie) | Hangul-3 outline_ji Basic vowels, Importance of ㅡ. Hangul-1 outline v1 보고 → 닫힘(2026-12-09): 2026-12-03 판은 "stress 예"를 이 레슨의 예로 적었으나 이 레슨의 예는 strength |
| 레슨 사이 | 확정 근거 2026-12-03 | → Hangul-4, Hangul-5: 받침 심화는 Hangul-4, 5에서 다룬다 | 위 Miss Vicky 영상 Ji 메모 |
| 레슨 사이 | 확정 근거 2026-12-03 | → Hangul-7: 한글을 빠르게 익히는 연습 방법은 섹션 마지막 레슨에 있으니 꼭 보고 그대로 연습하라고 말한다 | outline_ji Romanization |
| 레슨 사이 | 확정 근거 2026-12-03 | → Hangul-3: 이 레슨의 day, pie(영어는 모음 소리 둘을 한 음절로 침)와 Hangul-3의 "compound vowel은 영어 diphthong과 다르다(my, day)"가 같은 예로 이어진다 | Agent 추론. Hangul-1·3 outline_ji |
| 레슨 사이 | 확정 근거 2026-12-19 | → Hangul-4: unreleased 받침의 Dad VS 닫은 이 레슨에서 들려준다(닫은 뜻 없이 소리만). Hangul-4는 Dad VS 닫과 unreleased라는 이름을 다시 부르지 않고, 받침에서 끝소리를 막을 때 생기는 긴장으로 이어받는다 | Ji 별도지정(2026-12-03), Hangul-1 draft FINAL(Ji 2026-12-13, ji_01 grilling Round 1 Q3). Hangul-4 쪽은 Hangul-4 draft FINAL(Ji 2026-12-19) |
| 레슨 사이 | 확정 근거 2026-12-29 | → Hangul-6: Hangul-6은 native Korean word, Sino-Korean word를 다시 설명하지 않고 쓴다. Sino-Korean word인지 사전으로 안다는 것은 Hangul-5에서 들었으니 그 방법도 다시 설명하지 않는다 | Ji 별도지정(2026-12-04, Hangul-6 outline2 v3 피드백), Hangul-6 outline v10 |
| 자료 지정 | 확정 근거 2026-12-03 | Ji_draft는 outdated(지금 기준이 아님)다. 참고로만 쓴다 | raw `01_Ji_draft` 첫머리 Ji 메모(중간에 끊김), Ji 별도지정(2026-12-03) |
| 자료 지정 | 확정 근거 2026-12-03 | Romanization과 한글의 관계는 Amira 자료의 Microsoft Edge / Safari VS Chrome browser 비유로 설명한다 | outline_ji Romanization |

- 자료 메모: outline_ji [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/outline/outline_ji/Hangul-1_outline_ji.md](02_Hangul/1_Introduction_to_Hangul/outline/outline_ji/Hangul-1_outline_ji.md)(파일 날짜 2026-11-16). 레슨 흐름 전체가 있다. outline Agent는 반드시 읽는다. raw [02_Hangul/1_Introduction_to_Hangul/](02_Hangul/1_Introduction_to_Hangul/): 01_Ji_draft(Ji가 이 레슨용으로 1~3절만 남긴 사본, 첫머리 Ji 메모), 02_yt_md 3개(Miss Vicky 받침 영상은 첫머리 Ji 메모대로 unreleased 부분만), 03_Amira 1개(한글 전체를 복습한 수업).
- 상태: Ji 확인 2026-12-03. outline v2 Ji 확인 2026-12-09 ([production/02_Hangul/1_Introduction_to_Hangul/outline/Hangul-1_outline_v2.md](02_Hangul/1_Introduction_to_Hangul/outline/Hangul-1_outline_v2.md)). 영어 대사 최종본 Ji 확정 2026-12-13 ([production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_FINAL.md](02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_FINAL.md)). outline v3 Ji 확인 2026-12-13 ([production/02_Hangul/1_Introduction_to_Hangul/outline/Hangul-1_outline_v3.md](02_Hangul/1_Introduction_to_Hangul/outline/Hangul-1_outline_v3.md))

#### Hangul-2 Consonants

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 꼭 이해시킬 것 | 확정 근거 2026-12-03 | 자음 소리를 무작정 외우지 않고, 모양과 영어 단어를 잇는 visual 연상으로 기억한다(ㄱ은 Gun처럼 생겼고 G 소리, ㄴ은 Nose처럼 생겼고 N 소리) | V8 brainstorm 1, outline_ji Intro·Visual aid guide |
| 꼭 이해시킬 것 | 확정 근거 2026-12-03 | ㄴ이 ㄷ처럼, ㅁ이 ㅂ처럼 들리는 이유. Yes를 뜻하는 "네"가 "데"로 들리는 것은 굉장히 흔한 질문이다 | V8 brainstorm 2, outline_ji |
| 다루는 것 | 확정 근거 2026-12-03 | 네/데 예에서 "네"는 Yes라는 뜻만 간략히 알린다 | Ji 별도지정(2026-12-03) |
| 다루는 것 | 확정 근거 2026-12-03 | 기본자음 14개와 쌍자음 5개(총 19개). 자음마다 ㅏ를 붙이고 받침 자리에 같은 자음을 넣어(각, 난) 받침 소리를 맛보기로 보인다 | V8 brainstorm 1, outline_ji Consonants |
| 다루는 것 | 확정 근거 2026-12-03 | 자음마다 이름, stroke order, visual 이미지, romanization 비교(각 - Gag). ㄹ은 R도 L도 아님, 한국어에 V·F 소리가 없음(뷔, 포토), ㅇ은 위에서 소리 없음·아래에서 ng, 받침에서 D 소리가 나는 자음이 많음 | outline_ji Consonants |
| 다루는 것 | 확정 근거 2026-12-03 | 쌍자음은 기본 자음보다 힘을 주어 발음한다. 여기서는 소리만 들려준다(가 까, 다 따, 바 빠, 사 싸, 자 짜) | outline_ji Double Consonants |
| 레슨 사이 | 확정 근거 2026-12-03 | 1-3과 엮지 않는다. 1-3을 예고하지도 않는다. 한글만 배우는 레슨이기 때문이다 | Ji 별도지정(2026-12-03) |
| 레슨 사이 | 확정 근거 2026-12-03 | ← Hangul-1: 한글 구조와 영어와 다른 점을 짚고 시작한다 | outline_ji Intro |
| 레슨 사이 | 확정 근거 2026-12-03 | → Hangul-3: 모음은 아직 배우지 않았지만 ㅏ를 붙여 읽는다 | outline_ji Consonants |
| 레슨 사이 | 확정 근거 2026-12-03 | → Hangul-3: Hangul-3은 여기서 배운 소리 없는 ㅇ을 모음의 placeholder로 쓴다 | Hangul-3 outline_ji Basic vowels |
| 레슨 사이 | 확정 근거 2026-12-03 | → Hangul-4: ㅅ이 받침에서 D 소리가 나는 것과 쌍자음을 바르게 발음하는 법은 Hangul-4에서 자세히 배운다 | outline_ji ㅅ, Double Consonants |
| 레슨 사이 | 확정 근거 2026-12-03 | → Hangul-4, Hangul-5: 받침 소리 심화는 Hangul-4, 5에서 한다 | V8 brainstorm 1 |
| 레슨 사이 | 확정 근거 2026-12-19 | → Hangul-4: outline_ji ㄷ 절의 Dad와 닫 설명은 이 레슨에서 하지 않는다. Dad VS 닫은 Hangul-1이 들려줬고, Hangul-4는 받침에서 끝소리를 막을 때 생기는 긴장으로 이어받는다 | Ji 별도지정(2026-12-03), Hangul-4 draft FINAL(Ji 2026-12-19) |
| 자료 지정 | 확정 근거 2026-12-03 | visual learning은 앱 Teuida를 만든 회사의 creator Nelson이 알려 준 방법이다. Credit을 반드시 준다 | outline_ji Intro |
| 자료 지정 | 확정 근거 2026-12-03 | `01 Consonant visualization.jpg`로 가르친다 | V8 brainstorm 1, outline_ji Visual aid guide |
| 자료 지정 | 확정 근거 2026-12-03 | ㄹ 발음은 QR 코드로 YouTube shorts(https://www.youtube.com/shorts/_UvTShEbZEg)를 보게 한다 | outline_ji ㄹ |
| 자료 지정 | 확정 근거 2026-12-03 | ㄴ·ㅁ이 ㄷ·ㅂ처럼 들리는 이유는 매핑된 raw 자료의 설명을 발췌한다 | outline_ji why ㄴ sounds like ㄷ |

- 자료 메모: outline_ji [02_product/02_course_creation/production/02_Hangul/2_Consonants/outline/outline_ji/Hangul-2_outline_ji.md](02_Hangul/2_Consonants/outline/outline_ji/Hangul-2_outline_ji.md)(파일 날짜 2026-11-12). 레슨 흐름 전체가 있다. outline Agent는 반드시 읽는다. 레슨 폴더 `display/`에 `01 Consonant visualization.jpg`, `Hangul Stroke Order – A Simple Visual Guide.mp4`. raw [02_Hangul/2_Consonants/](02_Hangul/2_Consonants/): 01_Ji_draft(Hangul-01 초안 전체 사본, 참고), 02_yt_md 4개(ㄹ 발음, ㄴ이 ㄷ처럼 들리는 이유 두 개, Miss Vicky 발음 팁). ㄴ·ㅁ의 원인 설명은 raw끼리 다르다(YT-Hangul-2-4: 혀 위치와 비음 약화, 2-5: 비음 약화만, 2-6: 혀가 앞니에 더 가까움). Miss Vicky 발음 팁은 Hangul-2·3·4에 같은 사본이 있고, raw index 엑셀 새매핑 열은 "각 관련 내용 레슨의 발음 Tip 가져오기"라고 적는다. 06_ext_sources `표준 발음법 발췌.md`(표준 발음법 제2항, 자음 19개).
- 상태: Ji 확인 2026-12-03. outline v1 Ji 확인 2026-12-15(셀프 점검 없이 v1 그대로 대사 입력으로, Hangul-2 바퀴 grilling Round 1 Q2·Round 2 Q2) ([production/02_Hangul/2_Consonants/outline/Hangul-2_outline_v1.md](02_Hangul/2_Consonants/outline/Hangul-2_outline_v1.md)). 영어 대사 최종본 Ji 확정 2026-12-16 ([production/02_Hangul/2_Consonants/draft/Hangul-2_draft_FINAL.md](02_Hangul/2_Consonants/draft/Hangul-2_draft_FINAL.md))

#### Hangul-3 Vowels

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 꼭 이해시킬 것 | 확정 근거 2026-12-03 | ㅡ는 초보자에게 가장 중요한 모음 중 하나다. 자음이 혼자 설 수 없을 때 placeholder 모음이 되어 영어 외래어 약 10,000개를 읽게 해 준다(stress → 스트레스, 4음절) | outline_ji Importance of ㅡ |
| 꼭 이해시킬 것 | 확정 근거 2026-12-03 | compound vowel은 영어 diphthong과 다르다. gliding 없이 한 음절로 끝난다 | outline_ji Compound vowels |
| 꼭 이해시킬 것 | 확정 근거 2026-12-03 | ㅐ/ㅔ, ㅒ/ㅖ, ㅚ/ㅙ/ㅞ는 같은 소리로 생각하면 된다. 차이를 배우는 것은 pointless하다. 어느 것을 쓰는지는 규칙이 없어 단어마다 익힌다. 대신 한국어는 거의 쓰인 대로 읽는다 | outline_ji Compound vowels |
| 다루는 것 | 확정 근거 2026-12-03 | 기본 모음 10개(가로 5, 세로 5)를 ㅇ과 짝지어 소리 내기, 획이 둘이면 Y, 쓰는 자리(긴 세로 획은 자음 오른쪽, 긴 가로 획은 아래), ㅡ 발음법 두 가지, compound vowel 11개와 그 짜임(모양과 소리) | outline_ji |
| 다루는 것 | 확정 근거 2026-12-03 | 모음 옆에는 표준 romanization이 아니라 Ji가 정한 표기를 넣는다(ㅐ,ㅔ = eh, ㅒ,ㅖ = yeh, ㅚ/ㅙ/ㅞ = weh, 와 = wa, 위 = wi, 워 = wuh, 의 = ui). 의는 영어에 없는 소리라 romanization을 믿지 말라고 말한다 | outline_ji 기타 instruction |
| 레슨 사이 | 확정 근거 2026-12-09 | ← Hangul-1: block마다 자음 하나와 모음 하나가 필요하다는 것을 ㅇ, ㅡ placeholder 설명의 전제로 쓴다. stress 예는 이 레슨이 직접 든다(Hangul-1의 음절 예는 strength, day, pie) | outline_ji Basic vowels, Importance of ㅡ. Hangul-1 outline v1 보고 → 닫힘(2026-12-09): 2026-12-03 판은 stress 예도 Hangul-1에서 온다고 적음 |
| 레슨 사이 | 확정 근거 2026-12-03 | ← Hangul-2: 지난 시간에 배운 소리 없는 ㅇ을 placeholder로 쓴다 | outline_ji Basic vowels |
| 레슨 사이 | 확정 근거 2026-12-03 | → Hangul-4: 다음 레슨에서 자음을 더 자세히 보고 받침을 배우기 시작한다 | outline_ji Closure |
| 레슨 사이 | 확정 근거 2026-12-03 | ← Hangul-1: Hangul-1의 day, pie와 여기 diphthong 설명(my, day)이 같은 예로 이어진다 | Agent 추론. Hangul-1·3 outline_ji |
| 자료 지정 | 확정 근거 2026-12-03 | Hongdae guy 영상(credit @seansolo, "Do you live alone"), Brother 으 영상을 넣는다 | outline_ji Importance of ㅡ, ㅡ 발음법 |

- 자료 메모: `outline_ji` [02_product/02_course_creation/production/02_Hangul/3_Vowels/outline/outline_ji/Hangul-3_outline_ji.md](02_Hangul/3_Vowels/outline/outline_ji/Hangul-3_outline_ji.md)(파일 날짜 2026-11-12). 레슨 흐름 전체가 있다. outline Agent는 반드시 읽는다. V8 brainstorm은 "`outline_ji.md`로 대체"다. 레슨 폴더 `display/`에 `Brother_으.mp4`, `Do you live alone.mp4`. raw [02_Hangul/3_Vowels/](02_Hangul/3_Vowels/): 01_Ji_draft(Hangul-01 초안 전체 사본, 참고), 02_yt_md 3개, 03_Amira 1개, 06_ext_sources `표준 발음법 발췌.md`(표준 발음법 제3~5항: 모음, 단모음·이중모음, ㅢ·ㅖ 발음).
- 상태: Ji 확인 2026-12-03. [영어 대사 최종본](02_Hangul/3_Vowels/draft/Hangul-3_draft_FINAL.md) Ji 확정 2026-12-18. outline v1(FINAL에서 거꾸로 씀) Ji 확인 2026-12-19 ([02_product/02_course_creation/production/02_Hangul/3_Vowels/outline/Hangul-3_outline_v1.md](02_Hangul/3_Vowels/outline/Hangul-3_outline_v1.md))

- 제작 준비: [Dwight 지시서](02_Hangul/3_Vowels/지시서/261217_Hangul-3_v1_dwight_01_대사_지시서.md)의 칸 7에서 Hangul-2 피드백을 이어받는다.

#### Hangul-4 Consonant types & Batchim

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 꼭 이해시킬 것 | 확정 근거 2026-12-03 | 이 레슨은 다음 레슨(sound change rule)의 prerequisite다 | outline_ji Intro |
| 꼭 이해시킬 것 | 확정 근거 2026-12-19 | ㅅ은 영어 s보다 부드러운 소리다(Think "Smooth"). ㅆ은 sound의 s에 가깝다 | outline_ji 2, 4. romanization 대표 예를 뺌은 Hangul-4 draft FINAL(Ji 2026-12-19) |
| 꼭 이해시킬 것 | 확정 근거 2026-12-03 | 쌍자음은 받침을 발음할 때 입안에 생기는 긴장을 유지하고 다음 소리로 넘어가는 것이 핵심이다 | outline_ji 4-2 |
| 다루는 것 | 확정 근거 2026-12-03 | 자음의 세 종류와 짝: ㄱ ㅋ ㄲ / ㄷ ㅌ ㄸ / ㅂ ㅍ ㅃ / ㅈ ㅊ ㅉ, ㅅ ㅆ은 따로 | V8 brainstorm·비고, outline_ji 1 |
| 다루는 것 | 확정 근거 2026-12-03 | ㅅ의 aspirated 소리는 sh다. ㅣ와 y 소리 모음을 만날 때 난다(샤, 셔, 쇼, 슈, 시) | outline_ji 3 |
| 다루는 것 | 확정 근거 2026-12-19 | 받침 자리에서 음절을 깔끔하게 끊을 수 있는 소리는 7개(ㄱ ㄴ ㄷ ㄹ ㅁ ㅂ ㅇ)뿐이다. ㄱ ㅋ ㄲ는 ㄱ, ㄷ ㅌ ㅅ ㅆ ㅈ ㅊ는 ㄷ, ㅂ ㅍ는 ㅂ. 뒤에 음절이 없을 때로 한정한다 | V8 brainstorm·비고, outline_ji 4. 발받침과 "원칙적으로"를 뺌, "cut off clean"(Hangul-2)에서 7개의 이유를 줌은 Hangul-4 draft FINAL(Ji 2026-12-19) |
| 다루는 것 | 확정 근거 2026-12-03 | 쌍자음으로 시작하는 단어는 앞에 상상의 받침을 두고 읽는다(꼬리, 따로, 빠르다, 싸다, 짜다) | outline_ji 4-2 |
| 다루는 것 | 확정 근거 2026-12-19 | 겹받침(Double batchim): 11개 중 ㄽ은 오늘날 거의 쓰지 않아 빼고 10개, 받침 자리에만 온다, 음절 하나일 때는 dominant letter 하나만, 받침 7개 소리 가운데 하나로 발음한다(ㄺ ㄻ ㄿ만 둘째 글자) | V8 brainstorm, outline_ji Compound 받침. ㄽ 문구(외곬 같은 현대어가 있음)와 7개 소리로 잇기는 Hangul-4 draft FINAL(Ji 2026-12-19) |
| 다루는 것 | 확정 근거 2026-12-19 | 다루지 않는다: 받침과 문법의 관계(받침에 따라 붙는 문법이 달라짐, 화창하다 → 화창한 날), 받침의 뜻(발받침), romanization이 실제 소리를 못 담는 대표 예, 실제 단어 20개쯤 읽기 연습. Ji가 draft에서 지웠다(발받침은 일부러, 읽기 연습은 필요없음, Ji 2026-12-19) | outline_ji Intro·2·추가 instruction에 있던 것, Hangul-4 draft FINAL(Ji 2026-12-19) |
| 레슨 사이 | 확정 근거 2026-12-03 | ← Hangul-2: Hangul-2에서 알려 주겠다고 한 ㅅ 발음법과 쌍자음 발음법을 여기서 이어받는다 | outline_ji 2, 4, 4-2 |
| 레슨 사이 | 확정 근거 2026-12-03 | ← Hangul-1, Hangul-2: 받침 소리 심화를 여기서 시작한다 | Hangul-1 raw Ji 메모, V8 Hangul-2 brainstorm |
| 레슨 사이 | 확정 근거 2026-12-03 | ← Hangul-3: Hangul-3이 다음 레슨에서 받침을 배운다고 예고한다 | Hangul-3 outline_ji Closure |
| 레슨 사이 | 확정 근거 2026-12-19 | ← Hangul-2: Hangul-2 outline_ji ㄷ 절에 있던 Dad와 닫 설명은 여기서도 하지 않는다. 받침 7개 소리(악, 앋, 압)에서 끝소리를 막을 때 생기는 긴장으로만 이어받는다 | Ji 별도지정(2026-12-03), Hangul-4 draft FINAL(Ji 2026-12-19) |
| 레슨 사이 | 확정 근거 2026-12-19 | ← Hangul-1: Hangul-1이 Dad VS 닫과 unreleased를 들려줬다(닫은 뜻 없이 소리만). 여기서는 그 이름과 예를 다시 부르지 않고, 받침에서 끝소리를 막을 때 생기는 긴장으로 이어받는다 | Hangul-1 draft FINAL(Ji 2026-12-13, ji_01 grilling Round 1 Q3), Hangul-4 draft FINAL(Ji 2026-12-19) |
| 레슨 사이 | 확정 근거 2026-12-27 | → Hangul-5: 뒤에 다른 음절이 올 때 바뀌는 소리(sound change rule)는 다음 레슨에서 배운다. 받침 뒤 된소리(악기 → 아끼)는 여기서 쌍자음 발음 요령으로 미리 보이고, Hangul-5가 이것을 sound change rules라고 부르며 이어받는다 | outline_ji 4, 4-2. 부르는 이름은 Hangul-5 draft v4_ji_02(Ji 2026-12-27 확인) |
| 레슨 사이 | 확정 근거 2026-12-03 | → Hangul-5: 겹받침 뒤에 모음이나 자음이 올 때의 발음(앉아, 읽는 등)은 Hangul-5에서 다룬다. 여기서는 음절 하나로 한정한다 | Ji 별도지정(2026-12-03), outline_ji Compound 받침 |
| 자료 지정 | 확정 근거 2026-12-03 | 자음 종류 설명은 Go Billy #7(Double and Strong Consonants)에서, ㅅ 설명은 Go Billy How to pronounce ㅅ and ㅆ에서 발췌한다 | outline_ji 1, 2 |

- 자료 메모: `outline_ji` [02_product/02_course_creation/production/02_Hangul/4_Consonant_types_Batchim/outline/outline_ji/Hangul-4_outline_ji.md](02_Hangul/4_Consonant_types_Batchim/outline/outline_ji/Hangul-4_outline_ji.md)(파일 날짜 2026-10-28). 레슨 흐름 전체가 있다. outline Agent는 반드시 읽는다. raw [02_Hangul/4_Consonant_types_Batchim/](02_Hangul/4_Consonant_types_Batchim/): 01_Ji_draft 2개(types of consonants, compound 받침. 옛 번호, 참고), 02_yt_md 7개, 03_Amira 3개(Day03 Part1은 180행에서 끊김), 06_ext_sources `표준 발음법 발췌.md`(표준 발음법 제8~11항: 받침 대표음, 겹받침). outline_ji의 ㅂ 묶음 예시 "[Show 앞 and 앞]"은 실수로 보이고(압, 앞), Closure 문단이 Compound 받침 절 앞에 있다.
- 상태: Ji 확인 2026-12-03. outline v1 Ji 확인 2026-12-18(대사 작성 진행 지시) ([02_product/02_course_creation/production/02_Hangul/4_Consonant_types_Batchim/outline/Hangul-4_outline_v1.md](02_Hangul/4_Consonant_types_Batchim/outline/Hangul-4_outline_v1.md)). 영어 대사 최종본 Ji 확정 2026-12-19 ([production/02_Hangul/4_Consonant_types_Batchim/draft/Hangul-4_draft_FINAL.md](02_Hangul/4_Consonant_types_Batchim/draft/Hangul-4_draft_FINAL.md)). outline v2(FINAL의 논리를 옮김) Ji 확인 2026-12-19 ([02_product/02_course_creation/production/02_Hangul/4_Consonant_types_Batchim/outline/Hangul-4_outline_v2.md](02_Hangul/4_Consonant_types_Batchim/outline/Hangul-4_outline_v2.md))

#### Hangul-5 Sound Change rules

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 꼭 이해시킬 것 | 확정 근거 2026-12-03 | 소리 변화는 한글 읽기를 일부러 어렵게 만든 것이 아니라 발음을 더 편하게 하려고 있다. 영어에서도 일어난다 | outline_ji 1 |
| 꼭 이해시킬 것 | 확정 근거 2026-12-03 | 학습자가 한글을 배울 때 가장 큰 장벽을 느끼는 구간이다. 이해하기 쉽고 organized된 방법으로 알려 준다 | outline_ji 2 |
| 다루는 것 | 확정 근거 2026-12-03 | 닭이는 실생활에서 [다기]로 발음된다. 이 발음을 기준으로 한다. 표준 발음법 제14항 해설은 [달기]라고 적는다 | Ji 별도지정(2026-12-03, 원어민 확인), worklog 2026-09-27 |
| 다루는 것 | 확정 근거 2026-12-03 | V8의 "ㅂ sound change"는 ㅂ 받침의 비음화(합니다 → 함니다)다. ㅂ 불규칙 활용은 1-12 Irregular Verbs #1에서 다룬다 | V8 Hangul-5 brainstorm, Ji 별도지정(2026-12-03) |
| 다루는 것 | 확정 근거 2026-12-29 | 받침 rules, Consonant Assimilation(자음동화), linking(연음), nasalization, ㅂ sound change, Exceptions to the rule(맛없다, 효과 등). FINAL에서 이것을 linking, fortition, nasalization, ㄴ과 ㄹ의 변화, ㅎ, palatalization, ㄴ insertion으로 나눠 다룬다. Consonant Assimilation이라는 이름은 쓰지 않는다 | V8 brainstorm, Hangul-5 draft FINAL(Ji 2026-12-29 확정) |
| 다루는 것 | 확정 근거 2026-12-29 | Sino-Korean word의 ㄹ 뒤 된소리(실수 → 실쑤)와, 앞말이 받침으로 끝나 사이시옷을 쓸 수 없는 합성어의 된소리(물고기 → 물꼬기)를 여기서 다룬다. Hangul-6에서는 빵집, 해장국처럼 짝이나 예로만 부르고 원리는 다시 설명하지 않는다 | Ji 별도지정(2026-12-04, Hangul-6 outline2 v1·v2 피드백). 예에서 해장국을 뺌은 Hangul-5 draft v4_ji_02(Ji 2026-12-27 확인). Hangul-6에서 부르는 범위는 Hangul-6 outline v10 |
| 다루는 것 | 확정 근거 2026-12-29 | ㄴ insertion(표준 발음법 제29항, 예: 꽃잎 → 꼰닙처럼 ㄴ이 덧나는 소리)을 다룬다. Hangul-6이 여기서 배운 ㄴ insertion으로 나뭇잎을 설명하기 때문이다 | Ji 별도지정(2026-12-04, Hangul-6 outline2 v4 갱신안). 예 꽃잎은 Hangul-5 draft FINAL(깻잎은 Hangul-6에서 다룬다). 까닭은 Hangul-6 대사 FINAL |
| 다루는 것 | 확정 근거 2026-12-29 | palatalization의 조건(ㄷ, ㅌ 받침 + 이, 여, 히, 혀)을 충족해도 compound word이면 ㄴ insertion이 일어난다(겉이불 [건니불], 밭일 [반닐]). compound word가 아니면 그대로 palatalization이다(같이 [가치], 끝이 [끄치]) | Ji 별도지정(2026-12-29), Hangul-5 draft FINAL |
| 다루는 것 | 참고 | Ji의 예전 자료(Ji_draft, Amira 수업)는 받침을 Amplifier(ㄱ ㄷ ㅂ), Nasal(ㄴ ㄹ ㅁ ㅇ), ㅎ으로 나눠 규칙을 설명했다. 아래 자료 지정(설명 방식은 raw 우선)의 후보다. Ji가 참고로 두기로 했다(2026-12-03) | raw Ji-Hangul-5-2, Amira-Hangul-5-2·5-3 |
| 레슨 사이 | 확정 근거 2026-12-27 | ← Hangul-4: 받침과 발음법을 recap한다. 쌍자음 발음법에서 본, 받침과 뒤 음절이 서로 영향을 주는 현상을 sound change rules라고 부르며 시작하고, Hangul-4의 맥락을 그대로 이어간다 | outline_ji 1, 2. 부르는 이름은 Hangul-5 draft v4_ji_02(Ji 2026-12-27 확인) |
| 레슨 사이 | 확정 근거 2026-12-03 | ← Hangul-1, Hangul-2: 받침 소리 심화를 Hangul-4와 나눠 맡는다 | Hangul-1 raw Ji 메모, V8 Hangul-2 brainstorm |
| 레슨 사이 | 확정 근거 2026-12-03 | ← Hangul-4: 겹받침 뒤에 모음이나 자음이 올 때의 발음은 여기서 다룬다(표준 발음법 제14항, 이 레슨 raw 발췌) | Ji 별도지정(2026-12-03) |
| 레슨 사이 | 확정 근거 2026-12-03 | → Hangul-6: 사이시옷 뒤의 된소리와 ㄴ 소리(빗물 → 빈물, 깻잎 → 깬닙)는 여기서 다루지 않고 Hangul-6에서 가르친다. 사이시옷 개념을 먼저 배워야 설명할 수 있기 때문이다 | Ji 별도지정(2026-12-03) |
| 레슨 사이 | 확정 근거 2026-12-29 | → Hangul-6: particle이 붙은 말은 여기서 화면에 obj., subj., topic이라고 표시만 한다(꽃을, 닭이, 옷은). 이 표시가 문장에서 단어의 역할을 나타낸 것이라는 설명은 Hangul-6에서 하고, 정확히 어떻게 나타내는지는 Level 1부터 배운다 | Ji 별도지정(2026-12-29), Hangul-5 draft FINAL |
| 레슨 사이 | 확정 근거 2026-12-29 | → Hangul-6: compound word인지에 따라 소리가 갈린다는 논리를 Hangul-6가 꽃이 [꼬치]와 옛이야기 [옌니야기], 밭이 [바치]와 겉이불 [건니불]로 이어받는다 | Ji 별도지정(2026-12-29), Hangul-6 대사 FINAL |
| 레슨 사이 | 확정 근거 2026-12-27 | ← Intro-2: Sino-Korean word인지 사전에서 찾아보는 법은 여기서 설명하지 않는다. 자세히 다룬 Intro-2로 돌아가 보라고 안내한다. 영향: Intro-2 | Hangul-5 draft v4_ji_02(Ji 2026-12-27 확인) |
| 자료 지정 | 확정 근거 2026-12-03 | 가르칠 sound change rule의 종류는 국립국어원 표준 발음법(raw `06_ext_sources/표준 발음법 발췌.md`, 제12~29항)을 기준으로 정한다. 그 규칙을 설명하는 방식은 raw(Ji_draft, YouTube, Amira)를 우선한다 | outline_ji 2, Ji 별도지정(2026-12-03) |
| 자료 지정 | 확정 근거 2026-12-27 | Ji_draft의 영어 예 Kindness → Kain nis, Did you → D' Jew를 보여 준다 | outline_ji 1. I don't know → I dunno를 뺌은 Hangul-5 draft v4_ji_02(Ji 2026-12-27 확인) |

- 자료 메모: `outline_ji` [02_product/02_course_creation/production/02_Hangul/5_Sound_change_rules/outline/outline_ji/Hangul-5_outline_ji.md](02_Hangul/5_Sound_change_rules/outline/outline_ji/Hangul-5_outline_ji.md)(파일 날짜 2026-11-16). 레슨의 틀과 자료 지정이 있고 규칙 목록은 없다(규칙은 V8 brainstorm과 기준 자료). outline Agent는 반드시 읽는다. raw [02_Hangul/5_Sound_change_rules/](02_Hangul/5_Sound_change_rules/): 01_Ji_draft 2개(batchim sound change rules, compound 받침. 옛 번호, 참고), 02_yt_md 7개, 03_Amira 7개, 06_ext_sources `표준 발음법 발췌.md`(표준 발음법 제12~16항 받침의 발음, 제17~22항 음의 동화, 제23~28항 경음화, 제29항 ㄴ 첨가). V8의 "효과"는 raw 어디에도 없다.
- 상태: Ji 확인 2026-12-03. 영어 대사 최종본 Ji 확정 2026-12-29([Hangul-5_draft_FINAL.md](02_Hangul/5_Sound_change_rules/draft/Hangul-5_draft_FINAL.md)). outline은 [Hangul-5_outline_v7.md](02_Hangul/5_Sound_change_rules/outline/Hangul-5_outline_v7.md)(Ji 지시로 FINAL에 맞춤 2026-12-29)

#### Hangul-6 Spacing & Special Rules: 띄어쓰기 & 사이시옷

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 꼭 이해시킬 것 | 확정 근거 2026-12-03 | 띄어쓰기는 뜻을 바꿀 수 있다. Hangul 레슨은 생초보자를 위한 것이라(코스 공통 표), 이것을 가장 직관적이고 짧은 예시로 보인다 | Ji 별도지정(2026-12-03), raw YT-Hangul-6-1, 6-3 |
| 꼭 이해시킬 것 | 확정 근거 2026-12-03 | 사이시옷은 새 단어를 만드는 규칙이 아니다. 이미 있는 단어를 나눠 이해하고 바르게 발음하는 데 쓴다 | raw YT-Hangul-6-2 |
| 다루는 것 | 확정 근거 2026-12-03 | 사이시옷은 소유격과 다른 개념이다. "squished version of 의"라고 설명하지 않는다 | Ji 별도지정(2026-12-03) |
| 다루는 것 | 확정 근거 2026-12-29 | 사이시옷 뒤의 소리를 여기서 다룬다. 사이시옷 개념을 먼저 배워야 설명할 수 있어서 Hangul-5에서 옮겨 왔다. ㅅ 뒤의 소리는 fortition 하나가 아니다. 만나는 글자에 따라 nasalization(빗물 → 빈물)이나 ㄴ insertion(나뭇잎 → 나문닙, 깻잎 → 깬닙)이 된다는 것을 찻집에 이어서 설명한다. 새 규칙은 주지 않는다 | Ji 별도지정(2026-12-03), raw HTSK-Hangul-6-1, 표준 발음법 제30항, Hangul-6 대사 FINAL |
| 다루는 것 | 확정 근거 2026-12-29 | Ji가 이 레슨 raw로 따로 복사해 온 사이시옷 블록의 예(김칫국, 찻집). 조건은 목록으로 주지 않고 단어로 보인다(찻집, 뒷다리, 햇빛, 빗소리, 빗물, 나뭇잎, 깻잎, 새집, 피자집, 맥주병). 받침이 있는 compound word는 빵집만 찻집의 짝으로 다시 부른다. 블록의 물고기는 다루지 않는다(Hangul-5). 이 블록의 "의" 설명은 쓰지 않는다(위 행) | raw YT-Hangul-6-2 끝 "Ji가 별도로 복사해 옴" 블록, Hangul-6 대사 FINAL |
| 다루는 것 | 확정 근거 2026-12-29 | 띄어쓰기 기본 규칙(단어마다 띄움)과 띄어쓰기가 생긴 역사. particle은 앞말에 붙여 쓰고, 문장에서 단어의 역할을 나타낸다는 데까지만 말한다. 자세한 것은 Level 1부터 가르친다 | raw YT-Hangul-6-1, 6-3, Hangul-6 outline v10 |
| 다루는 것 | 확정 근거 2026-12-29 | 사이시옷 표기 조건의 예외(외래어, Sino-Korean끼리). Sino-Korean끼리는 소리가 바뀌어도 ㅅ을 쓰지 않는다(맥주병). ㅅ을 쓰는 예외 여섯 가운데 숫자, 횟수만 보인다 | raw HTSK-Hangul-6-1, Hangul-6 대사 FINAL |
| 다루는 것 | 확정 근거 2026-12-03 | raw의 띄어쓰기 규칙 예는 상당수가 아직 배우지 않은 문법(조사, 이다/아니다, 하다 동사, 보조 동사)을 전제한다 | Agent 추론. raw YT-Hangul-6-1 |
| 레슨 사이 | 확정 근거 2026-12-29 | ← Hangul-5: 이 앞의 받침 소리가 particle이면 linking이나 palatalization, compound word면 ㄴ insertion으로 갈린다는 것을 꽃이 [꼬치]와 옛이야기 [옌니야기], 밭이 [바치]와 겉이불 [건니불]로 이어받는다 | Ji 별도지정(2026-12-29), Hangul-6 대사 FINAL |
| 레슨 사이 | 확정 근거 2026-12-29 | ← Hangul-5: Hangul-5 화면에 obj., subj., topic이라고 표시만 한 것(꽃을, 닭이, 옷은)을 이어받아, particle이 문장에서 단어의 역할을 나타낸다고 설명한다 | Ji 별도지정(2026-12-29), Hangul-6 outline v10 |
| 레슨 사이 | 확정 근거 2026-12-27 | ← Hangul-4, Hangul-5: 사이시옷 뒤 된소리는 Hangul-4에서 미리 본 받침 뒤 된소리와 Hangul-5의 sound change rules(fortition)를, ㄴ 소리는 Hangul-5의 소리 변화를 전제한다 | Agent 추론, Hangul-6 outline2 v2(Ji 2차 v1 피드백 2026-12-04). 부르는 이름은 Hangul-5 draft v4_ji_02(Ji 2026-12-27 확인) |
| 레슨 사이 | 확정 근거 2026-12-29 | ← Hangul-1: native Korean word와 Sino-Korean word가 무엇인지는 Hangul-1에서 배웠다. 여기서는 다시 설명하지 않는다. Sino-Korean word인지 사전으로 안다는 것은 Hangul-5에서 들었으니 그 방법도 다시 설명하지 않는다 | Ji 별도지정(2026-12-04, Hangul-6 outline2 v3 피드백), Hangul-6 outline v10 |

- 자료 메모: `outline_ji` 있음: [Hangul-6_outline_ji.md](02_Hangul/6_Spacing_Special_Rules_띄어쓰기_사이시옷/outline/outline_ji/Hangul-6_outline_ji.md)(Ji가 draft v1, v2를 보고 직접 쓴 피드백, 2026-12-29). Ji의 판단은 V8 brainstorm, raw YT-Hangul-6-2 끝 블록, 레벨 확인(2026-12-03) 때 Ji가 정한 것이다. Ji의 자료 지정은 없다. raw [02_Hangul/6_Spacing_Special_Rules_띄어쓰기_사이시옷/](02_Hangul/6_Spacing_Special_Rules_띄어쓰기_사이시옷/): `02_yt_md` 3개(띄어쓰기 가이드, 사이시옷, 띄어쓰기 역사), `04_HTSK` 1개(사이시옷 규칙이 가장 자세함), `06_ext_sources` 2개(`표준 발음법 발췌.md`: 제28항, 제30항 사이시옷 발음. [한글 맞춤법 발췌.md](<../../01_raw/01_by_level_lesson/02_Hangul/6_Spacing_Special_Rules_띄어쓰기_사이시옷/06_ext_sources/한글 맞춤법 발췌.md>): 제2항, 제30항 사이시옷 표기, 제5장 띄어쓰기 제41~50항).
- 상태: Ji 확인 2026-12-03. 산출물 폐기 2026-12-08: 옛 산출물(outline1 v8, outline2 v4, outline v4, draft v1~v4)로 나온 대사는 쓰레기였다. 앞으로 나올 결과물이 오염되지 않게 [_archive/261208_Hangul-6_초기화/](../../../_archive/261208_Hangul-6_초기화/)로 폐기했다. 출발점이나 참고로 쓰지 않고, 실패 사례를 분석하는 용도로만 쓴다(Ji 2026-12-08, production_guide_v3 §0). 영어 대사 최종본 Ji 확정 2026-12-29([Hangul-6_draft_FINAL.md](02_Hangul/6_Spacing_Special_Rules_띄어쓰기_사이시옷/draft/Hangul-6_draft_FINAL.md)). outline은 [Hangul-6_outline_v11.md](02_Hangul/6_Spacing_Special_Rules_띄어쓰기_사이시옷/outline/Hangul-6_outline_v11.md)(Ji 지시로 FINAL에 맞춤 2026-12-30)

#### Hangul-7 How to practice 한글

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 꼭 이해시킬 것 | 확정 근거 2026-12-03 | 한글을 억지로 외우지 않는다. 타자 연습으로 손가락 움직임이 한글을 muscle memory에 새기게 한다. Ji가 직접 고안한 방법이다 | outline_ji 첫머리, V8 brainstorm |
| 꼭 이해시킬 것 | 확정 근거 2026-12-03 | 모바일보다 컴퓨터를 쓴다. 제대로 공부할 거면 이 코스도 컴퓨터로 듣는다 | V8 brainstorm, outline_ji Use a Computer |
| 다루는 것 | 확정 근거 2026-12-03 | 범위는 outline_ji의 타자 연습이다. V8 brainstorm 첫 줄(Mnemonics, practice drills, writing practice, Stroke order, Pronunciation Tips)은 다루지 않는다. 자음 visual 연상과 stroke order는 Hangul-2가 다룬다 | V8 Hangul-7 brainstorm, Hangul-7 outline_ji, Ji 별도지정(2026-12-03) |
| 다루는 것 | 확정 근거 2026-12-03 | Typing 게임 웹사이트 주소 공유, 한글 키보드와 자판 스티커 Amazon Affiliate link 공유 | V8 brainstorm |
| 레슨 사이 | 확정 근거 2026-12-03 | 다음에 무엇을 배운다고 예고하지 않는다. 학생은 한글을 배운 뒤 Numbers로 가도 되고 Level 1로 바로 가도 된다. "start learning the Korean language for real"은 Level 1에서 시작하는 말이라 여기서 쓰지 않는다. Closure는 outline Agent가 기획한다 | Hangul-7 outline_ji Closure(Ji 수정), Ji 별도지정(2026-12-03) |
| 레슨 사이 | 확정 근거 2026-12-03 | ← Hangul-1: Hangul-1이 빠른 연습 방법은 섹션 마지막 레슨에 있다고 예고한다 | Hangul-1 outline_ji Romanization |
| 자료 지정 | 확정 근거 2026-12-03 | `outline_ji` 지정대로 커리큘럼 업데이트 이전의 [Hangul-05_how_to_memorize_한글_ji_draft.md](../../01_raw/01_by_level_lesson/02_Hangul/7_How_to_practice_한글/01_Ji_draft/Hangul-05_how_to_memorize_한글_ji_draft.md)를 polish한다. 이 레슨에서는 이 Ji_draft가 base다(outline_ji 본문은 이 초안에서 끝 Closure만 다르다) | Hangul-7 outline_ji 첫머리, Ji 별도지정(2026-12-03) |
| 자료 지정 | 확정 근거 2026-12-03 | 필요한 resource 링크는 별도 첨부 자료에 정리해 두었으니 내려받으라고 안내한다 | outline_ji 첫머리 |

- 자료 메모: `outline_ji` [02_product/02_course_creation/production/02_Hangul/7_How_to_practice_한글/outline/outline_ji/Hangul-7_outline_ji.md](02_Hangul/7_How_to_practice_한글/outline/outline_ji/Hangul-7_outline_ji.md)(파일 날짜 2026-10-28). 첫머리 지시 아래 본문은 raw `Ji_draft`와 같은 글이고, 끝의 Moving Forward는 Ji가 Closure("outline agent가 기획한다")로 바꿨다(2026-12-03). outline Agent는 반드시 읽는다. [02_Hangul/](02_Hangul/) 레벨 폴더에 `How to Write Korean in 20 Minutes.mp4`. `outline_ji`가 말하는 "별도로 첨부한 자료"(resource 링크 정리)의 위치는 확인하지 못했다. raw [7_How_to_practice_한글/](../../01_raw/01_by_level_lesson/02_Hangul/7_How_to_practice_한글/): 01_Ji_draft 1개.
- 상태: Ji 확인 2026-12-03. outline v4 Ji 확인 2026-12-30 ([Hangul-7_outline_v4.md](02_Hangul/7_How_to_practice_한글/outline/Hangul-7_outline_v4.md)). 영어 대사 최종본 Ji 확정 2026-12-30 ([Hangul-7_draft_FINAL.md](02_Hangul/7_How_to_practice_한글/draft/Hangul-7_draft_FINAL.md))

### Level 1

레벨 상태: 예시. 1-2, 1-3, 1-10은 형식을 보이려고 쓴 예시 항목이다. Level 1 레슨 계획을 짤 때 일괄 갱신한다(Ji, 2026-12-03).

#### 1-2 Showing Respect (golden sample)

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 레슨 사이 | 확정 근거 2026-12-01 | → 1-10: 요(Informal High)와 니다(Formal High)의 차이, 곧 정확히 언제 쓰는지는 1-10에서 가르친다. 그 구분에는 "습니다에는 context marker를 함께 쓸 수 없다"가 필요하다. 1-2에서는 예고만 한다. | V8 1-2 brainstorm, Ji 지적 log 2026-11-27(1-2 v4→v5 인터뷰, [_archive/261205_lessons정리/Level_1/2_Showing_Respect/1-2_v5/1-2_v4tov5_edit_log.md](../../../_archive/261205_lessons정리/Level_1/2_Showing_Respect/1-2_v5/1-2_v4tov5_edit_log.md) 24행), Ji 확인 2026-12-01(근거표 논리-3 행 24) |
| 레슨 사이 | 기록 근거 | → 1-3: 1-3은 1-2의 네 가지 구분을 전제로 "Yes/No에는 존댓말과 반말 두 가지뿐"이라고 말한다. | 1-3 outline_ji 2)의 1 |
| 레슨 사이 | 참고 | → 1-13: Honorific & Humble Speech는 1-13 레슨이다. 1-2에서는 용어만 소개한다. | V8 1-2 brainstorm의 용어 목록, V8 1-13 Title |
| 레슨 사이 | 참고 | → 1-20: Plain form은 1-20 레슨이다. 1-2에서는 언제 쓰이는지 간략히만 다룬다. | "간략히"는 V8 1-2 brainstorm(기록 근거), 1-20과의 연결은 V8 1-20 Title |

- 자료 메모: golden sample. 레슨 계획이 아니라 확정 전 판이 출발점이다. 남은 일은 대사 revision(영어 원어민 기준)이다(Ji, 2026-12-03). 판: [02_product/02_course_creation/production/Level_1/2_Showing_Respect/](Level_1/2_Showing_Respect/)의 [1-2_draft_v9_ji_03.md](Level_1/2_Showing_Respect/draft/1-2_draft_v9_ji_03.md)(Ji가 v9를 직접 고친 ji판), [1-2_draft_v10_ji_04.md](Level_1/2_Showing_Respect/draft/1-2_draft_v10_ji_04.md)(Ji가 2026-12-22 다 고침. FINAL 확정 전)와 [1-2_draft_v9_to_ji_03_수정기록.md](Level_1/2_Showing_Respect/수정기록/1-2_draft_v9_to_ji_03_수정기록.md)(Ji가 Agent v9에서 무엇을 고쳤는지. 다음 Agent 판을 쓸 때 보려고 남김, Ji 2026-12-05). 지난 판은 [_archive/261205_lessons정리/Level_1/2_Showing_Respect/](../../../_archive/261205_lessons정리/Level_1/2_Showing_Respect/). raw [Level_1/2_Showing_Respect/](Level_1/2_Showing_Respect/): 01_Ji_draft, 02_yt_md(참고).
- 상태: golden sample. 초안, Ji 확인 전

#### 1-3 Yes & No

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 꼭 이해시킬 것 | 기록 근거 | 단순히 "how to say yes and no in Korean"이 아니라, 상황에 따라 존댓말 네/예·반말 응/어, 존댓말 아니요·반말 아니가 어떻게 쓰이는지 | 1-3 outline_ji 1) |
| 꼭 이해시킬 것 | 기록 근거 | 한국어는 영어와 완전히 다른 언어라서 Yes/No 같은 단순한 말도 쓰임새가 다르다 | 1-3 outline_ji 2)의 1 |
| 꼭 이해시킬 것 | 기록 근거 | 부정 의문문에 답할 때 한국어는 질문의 부정에 동의하는지로 답해서 영어와 반대가 된다 | 1-3 outline_ji 2)의 6 |
| 다루는 것 | 기록 근거 | 네와 예의 느낌 차이, 응과 어의 느낌 차이, 아니요와 아니, 아니요와 아니에요의 차이, 네와 아니의 여러 쓰임(listening cue, filler word 아니 등), 부정 의문문에 답하기 | 1-3 outline_ji 2), V8 1-3 brainstorm |
| 레슨 사이 | 기록 근거 | ← 1-2: 1-2에서 배운 네 가지 speech level을 짚고, Yes/No에는 그 구분이 없고 존댓말과 반말 둘뿐이라고 말한다. | 1-3 outline_ji 2)의 1 |
| 레슨 사이 | 기록 근거 | → 1-7: 아니에요는 아니다(to not be)의 활용형이다. 아니다는 1-7에서 자세히 배운다. | 1-3 outline_ji 2)의 3-2 |
| 레슨 사이 | 참고 | → 1-15: 부정 의문문(안 추워?)은 부정문 레슨 1-15보다 앞에 나온다. | V8 1-15 Title, 1-3 outline_ji 2)의 6 예문 |
| 자료 지정 | 확인 필요 | V8 비고는 "Ji_Draft 내용을 기본 뼈대로 사용"이라고 한다. Ji_draft는 Ji가 참고 자료(outdated)로 정했고, 이 레슨에는 더 나중에 쓴 outline_ji(2026-11-13)가 있다. Ji_draft를 뼈대로 쓸지 묻는다. | V8 1-3 비고와 Ji 결정(2026-12-03, Ji_draft는 참고)이 갈림. Agent 추천: outline_ji를 따르고 Ji_draft는 참고 |

- 자료 메모: `outline_ji` [02_product/02_course_creation/production/Level_1/3_Yes_No/outline/outline_ji/1-3_outline_ji.md](Level_1/3_Yes_No/outline/outline_ji/1-3_outline_ji.md)(Ji, 2026-11-13). Ji가 원한 흐름과 꼭 넣을 것·피할 것(예문은 최대한 단순하게, 예문 앞 disclaimer, 4MAT·CLEAR)이 있다. outline Agent는 반드시 읽는다. 클립: 레슨 폴더 `display/`의 mp4 7개(`outline_ji`가 쓰는 Tressuni 클립 포함). raw [Level_1/3_Yes_No/](Level_1/3_Yes_No/): 01_Ji_draft, 02_yt_md, 03_Amira(참고).
- 상태: 초안, Ji 확인 전

#### 1-10 Present & Past tense Conjugation

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 꼭 이해시킬 것 | 기록 근거 | present와 past를 한 레슨에서 같이 배운다. 변형 pattern이 거의 같기 때문이다 | 1-10 outline_ji Intro |
| 꼭 이해시킬 것 | 기록 근거 | formal(ㅂ/습니다)은 만들기 쉬워도 남용하면 부자연스럽다. ㅂ/습니다는 그 자체가 context marker라서 다른 context marker를 붙일 수 없고, 그래서 문장에 감정과 맥락을 실을 수 없다 | 1-10 outline_ji(요 VS 니다 앞부분) |
| 꼭 이해시킬 것 | 기록 근거 | 격식 있는 상황에서도 한국인은 요와 니다를 섞어 쓴다 | 1-10 outline_ji "Difference between 요 VS 니다" |
| 다루는 것 | 기록 근거 | regular verb conjugation(Informal 먼저, Formal 다음), present와 past, ㅂ/습니다, 요 VS 니다 | 1-10 outline_ji |
| 레슨 사이 | 기록 근거 | ← 1-9: conjugation이 verb ending에서 이뤄진다는 것과 Stem·Branch·Leaf·Fruit 비유를 recap한다. | 1-10 outline_ji Intro |
| 레슨 사이 | 확정 근거 2026-12-01 | ← 1-2: 1-2가 예고한 요(Informal High)와 니다(Formal High)의 차이, 곧 정확히 언제 쓰는지를 여기서 가르친다. | V8 1-2 brainstorm, Ji 지적 log 2026-11-27(1-2 v4→v5 인터뷰, [_archive/261205_lessons정리/Level_1/2_Showing_Respect/1-2_v5/1-2_v4tov5_edit_log.md](../../../_archive/261205_lessons정리/Level_1/2_Showing_Respect/1-2_v5/1-2_v4tov5_edit_log.md) 24행), Ji 확인 2026-12-01(근거표 논리-3 행 24) |
| 레슨 사이 | 기록 근거 | ← 1-2: 1-2에서 알려 준 Informal/Formal High/Low를 다시 짚는다. | 1-10 outline_ji Intro |
| 레슨 사이 | 확인 필요 | → 1-18: outline_ji는 "we learned about 잖아"라고 하는데, 잖아 같은 context marker는 V8에서 1-18(Context markers #1)이다. 1-10 시점에는 아직 배우지 않았다. | 1-10 outline_ji와 V8 순서가 갈림 |

- 자료 메모: `outline_ji` [02_product/02_course_creation/production/Level_1/10_Present_Past_tense_Conjugation/outline/outline_ji/1-10_outline_ji.md](Level_1/10_Present_Past_tense_Conjugation/outline/outline_ji/1-10_outline_ji.md)(Ji, 419줄). 레슨 흐름 전체가 있다. outline Agent는 반드시 읽는다. V8 brainstorm은 "`outline_ji.md`로 대체"다. raw [Level_1/10_Present_Past_tense_Conjugation/](Level_1/10_Present_Past_tense_Conjugation/): 01_Ji_draft, 02_yt_md, 03_Amira, 04_HTSK(참고).
- 상태: 초안, Ji 확인 전
