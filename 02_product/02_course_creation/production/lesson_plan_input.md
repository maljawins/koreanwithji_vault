# 레슨 계획 (lesson_plan_input)

상태: 2026-12-03 형식 초안, 2026-12-04 머리 정리. 코스 개요 표의 식별자, 레슨, Title은 Curriculum Map V8에서 옮겼고, 레슨 핵심은 1-2, 1-3, 1-10, Hangul-1~7, Numbers-1~7을 채웠다. 코스 공통 표에 한글 섹션에서 정한 행을 썼다. 레슨 항목은 한글 섹션(Hangul-1~7, Ji 확인 2026-12-03), Numbers 섹션(Numbers-1~7, Ji 확인 2026-12-30)과 형식을 보이려고 쓴 Level 1 예시(1-2, 1-3, 1-10, Ji 확인 전)다.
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
| KWJ-L0011 | Numbers-1 | 2 Number systems | 확정 근거 2026-12-30 | 한국어에 숫자 체계가 둘인 까닭을 숫자의 세 용도(cardinal, ordinal, nominal)로 이해하고, 어느 용도에 Sino-Korean과 Native-Korean을 쓰는지 안다. | Numbers-1 outline_ji, Ji 별도지정(2026-12-30) |
| KWJ-L0012 | Numbers-2 | Sino-Korean numbers | 확정 근거 2026-12-30 | 일부터 십까지로 큰 수까지 만드는 logic과 네 자리씩 끊는 법, 0과 음수를 익히고, Sino-Korean 숫자를 번호(nominal)뿐 아니라 영어로는 cardinal 같은 돈, 점수, 온도에도 쓴다는 것을 안다. | Numbers-2 outline_ji, Ji 별도지정(2026-12-30), Numbers-2 draft FINAL(분·초를 점수로 바꿈, 2027-01-01) |
| KWJ-L0013 | Numbers-3 | Native Korean numbers | 확정 근거 2026-12-30 | 세는 데 쓰는 Native-Korean 숫자를 하나부터 아흔아홉까지 익히고, 어디에, 어디까지 쓰는지 안다. | Numbers-3 outline_ji, Ji 별도지정(2026-12-30) |
| KWJ-L0014 | Numbers-4 | How to count | 확정 근거 2026-12-30 | 명사 + 숫자 + counter 순서로 사물, 사람, 동물을 구별해 세고, 한두 개 같은 어림수와 몇 개예요? 같은 질문, 서수(첫 번째, 두 번째 / 일등, 일 위, 일 학년)를 말할 줄 안다. | Numbers-4 outline_ji, Ji 별도지정(2026-12-30) |
| KWJ-L0015 | Numbers-5 | Dates & Time | 확정 근거 2027-01-02 | 연, 월, 일, 요일과 시, 분, 초를 말하고, 오늘, 내일, 올해 같은 말을 쓰고, 날과 주와 달의 길이를 세고, 며칠을 바르게 쓴다. | V8 Numbers-5 brainstorm, Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| KWJ-L0016 | Numbers-6 | Doing Math in Korean | 확정 근거 2026-12-30 | 더하기, 빼기, 곱하기, 나누기와 배, 분수를 한국어로 말할 줄 안다. | V8 Numbers-6 brainstorm |
| KWJ-L0017 | Numbers-7 | Age | 확정 근거 2026-12-30 | Korean age와 international age의 차이, 살과 세의 차이, 빠른 년생이 무엇인지 이해한다. | V8 Numbers-7 brainstorm |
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
| Numbers 전체 | 어떤 쓰임에 왜 Sino-Korean이나 Native-Korean을 쓰는지 확인된 이유가 없으면, 이유를 만들지 않고 "그냥 이렇게 쓴다"고 말한다. 돈과 온도에 Sino-Korean을 쓰는 확정된 이유는 조사에서 찾지 못했다 | Ji 별도지정(2026-12-30). 조사: [국립국어원 온라인가나다](https://korean.go.kr/front/onlineQna/onlineQnaView.do?mn_id=&pageIndex=1&qna_seq=333297&searchCondition=&searchKeyword=)(수를 읽는 방법은 규정으로 일률적으로 정해진 바가 없다), [우형식, 새국어생활 2006 가을](https://www.korean.go.kr/nkview/nklife/2006_3/2006_0313.pdf) 166~168쪽(경향만 있고 반례가 있다) | Numbers: 확정 근거 2026-12-30 |
| Numbers 전체 | 대사에서 영어로 읽는 숫자는 아라비아 숫자가 아니라 eleven, twenty처럼 영어 스펠링으로 적는다. 한국어로 읽는 숫자는 한글로, 화면에 띄우는 숫자는 아라비아 숫자로 적는다 | Numbers-2 outline v5, Ji 승인(2027-01-01): Numbers 전체로 넓힘 | Numbers: 확정 근거 2027-01-01 |
| Numbers 전체 | 화면에 발음 표시 [ ]를 따로 띄우지 않는다. 학생은 Hangul 섹션에서 발음을 이미 배웠다. 여덟아홉 [여더라홉]처럼 대사가 발음을 직접 설명하는 구간에만 띄운다 | Numbers-4 draft v8_ji_04에 적은 Ji 피드백(2027-01-02), Ji 별도지정(2027-01-02): Numbers의 다른 레슨에도 적용 | Numbers: 확정 근거 2027-01-02 |
| 전 코스 | lesson summary file은 레슨마다 하나씩 만든다. 만드는 때는 코스 영상이 다 완성된 뒤 한 번에다 | Ji 별도지정(2026-12-30) | 전 코스: 확정 근거 2026-12-30 |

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
| 다루는 것 | 확정 근거 2026-12-30 | 타자 연습 사이트 안내에 QR 코드는 넣지 않는다. 링크는 lesson summary file에 있다고 말한다 | Ji 별도지정(2026-12-30) |
| 레슨 사이 | 확정 근거 2026-12-03 | 다음에 무엇을 배운다고 예고하지 않는다. 학생은 한글을 배운 뒤 Numbers로 가도 되고 Level 1로 바로 가도 된다. "start learning the Korean language for real"은 Level 1에서 시작하는 말이라 여기서 쓰지 않는다. Closure는 outline Agent가 기획한다 | Hangul-7 outline_ji Closure(Ji 수정), Ji 별도지정(2026-12-03) |
| 레슨 사이 | 확정 근거 2026-12-03 | ← Hangul-1: Hangul-1이 빠른 연습 방법은 섹션 마지막 레슨에 있다고 예고한다 | Hangul-1 outline_ji Romanization |
| 자료 지정 | 확정 근거 2026-12-03 | `outline_ji` 지정대로 커리큘럼 업데이트 이전의 [Hangul-05_how_to_memorize_한글_ji_draft.md](../../01_raw/01_by_level_lesson/02_Hangul/7_How_to_practice_한글/01_Ji_draft/Hangul-05_how_to_memorize_한글_ji_draft.md)를 polish한다. 이 레슨에서는 이 Ji_draft가 base다(outline_ji 본문은 이 초안에서 끝 Closure만 다르다) | Hangul-7 outline_ji 첫머리, Ji 별도지정(2026-12-03) |
| 자료 지정 | 확정 근거 2026-12-03 | 필요한 resource 링크는 별도 첨부 자료에 정리해 두었으니 내려받으라고 안내한다 | outline_ji 첫머리 |

- 자료 메모: `outline_ji` [02_product/02_course_creation/production/02_Hangul/7_How_to_practice_한글/outline/outline_ji/Hangul-7_outline_ji.md](02_Hangul/7_How_to_practice_한글/outline/outline_ji/Hangul-7_outline_ji.md)(파일 날짜 2026-10-28). 첫머리 지시 아래 본문은 raw `Ji_draft`와 같은 글이고, 끝의 Moving Forward는 Ji가 Closure("outline agent가 기획한다")로 바꿨다(2026-12-03). outline Agent는 반드시 읽는다. [02_Hangul/](02_Hangul/) 레벨 폴더에 `How to Write Korean in 20 Minutes.mp4`. `outline_ji`가 말하는 "별도로 첨부한 자료"(resource 링크 정리)의 위치는 확인하지 못했다. raw [7_How_to_practice_한글/](../../01_raw/01_by_level_lesson/02_Hangul/7_How_to_practice_한글/): 01_Ji_draft 1개.
- 상태: Ji 확인 2026-12-03. outline v4 Ji 확인 2026-12-30 ([Hangul-7_outline_v4.md](02_Hangul/7_How_to_practice_한글/outline/Hangul-7_outline_v4.md)). 영어 대사 최종본 Ji 확정 2026-12-30 ([Hangul-7_draft_FINAL.md](02_Hangul/7_How_to_practice_한글/draft/Hangul-7_draft_FINAL.md)). outline v5(QR 코드를 뺌, Ji 지시 2026-12-30, Ji 확인 전) ([Hangul-7_outline_v5.md](02_Hangul/7_How_to_practice_한글/outline/Hangul-7_outline_v5.md))

### Numbers

레벨 상태: Ji 확인 2026-12-30. 그 뒤 Ji가 다시 검토하는 중이다. 확인 필요 행은 없다. golden sample 없음.

- 섹션 자료: Olleh rebelz의 Two Number Systems 영상은 Numbers-1, 2, 3, 6에, HTSK Lesson 10은 Numbers-2, 3, 4, 6에, Go Billy의 Korean Numbers (Sino & Pure)는 Numbers-1, 2, 3에 같은 글이 통째로 들어 있다. 잘라 둔 사본이 없어서, 어느 부분이 어느 레슨 몫인지는 자료가 아니라 표의 확정 행, outline_ji, V8로 가른다.
- 출처의 "9월 피드백": 2026-09-30의 range_set feedback. 디스크에는 없고 git `0836c806^`의 `_archive/course제작_streamline/2026-10-18/02_product/02_course_creation/01_lesson_spec/01_range_set/03_Numbers/`에 있다. 파일 번호는 옛 번호다(옛 4 = Dates & Time, 옛 5 = How to count).
- Ji_draft의 "다음 레슨" 예고는 How to count와 Dates & Time의 순서를 바꾸기 전 것이다(2026-11-03에 바꿈). 따르지 않는다.

#### Numbers-1 2 Number systems

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 꼭 이해시킬 것 | 확정 근거 2026-12-30 | 한국어에 숫자가 두 가지라고 어려워하지만, 영어도 한 가지만 쓰지 않는다(one, two, three / once, twice, thrice / first, second, third). 한국어도 용도에 따라 쓰는 숫자가 달라질 뿐이다 | outline_ji 1. 묶음의 순서는 Numbers-1 outline v1에 대한 Ji 피드백(2026-12-30) |
| 꼭 이해시킬 것 | 확정 근거 2026-12-30 | 숫자의 용도를 먼저 알아야 한다. 이것을 모르고 경우마다 어떤 숫자를 쓰는지 무작위로 배우면 골치 아파진다. 이 레슨은 숫자를 익히기 전에 기초 개념을 짚는 시간이다 | outline_ji 2 |
| 꼭 이해시킬 것 | 확정 근거 2026-12-30 | 그래서 한국어에는 number system이 2개다. cardinal에는 Native-Korean, nominal에는 Sino-Korean을 쓴다. ordinal은 Native-Korean이라고만 가르치지 않는다. 여기서 배운 것이 Numbers-4에서도 맞아야 한다 | outline_ji 2, Numbers-1 outline v1에 대한 Ji 피드백(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | Cardinal, Ordinal, Nominal이 각각 무엇인지. 영어는 cardinal에 one, two, three와 once, twice, thrice(횟수)를, ordinal에 first, second, third를, nominal에 다시 one, two, three를 쓴다 | outline_ji 2, Numbers-1 outline v1에 대한 Ji 피드백(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-31 | 영어의 숫자 묶음과 세 용도는 cardinal, ordinal, nominal 순서로 말한다. once, twice가 어느 용도인지 헷갈리는 것을 이 순서로 푼다. 한국어의 숫자는 cardinal, nominal을 먼저 말하고 ordinal을 뒤에 둔다 | Numbers-1 outline v1에 대한 Ji 피드백(2026-12-30), Agent 제안, Ji 승인(2026-12-31, Numbers-1 draft v3 보고 Q3) |
| 다루는 것 | 확정 근거 2026-12-30 | nominal의 뜻: 양이나 순서를 나타내지 않고, 대상을 구별하거나 식별하는 이름(label) 역할만 하는 숫자다 | Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-31 | 번호와 숫자의 차이를 짧은 side note로 설명한다. 숫자는 수를 적는 글자 자체다. 번호는 이름표로 붙이는 숫자라서 nominal에만 쓴다. phone number는 전화번호이고 전화 숫자가 아니다 | Ji 별도지정(2026-12-30), Ji 대사 피드백(Numbers-1 draft v2_ji_01, 2026-12-31), Ji 대사 피드백(Numbers-1 draft v4_ji_02, 2026-12-31) |
| 다루는 것 | 확정 근거 2026-12-31 | 한국어는 cardinal에 Native-Korean, nominal에 Sino-Korean을 쓴다. 여기서는 용도만 말하고, 한국어 숫자는 일과 하나만 보여 준다. 실제 숫자는 다음 레슨부터라고 예고한다 | outline_ji 2, Ji 대사 피드백(Numbers-1 draft v2_ji_01, 2026-12-31) |
| 다루는 것 | 확정 근거 2026-12-31 | 용도마다 드는 예: cardinal은 사물의 수(one apple, two apples)와 횟수(once, twice)로만 든다. nominal은 전화번호, zip code, 손흥민의 등번호 7. jersey number 대신 shirt number, soccer 대신 football이라고 한다 | Ji 별도지정(2026-12-30), Ji 대사 피드백(Numbers-1 draft v2_ji_01, 2026-12-31), Ji 대사 피드백(Numbers-1 draft v4_ji_02, 2026-12-31), raw YT-Numbers-1-5 |
| 다루는 것 | 확정 근거 2026-12-30 | 경계: Numbers-1은 개념만 다룬다. 답하는 질문은 "왜 숫자가 둘이고, 용도마다 어느 쪽을 쓰나"다. 숫자를 하나도 못 읽는 학생이 이해할 수 없는 것은 다루지 않는다. 잠정: 실제로 나온 outline을 보고 바꿀 수 있다 | Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2027-01-01 | ordinal을 Numbers-4와 맞게 말하는 문구: ordinal에는 둘 다 쓴다. Native-Korean으로 만드는 것도 Sino-Korean으로 만드는 것도 있다. 예는 들지 않는다 | Numbers-1 outline v2(Ji 확인 2026-12-30), Ji 확인(2026-12-31, Numbers-1 draft v5 보고 Q1), Ji 대사 확정(Numbers-1 draft FINAL, 2027-01-01) |
| 다루는 것 | 확정 근거 2026-12-31 | 뜻이 같은 단어가 둘인 것에서 숫자로 넘어간다. 사다(Native-Korean)는 buy와, 구매하다(Sino-Korean)는 purchase와 짝지어 설명하고, 같은 숫자도 일과 하나 둘이라고 잇는다 | Ji 대사 피드백(Numbers-1 draft v2_ji_01, 2026-12-31), Ji 대사 피드백(Numbers-1 draft v4_ji_02, 2026-12-31) |
| 다루는 것 | 확정 근거 2027-01-01 | 영어는 cardinal, ordinal, nominal이 다 one, two, three이거나 그것을 살짝 바꾼 것이다. three times, four times는 기본 숫자에 times를 붙인 것이고, fourth, fifth는 살짝 바뀐 것이다. 한국어는 용도에 따라 native Korean이나 Sino-Korean을 쓰는 것과 대비한다 | Ji 대사 피드백(Numbers-1 draft v2_ji_01, 2026-12-31), Ji 대사 피드백(Numbers-1 draft v4_ji_02, 2026-12-31), Ji 대사 확정(Numbers-1 draft FINAL, 2027-01-01) |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Hangul-1: Sino-Korean word와 native Korean word가 무엇인지 배웠다. 여기서는 숫자도 그 둘이 있다고 잇는다 | Hangul-1 draft FINAL 2부 |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Hangul-6: 숫자는 수 + 자, a character that represents a number라고 배웠다. 여기서 그 뜻을 다시 짚으며 번호와의 차이를 설명한다 | Ji 별도지정(2026-12-30)(Hangul-5라고 했지만 그 설명은 Hangul-6 대사에 있다), Hangul-6 draft FINAL |
| 레슨 사이 | 확정 근거 2026-12-30 | → Numbers-2: 다음 시간에 Sino-Korean numbers와 그 쓰임을 배운다고 예고한다 | outline_ji 3 |
| 레슨 사이 | 확정 근거 2026-12-30 | → Numbers-4: ordinal을 어떻게 만드는지는 how to count를 배울 때 자세히 알려 준다고 예고한다. outline_ji 2의 "Numbers-3에서"를 대신한다 | Ji 별도지정(2026-12-30), Numbers-1 outline v1에 대한 Ji 피드백(2026-12-30) |
| 레슨 사이 | 확정 근거 2026-12-31 | → Numbers-7: Olleh rebelz 영상은 내용이 많고 설명이 빨라서 Numbers 섹션을 끝낸 뒤 복습으로 보라고 권한다. 링크는 Numbers-7의 lesson summary file에 있다고 말한다 | Ji 대사 피드백(Numbers-1 draft v4_ji_02, 2026-12-31) |
| 자료 지정 | 확정 근거 2026-12-31 | Olleh rebelz 영상(YT-Numbers-1-5)을 뼈대로 쓴다. 대사에서는 그 영상에서 inspiration을 받았다고 밝힌다(똑같이 설명하는 것은 아니다). 02_yt_md의 다른 자료에서 가져올 수 있는 것은 가져온다 | outline_ji 2, 9월 피드백, Ji 별도지정(2026-12-30), Ji 대사 피드백(Numbers-1 draft v4_ji_02, 2026-12-31) |
| 자료 지정 | 확정 근거 2026-12-30 | Ji_draft(Ji-Numbers-1-1)는 쓰지 않는다. 완성도가 심히 낮다 | 9월 피드백, Ji 별도지정(2026-12-30) |

- 자료 메모: `outline_ji` [Numbers-1_outline_ji.md](03_Numbers/1_2_Number_systems/outline/outline_ji/Numbers-1_outline_ji.md)(Ji, 2026-11-03). 레슨 흐름이 있다. outline Agent는 반드시 읽는다. raw [1_2_Number_systems/](../../01_raw/01_by_level_lesson/03_Numbers/1_2_Number_systems/): 01_Ji_draft 1개(쓰지 않음), 02_yt_md 4개. Olleh rebelz 영상은 YT-Numbers-1-5다.
- 상태: Ji 확인 2026-12-30. outline v2 Ji 확인 2026-12-30 ([Numbers-1_outline_v2.md](03_Numbers/1_2_Number_systems/outline/Numbers-1_outline_v2.md)). 영어 대사 최종본 Ji 확정 2027-01-01 ([Numbers-1_draft_FINAL.md](03_Numbers/1_2_Number_systems/draft/Numbers-1_draft_FINAL.md)). outline v7(FINAL에 맞춤, 맞추는 것은 Ji 승인 2027-01-01) ([Numbers-1_outline_v7.md](03_Numbers/1_2_Number_systems/outline/Numbers-1_outline_v7.md))

#### Numbers-2 Sino-Korean numbers

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 꼭 이해시킬 것 | 확정 근거 2026-12-30 | Sino-Korean은 Chinese characters에서 온 숫자다. 저번 시간에 배운 nominal numbers에 쓰이고, 영어로는 cardinal 같은 돈, 온도, 분·초에도 쓰인다 | outline_ji 1, 2, Ji 별도지정(2026-12-30) |
| 꼭 이해시킬 것 | 확정 근거 2026-12-30 | 11은 십 뒤에 일(Ten one), 20은 십 앞에 이(Two tens)만 붙이면 된다. eleven, twelve처럼 따로 외울 단어가 없다 | outline_ji 4 |
| 다루는 것 | 확정 근거 2026-12-30 | 범위는 큰 수, 0, 음수, 온도, 돈(통화)까지다 | 9월 피드백, Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | 두음법칙 자체는 다루지 않는다. 받침이 없는 숫자 뒤에서 육이 륙으로 바뀌는 것은 넣는다 | 9월 피드백, Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | 일부터 십, 십일부터 백까지의 logic, Large Numbers and the Four-Digit Chunking Rule, Zero and Negatives, When to use Sino-Korean numbers | outline_ji 3~7 |
| 다루는 것 | 확정 근거 2026-12-30 | outline_ji 5(큰 수): 만 단위로 네 자리씩 끊기. outline_ji 6(0과 음수): 음수는 숫자 앞에 마이너스. 0은 영과 공 둘이고, 전화번호·우편번호는 공, 수학·온도·점수는 영. 주소의 숫자는 하나씩 읽지 않아 공의 예로 쓰지 않는다(2027-01-01 바꿈) | raw YT-Numbers-2-4 Teaching Points, Numbers-2 outline v5 |
| 다루는 것 | 확정 근거 2026-12-30 | 쓰임의 후보: 전화번호, 주소, 돈, 온도, 날짜, 분·초, 길이와 무게 같은 측정값 | raw Ji-Numbers-2-1, YT-Numbers-1-3, YT-Numbers-4-8, Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | 경계: Numbers-2는 Sino-Korean 심화다. 답하는 질문은 "Sino-Korean 숫자는 어떻게 만들고, 어디에 쓰나"다 | Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | 돈, 온도, 분·초를 설명하는 순서: (1) 저번에 cardinal은 Native-Korean이라고 배웠다. (2) 그러면 돈, 온도, 분·초도 영어로 생각하면 cardinal이니 Native-Korean일 것 같다. (3) 그런데 한국어는 Sino-Korean을 쓴다. 특별한 이유가 있는 게 아니라 그냥 이렇게 쓴다 | Ji 별도지정(2026-12-30). 쓰임은 raw Ji-Numbers-2-1, YT-Numbers-1-3, YT-Numbers-4-8 |
| 다루는 것 | 확정 근거 2026-12-30 | (3)을 납득시키는 영어 예 하나: 영어도 똑같이 II라고 쓰고 World War Two, Elizabeth the Second로 다르게 읽는다. 왜 그런지 따지지 않는다 | Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | (3)을 납득시키는 영어 예 둘: 영어의 돈도 100 dollars, 20 euros, pesos에는 s를 붙이는데 won, yen, yuan에는 붙이지 않는다(10,000 won). 왜 그런지 따지지 않고 그냥 그렇게 말한다 | Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | 학생이 걸릴 만한 곳: 100, 1,000, 10,000에는 보통 일을 붙이지 않는데(백, 천, 만) 억은 일억이라고 한다. 십육 [심뉵]은 Hangul-5에서 배운 소리 변화와 coherent하게 가르친다 | raw Ji-Numbers-2-1, YT-Numbers-4-1, YT-Numbers-4-7, Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2027-01-01 | 점수에는 점을 붙인다. 1부터 9까지는 점 앞에 받침이 있으면 쩜이고(일쩜, 육쩜, 칠쩜, 팔쩜), 삼점만 예외다. 백쩜, 영쩜, 빵쩜도 쩜이다 | Numbers-2 outline v5 |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Numbers-1: nominal은 Sino-Korean이고 번호는 nominal이라고 배웠다. 여기서 전화번호와 주소를 그 숫자로 읽는다 | outline_ji 2, Numbers-1 outline_ji 2, Ji 별도지정(2026-12-30) |
| 레슨 사이 | 확정 근거 2027-01-01 | ← Numbers-1: cardinal은 Native-Korean이라고 배웠다. 여기서 영어로는 cardinal 같은 돈, 점수, 온도에 한국어는 Sino-Korean을 쓴다고 넓힌다 | Ji 별도지정(2026-12-30), Numbers-2 draft FINAL |
| 레슨 사이 | 확정 근거 2027-01-01 | ← Numbers-1: 영어 숫자는 거의 다 one, two, three이거나 그것을 살짝 바꾼 것이라고 배웠다. 여기서 World War Two와 Elizabeth the Second, dollars와 won은 이유 없이 그냥 그렇게 말하는 예로만 쓴다. "영어도 숫자를 한 가지만 쓰지 않는다"를 떠올리게 하는 데는 쓰지 않는다 | Ji 별도지정(2026-12-30), Agent 제안, Ji 승인(2027-01-01), Numbers-1 draft FINAL |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Hangul-5: 받침과 다음 음절이 만나 소리가 바뀌는 것을 배웠다. 여기서 십육 [심뉵]을 그 ㄴ insertion과 nasalization으로 설명한다 | Agent 추론, Hangul-5 draft FINAL |
| 레슨 사이 | 확정 근거 2027-01-01 | ← Hangul-5: tension-maker 뒤와, Sino-Korean 단어의 ㄹ 받침 뒤 ㄷ, ㅅ, ㅈ에서 fortition이 일어난다고 배웠다. 여기서 점수의 점을 그 두 규칙으로 설명한다(육쩜, 백쩜 / 일쩜, 칠쩜, 팔쩜). 영쩜만 예외라고 하고, Hangul-6의 기쩜은 꺼내지 않는다 | Numbers-2 draft FINAL |
| 레슨 사이 | 확정 근거 2026-12-30 | → Numbers-3: 다음은 Native-Korean numbers라고 Closure에서 예고한다 | outline_ji 8 |
| 레슨 사이 | 확정 근거 2027-01-01 | → Numbers-3: native Korean 숫자는 99까지만 있어서 100부터는 물건을 세도 Sino-Korean이 필요하다고 일이백 명에서 한 번 말한다. 자세한 것은 Numbers-3에서 배운다 | Numbers-2 draft FINAL |
| 레슨 사이 | 확정 근거 2027-01-01 | → Numbers-3: 십팔이 욕과 소리가 비슷해서 native Korean으로 바꿔 말할 때가 많다고 말하고, 그 말은 다음 레슨에서 가르친다고 예고한다 | Numbers-2 draft FINAL |
| 레슨 사이 | 확정 근거 2027-01-01 | → Numbers-4: 일이백 명에서 명이 사람을 세는 unit이고 그런 말을 counter라고 한다는 것까지 말한다. 자세한 것은 Numbers-4에서 배운다 | Numbers-2 draft FINAL |
| 레슨 사이 | 확정 근거 2027-01-01 | → Numbers-6: 0.15를 영쩜일오로 읽는 것을 먼저 본다. 소수를 읽는 법은 Numbers-6에서 배운다 | Numbers-2 draft FINAL |
| 자료 지정 | 확정 근거 2026-12-30 | 02_yt_md에서 쓸 수 있는 설명은 다 쓴다(Olleh 영상의 Sino-Korean 부분 YT-Numbers-2-4 포함). 어떻게 쓸지는 Numbers-2 작업 중에 정한다. 뺀 것(2027-01-01): 쩔어 가사, Instagram의 113백만, 중국어 숫자 비교, 영상(above zero), 경 이상의 단위 | 9월 피드백, Ji 별도지정(2026-12-30), Numbers-2 outline v5 |

- 자료 메모: `outline_ji` [Numbers-2_outline_ji.md](03_Numbers/2_Sino-Korean_numbers/outline/outline_ji/Numbers-2_outline_ji.md)(Ji, 2026-11-03). 짧은 순서표다. outline Agent는 반드시 읽는다. raw [2_Sino-Korean_numbers/](../../01_raw/01_by_level_lesson/03_Numbers/2_Sino-Korean_numbers/): 01_Ji_draft 1개(참고. 온도, 돈, 수학까지 들어 있다), 02_yt_md 4개, 04_HTSK 2개.
- 상태: Ji 확인 2026-12-30. outline v5 Ji 확인 2027-01-01 ([Numbers-2_outline_v5.md](03_Numbers/2_Sino-Korean_numbers/outline/Numbers-2_outline_v5.md)). 영어 대사 최종본 Ji 확정 2027-01-01 ([Numbers-2_draft_FINAL.md](03_Numbers/2_Sino-Korean_numbers/draft/Numbers-2_draft_FINAL.md)). outline v10 Ji 확인 2027-01-01 ([Numbers-2_outline_v10.md](03_Numbers/2_Sino-Korean_numbers/outline/Numbers-2_outline_v10.md))

#### Numbers-3 Native Korean numbers

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 꼭 이해시킬 것 | 확정 근거 2027-01-01 | Native-Korean은 Cardinal numbers, 곧 뭘 세는 용도로 쓴다. 순 우리말, "pure" Korean이라는 뜻은 Hangul-1과 Numbers-1에서 배웠으니 여기서 다시 말하지 않는다 | outline_ji 1, 2, Numbers-3 draft v2_ji_01에서 Ji가 뺌(2027-01-01) |
| 꼭 이해시킬 것 | 확정 근거 2027-01-01 | Native-Korean은 아흔아홉까지밖에 없다. 백부터는 Sino-Korean이 필요하다. 101마리를 세는 법은 Numbers-4에서 가르친다 | outline_ji 4, Numbers-2 draft FINAL, Numbers-3 outline v1에 대한 Ji 피드백(2027-01-01) |
| 다루는 것 | 확정 근거 2026-12-30 | 서수는 다루지 않는다. outline_ji 5, 6에 남아 있지만 뺐다 | Ji 별도지정(2026-12-30): 같은 날 Round 20 Q1의 답(Numbers-3)을 바꿈 |
| 다루는 것 | 확정 근거 2026-12-30 | 하나부터 열, 그리고 열, 스물, 서른, 마흔, 쉰, 예순, 일흔, 여든, 아흔 | outline_ji 3, 4 |
| 다루는 것 | 확정 근거 2026-12-30 | 경계: Numbers-3은 Native-Korean 심화다. 답하는 질문은 "Native-Korean 숫자는 어떻게 세고, 어디에, 어디까지 쓰나"다 | Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2027-01-01 | Native-Korean을 어디에 쓰는지 말한다: Numbers-2에서 본 돈, 점수, 온도 같은 몇 가지 예외를 빼고 세는 것은 Native-Korean을 쓴다. 사람, 물건, 나이, 횟수는 이름만 댄다. 맛보기만 하고 다섯 명, 여든 살 같은 예는 들지 않는다 | Ji 별도지정(2026-12-30), Numbers-3 draft v4_ji_02에 적은 Ji 피드백(2027-01-01), raw YT-Numbers-1-3, YT-Numbers-4-8 |
| 다루는 것 | 확정 근거 2027-01-01 | 시간에 Native-Korean과 Sino-Korean이 같이 쓰인다는 것은 여기서 말하지 않는다. Numbers-4에서 예고한다 | Numbers-3 draft v4_ji_02에 적은 Ji 피드백(2027-01-01) |
| 레슨 사이 | 확정 근거 2026-12-31 | ← Numbers-1: cardinal은 Native-Korean이라고 배웠고, 숫자는 하나만 봤다. 여기서 그 숫자를 실제로 배운다 | Ji 별도지정(2026-12-30), Ji 대사 피드백(Numbers-1 draft v2_ji_01, 2026-12-31) |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Numbers-2: 이십은 십 앞에 이를 붙인 two tens라고 배웠다. 여기서는 그렇게 만들지 않고 스물, 서른을 따로 외운다고 비교한다 | Agent 제안, Ji 승인(2026-12-30, Numbers 수정 plan), Numbers-2 outline_ji 4 |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Numbers-2: 백을 배웠다. 여기서 아흔아홉 다음은 그 백을 쓴다고 잇는다 | Agent 제안, Ji 승인(2026-12-30, Numbers 수정 plan), outline_ji 4 |
| 레슨 사이 | 확정 근거 2027-01-01 | ← Numbers-2: native Korean 숫자는 99까지만 있어서 100부터는 물건을 세도 Sino-Korean이 필요하다고 한 번 들었다. 여기서는 새것처럼 말하지 않는다 | Numbers-2 draft FINAL |
| 레슨 사이 | 확정 근거 2027-01-01 | ← Numbers-2: 십팔이 욕과 소리가 비슷해서 native Korean으로 바꿔 말할 때가 많고, 그 말은 다음 레슨에서 배운다고 들었다. 여기서 열여덟을 가르치며 그 약속을 닫는다 | Numbers-2 draft FINAL |
| 다루는 것 | 확정 근거 2027-01-01 | 발음은 규칙을 하나씩 짚지 않는다. 앞서 배운 sound change rule의 예외가 있다고만 알리고 숫자마다 발음을 들려준다. 일곱은 ㄴ insertion이 생기지 않는다: 열일곱 [여릴곱], 스물일곱 [스무릴곱], 서른일곱 [서르닐곱], 아흔일곱 [아흐닐곱] | Numbers-3 outline v1과 draft v2_ji_01에 대한 Ji 피드백(2027-01-01) |
| 다루는 것 | 확정 근거 2027-01-01 | 전화번호 같은 nominal number를 읽을 때 일과 이가 비슷하게 들려 일을 하나, 이를 둘이라고 말하기도 한다 | Numbers-3 outline v1에 대한 Ji 피드백(2027-01-01), Numbers-3 draft v2_ji_01(2027-01-01), Numbers-3 draft v6_ji_03(2027-01-01), raw YT-Numbers-3-4 |
| 레슨 사이 | 확정 근거 2026-12-30 | → Numbers-4: 실제로 세는 방법은 다음 레슨에서 배운다고 예고한다 | outline_ji 6 |
| 레슨 사이 | 확정 근거 2027-01-01 | → Numbers-4: 세려면 counter가 필요하고, 숫자 몇 개는 counter 앞에서 조금 바뀐다고 예고한다. 어느 숫자인지는 말하지 않는다 | Numbers-3 draft v4_ji_02에 적은 Ji 피드백(2027-01-01), Numbers-3 draft v6_ji_03(2027-01-01) |
| 자료 지정 | 확정 근거 2026-12-30 | raw에서 쓸 수 있는 설명은 다 쓴다. Ji_draft는 뺀다 | 9월 피드백, Ji 별도지정(2026-12-30) |

- 자료 메모: `outline_ji` [Numbers-3_outline_ji.md](03_Numbers/3_Native_Korean_numbers/outline/outline_ji/Numbers-3_outline_ji.md)(Ji, 2026-11-03). 레슨 흐름이 있다. outline Agent는 반드시 읽는다. 5(Ordinal)와 6의 ordinal 설명은 Numbers-4로 갔으니 표의 확정 행을 따른다. raw [3_Native_Korean_numbers/](../../01_raw/01_by_level_lesson/03_Numbers/3_Native_Korean_numbers/): 01_Ji_draft 1개(쓰지 않음), 02_yt_md 4개, 04_HTSK 1개. YT-Numbers-3-4(Olleh rebelz)의 Native Korean 절은 50을 "신", 70을 "이른"으로 잘못 적었다. 맞는 말은 쉰, 일흔이고, 같은 영상의 Numbers-2 사본(YT-Numbers-2-4)에는 바르게 적혀 있다.
- 상태: Ji 확인 2026-12-30. outline v2 Ji 확인 2027-01-01 ([Numbers-3_outline_v2.md](03_Numbers/3_Native_Korean_numbers/outline/Numbers-3_outline_v2.md)). 영어 대사 최종본 Ji 확정 2027-01-01 ([Numbers-3_draft_FINAL.md](03_Numbers/3_Native_Korean_numbers/draft/Numbers-3_draft_FINAL.md)). outline v5 Ji 확인 2027-01-01 ([Numbers-3_outline_v5.md](03_Numbers/3_Native_Korean_numbers/outline/Numbers-3_outline_v5.md))

#### Numbers-4 How to count

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 꼭 이해시킬 것 | 확정 근거 2027-01-02 | Counting할 때는 Native-Korean을 쓰고, 숫자 뒤에 counter를 붙인다. 영어의 Two cups of coffee, A grain of salt와 같은 생각이다 | outline_ji 1, Numbers-4 draft FINAL(Ji 확정 2027-01-02) |
| 꼭 이해시킬 것 | 확정 근거 2026-12-30 | 올바른 순서는 Noun + 숫자 + counter다(연필 세 개). 영어는 숫자 + noun이다(Three pencils) | outline_ji 3 |
| 꼭 이해시킬 것 | 확정 근거 2026-12-30 | 중요한 것은 사물(개), 사람(명/분), 동물(마리)을 구별하는 것이다. 사람한테 개나 마리를 쓰면 굉장히 disrespectful하다 | outline_ji 4 |
| 꼭 이해시킬 것 | 확정 근거 2026-12-30 | 사물인데 counter를 모르면 "개"라고 하면 다 통한다. 책을 셀 때 권이 기억나지 않아 개라고 해도 틀린 것은 아니다 | outline_ji 4 |
| 다루는 것 | 확정 근거 2027-01-02 | 기간을 말하는 말(시간, 분, 초, 달, 개월, 년)은 여기서 가르치지 않는다. Numbers-5에서 가르친다. 여기서는 시간 단위에 Sino-Korean하고만 쓰는 counter가 많다고 4부에서 한 번 예고하고, 몇 시예요?는 질문으로만 가르친다 | Ji 별도지정(2026-12-30): Round 20 Q2, Numbers-4 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2026-12-30 | 서수를 여기서 자세히 가르친다. Native-Korean으로 만드는 번째(첫 번째, 두 번째)와 Sino-Korean으로 만드는 등(일등, 이등, 삼등), 위(일 위), 학년(일 학년)을 다 다룬다 | Ji 별도지정(2026-12-30), Numbers-1 outline v1에 대한 Ji 피드백(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | 번째와 등의 차이를 여기서 설명한다 | Numbers-1 outline v1에 대한 Ji 피드백(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | 살은 여기서 가르친다. 세는 Numbers-7에서 가르친다 | 9월 피드백, Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | counter는 종류가 많아 전부 가르치지 않는다. 종류를 조사해 레슨에서 가르칠 것을 고르고, 나머지는 lesson summary file로 넘긴다. 대사에는 나머지 counter는 summary file을 참조하라는 안내를 넣는다 | Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | counter 앞에서 하나 → 한, 둘 → 두, 셋 → 세, 넷 → 네, 스물 → 스무. 첫 예시는 가장 흔한 개로 든다 | outline_ji 2 |
| 다루는 것 | 확정 근거 2027-01-02 | 거의 모든 counter 앞에서 숫자가 같은 모양으로 바뀐다고 한 번 말하고, 새 counter마다 숫자를 하나씩 다시 세지 않는다 | Numbers-4 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | 정식 규칙은 아흔아홉까지 Native-Korean이다. 실생활에서는 원어민이 규칙을 늘 지키지는 않아서 20부터는 이십 개, 이십 마리도 쓴다. 살은 20이 넘어도 Native-Korean을 쓴다(스물다섯 살). "아무리 큰 수라도"라고는 하지 않는다. 팔십오 세라는 말이 있다 | Ji 별도지정(2026-12-30), Numbers-3 outline v1에 대한 Ji 피드백(2027-01-01), raw YT-Numbers-4-8, YT-Numbers-1-3, Numbers-4 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | 백은 늘 Sino-Korean이고, 그 뒤는 Native-Korean이 정식이다. 실생활에서는 백한 마리와 백일 마리를 둘 다 쓴다. 영화 제목 백한마리 달마시안은 공식으로 나온 작품이라 공식 규칙대로 읽는다 | Numbers-3 outline v1에 대한 Ji 피드백(2027-01-01), Numbers-4 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | counter의 뜻을 여기서 설명한다. 영어의 Two cups of coffee, A grain of salt와 비교한다 | outline_ji 1, Ji 별도지정(2026-12-30), Numbers-4 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2026-12-30 | 지폐를 셀 때는 만 원짜리 두 장, 금액을 말할 때는 이만 원이라고 한다. 예로만 보여 준다 | Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | 개, 명(분), 마리, 살, 장, 권 등. 사람을 셀 때 명과 분의 구분(Honorific은 간략히) | outline_ji 4 |
| 다루는 것 | 확정 근거 2027-01-02 | 가르칠 counter에 횟수를 세는 번(한 번, 두 번)도 넣는다. 번은 Sino-Korean과 쓰면 대개 nominal number다(손흥민 칠 번과 일곱 번) | Agent 제안, Ji 승인(2026-12-30, Numbers 수정 plan), raw 02_yt_md, 04_HTSK, Numbers-4 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | 회와 점은 Sino-Korean하고만 쓰는 counter다. 회(일 회, 이 회)는 횟수를 더 격식 있게 세는 말이고 글에서 자주 본다. 점은 Numbers-2에서 배운 것을 다시 짚는다(구십구 점) | Numbers-4 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | One to two부터 Eight to nine까지 다 가르친다: 한두, 두세, 서너 혹은 세네, 네다섯, 대여섯(special case), 여서일곱, 일고여덟, 여덟아홉[여더라홉]. 어림수는 범위라 영어로 or이 아니라 to로 옮긴다. 여덟아홉은 글자가 그대로이고 소리에서만 ㅂ이 빠진다. 10단위는 Sino-Korean이다(일이십 명부터 팔구십 명까지). 서너와 세네는 둘 다 쓰이고 interchangeable이지만, 현대에는 세네가 더 흔하다. 예닐곱이라는 말이 있지만 거의 쓰이지 않는다. 아홉열부터는 쓰이지 않는다 | outline_ji 5, 6, Ji 별도지정(2026-12-30): 서너를 더함, Numbers-4 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | How many: 몇 + counter. 몇 개예요?, 몇 분이세요?, 몇 살이세요?, 몇 시예요?와 대답 세 개예요, 세 명이에요를 통째로 익힌다. 받침에 따른 이에요/예요는 설명하지 않고 1-5에 맡긴다. 사람에 관한 질문은 honorific verb가 있어서 세요로 끝난다고 짧게 말한다 | outline_ji 끝 절(How many), Numbers-4 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | Ordinal numbers(first, second, third): 첫 번째, 두 번째, 세 번째, 네 번째. 첫 번째부터 차례로 보인다. 다섯 번째부터는 Native-Korean 그대로다 | Numbers-3 outline_ji 5, Numbers-4 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | 가르치는 counter: 개, 명, 분, 마리, 권, 장, 잔, 병, 대, 번, 회, 살. 점은 복습이다. lesson summary file에 넣을 후보: 자루, 채, 그릇, 벌, 켤레, 군데, 곳. summary file에는 다른 흔한 counter 몇 가지가 있다고만 하고 나머지를 전부 넣는다고 하지 않는다 | raw 02_yt_md, 04_HTSK, Ji-Numbers-4-1, Numbers-4 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2026-12-30 | 단위를 띄어 쓰는 규칙(차 한 대)은 Hangul-6에서 다루지 않고 이 레슨으로 넘겼다 | [Hangul-6_outline_v12.md](02_Hangul/6_Spacing_Special_Rules_띄어쓰기_사이시옷/outline/Hangul-6_outline_v12.md) "다루지 않음(Ji)" 줄 |
| 다루는 것 | 확정 근거 2026-12-30 | "다섯 번째부터 그대로"에 걸리는 수: 스무 번째, 그리고 열한 번째처럼 끝이 1~4인 수(열한, 열두, 열세, 열네) | raw Ji-Numbers-3-1, YT-Numbers-3-2 |
| 다루는 것 | 확정 근거 2027-01-02 | 첫째, 둘째, 셋째, 넷째는 주로 두 가지로 쓴다: 형제자매가 태어난 차례, 말할 거리를 늘어놓기. 둘째부터는 숫자가 바뀌지 않는다는 것을 먼저 짚는다. 다섯째부터는 거의 쓰지 않는다 | raw YT-Numbers-3-2, Numbers-3 outline_ji 5와 대조, Numbers-4 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | 처음(for the very first time)과 첫 번째(the 1st one)를 구분한다. 막내는 어느 집단에서나 가장 어린 사람이고, 맏이는 형제자매에만 쓴다. 맏형은 말하지 않는다 | Numbers-4 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | 차례는 번째, 겨뤄서 얻는 등수는 등이다. 예는 노래 대회에서 두 번째로 무대에 선 사람과 이등이다. 위는 등과 거의 같은 뜻이고 조금 더 격식 있게 들리며 음악 차트와 스포츠 순위에 흔하다 | Numbers-4 draft FINAL(Ji 확정 2027-01-02). 위의 쓰임은 Agent가 조사한 경향 |
| 다루는 것 | 참고 | raw의 예문은 상당수가 Level 1 문법(particle, 있어요, past tense)을 전제한다 | Agent 추론, raw YT-Numbers-4-3, YT-Numbers-4-7 |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Numbers-1: ordinal이 무엇인지 배웠고, 만드는 법은 여기서 배운다고 들었다. 여기서 번째는 Native-Korean으로, 등, 위, 학년은 Sino-Korean으로 만든다고 보여 준다 | Numbers-1 outline v1에 대한 Ji 피드백(2026-12-30) |
| 레슨 사이 | 확정 근거 2027-01-01 | ← Numbers-1: ordinal은 Native-Korean으로도 Sino-Korean으로도 만든다고만 들었고, 첫 번째, 두 번째는 아직 보지 못했다. 여기서 counter 앞의 두 개, 세 개를 먼저 가르치고 두 번째, 세 번째도 같은 두, 세라고 잇는다. 하나만 다르다(첫 번째, 한 개) | Agent 제안, Ji 승인(2026-12-30, Numbers 수정 plan. 2026-12-31, Numbers-1 draft v3 보고 Q3, draft v5 보고 Q1), Ji 대사 확정(Numbers-1 draft FINAL, 2027-01-01) |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Numbers-1: thrice라는 말이 있지만 거의 쓰지 않는다고 들었다. 여기서 예닐곱도 그렇다고 설명한다 | outline_ji 6, Numbers-1 outline_ji 1 |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Numbers-2: 이십을 배웠다. 여기서 스무 개를 이십 개라고도 센다고 잇는다 | Ji 별도지정(2026-12-30) |
| 레슨 사이 | 확정 근거 2027-01-01 | ← Numbers-2: 일이백 명에서 명이 사람을 세는 counter라는 것을 들었다. 여기서는 새것처럼 말하지 않고, counter가 무엇인지 자세히 배운다 | Numbers-2 draft FINAL |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Numbers-2: 일, 이, 삼을 배웠다. 여기서 그 숫자로 일등, 일 위, 일 학년을 말한다 | Numbers-1 outline v1에 대한 Ji 피드백(2026-12-30) |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Numbers-2: 돈에는 Sino-Korean을 쓴다고 배웠다. 여기서 금액 이만 원과, 지폐를 세는 만 원짜리 두 장을 비교한다 | Ji 별도지정(2026-12-30) |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Numbers-3: 사람, 물건, 횟수, 나이를 셀 때 Native-Korean을 쓴다고 배웠다. 여기서 명, 개, 번, 살을 붙여 실제로 센다 | Agent 제안, Ji 승인(2026-12-30, Numbers 수정 plan), Numbers-3 outline_ji 6 |
| 레슨 사이 | 확정 근거 2027-01-01 | ← Numbers-3: 세려면 counter가 필요하고 숫자 몇 개가 counter 앞에서 조금 바뀐다는 예고만 들었다. 어느 숫자인지는 듣지 않았다. Numbers-3에서는 명, 살을 붙인 예를 들지 않았다. 여기서 한, 두, 세, 네, 스무를 가르친다 | Numbers-3 outline v1에 대한 Ji 피드백(2027-01-01), Numbers-3 draft v4_ji_02에 적은 Ji 피드백(2027-01-01), Numbers-3 draft v6_ji_03(2027-01-01) |
| 다루는 것 | 확정 근거 2027-01-01 | 사진을 찍을 때 일, 이, 삼이 아니라 하나, 둘, 셋이라고 세는 것을 여기서 다룬다. Numbers-3에서 넘어왔고, Numbers-3에서는 말하지 않았다 | Numbers-3 draft v6_ji_03에 적은 Ji 피드백(2027-01-01) |
| 레슨 사이 | 확정 근거 2027-01-02 | → Numbers-5: 다음 레슨 Dates & Time 예고는 4부에서 Sino-Korean하고만 쓰는 counter(회, 점)를 말한 다음에 한 번만 한다. 시간 단위에 그런 counter가 많고 시각을 말할 때는 Native-Korean과 Sino-Korean이 다 필요하다고 말한다. 어느 단위가 어느 쪽인지는 말하지 않는다. Numbers-3에서는 말하지 않았다. 몇 시예요?는 질문으로만 가르치고, 레슨 끝에서는 예고하지 않는다 | Numbers-4 draft v10_ji_05에 적은 Ji 피드백(2027-01-02). 몇 시예요?는 outline_ji 끝 절(How many), Numbers-3 draft v4_ji_02에 적은 Ji 피드백(2027-01-01) |
| 레슨 사이 | 확정 근거 2027-01-02 | → Numbers-6: 횟수를 세는 번을 twice는 두 번, three times는 세 번으로 가르친다. Numbers-6에서 크기나 양을 비교하는 배(두 배, 세 배)와 구별한다 | Numbers-6 draft FINAL(Ji 확정 2027-01-02), 갱신안 Ji 승인(2027-01-02) |
| 레슨 사이 | 확정 근거 2026-12-30 | → Numbers-7: 살을 가르칠 때 한국의 나이는 Numbers-7에서 자세히 배운다고 예고한다 | outline_ji 4 |
| 레슨 사이 | 확정 근거 2027-01-02 | → 1-13: 명과 분을 구분할 때 Honorific은 1-13에서 배운다고 예고한다. honorific verb가 있어서 예요가 세요로 바뀐다는 것도 몇 분이세요?와 몇 살이세요?로 짧게 말한다. 영향: 1-13(확인 필요 행) | outline_ji 4, V8 1-13 Title, Numbers-4 draft v4_ji_02에 적은 Ji 피드백(2027-01-02) |
| 레슨 사이 | 확정 근거 2027-01-02 | → 1-5: 이에요/예요를 받침에 따라 나누는 규칙은 여기서 설명하지 않고 1-5에 맡긴다. 여기서는 몇 개예요?, 세 개예요, 세 명이에요 같은 말을 통째로만 익힌다. 영향: 1-5(확인 필요 행) | Numbers-4 draft v2_ji_01에 적은 Ji 피드백(2027-01-02) |
| 자료 지정 | 확정 근거 2026-12-30 | YT-Numbers-4-4의 "Pure Korean Number Ranges: 5 to 9"는 outline_ji와 충돌한다. Ji의 teaching을 우선한다 | outline_ji 6 AGENT 필독 |
| 자료 지정 | 확정 근거 2026-12-30 | 충돌은 5 to 9 밖에도 있다. 같은 자료는 서너가 표준이고 세네는 비표준이라 격식 있는 글에서는 피하라고 한다. Ji의 teaching을 따라 둘 다 가르치고 세네가 더 흔하다고 말한다 | raw YT-Numbers-4-4 "1 to 4", Ji 별도지정(2026-12-30) |

- 자료 메모: `outline_ji` [Numbers-4_outline_ji.md](03_Numbers/4_How_to_count/outline/outline_ji/Numbers-4_outline_ji.md)(Ji, 2026-11-03). 레슨 흐름 전체가 있다. outline Agent는 반드시 읽는다. 번호 6이 두 번 나온다(Five or six and beyond, How many). raw [4_How_to_count/](../../01_raw/01_by_level_lesson/03_Numbers/4_How_to_count/): 01_Ji_draft 1개(참고), 서수 자료는 [3_Native_Korean_numbers/](../../01_raw/01_by_level_lesson/03_Numbers/3_Native_Korean_numbers/)의 YT-Numbers-3-2(째와 번째), 02_yt_md 7개, 04_HTSK 2개.
- 상태: Ji 확인 2026-12-30. 영어 대사 최종본 Ji 확정 2027-01-02 ([Numbers-4_draft_FINAL.md](03_Numbers/4_How_to_count/draft/Numbers-4_draft_FINAL.md)). outline v2(FINAL에 맞춤) Ji 확인 2027-01-02 ([Numbers-4_outline_v2.md](03_Numbers/4_How_to_count/outline/Numbers-4_outline_v2.md))

#### Numbers-5 Dates & Time

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 꼭 이해시킬 것 | 확정 근거 2026-12-30 | 시는 Native-Korean, 분과 초는 Sino-Korean을 쓴다. 날짜는 모두 Sino-Korean이다 | raw Ji-Numbers-5-1, YT-Numbers-5-1, YT-Numbers-5-2 |
| 꼭 이해시킬 것 | 확정 근거 2026-12-30 | 시는 시각(세 시), 시간은 길이(세 시간)다. 월은 달 이름(삼월), 개월과 달은 길이(삼 개월, 세 달)다 | raw YT-Numbers-5-1 |
| 다루는 것 | 확정 근거 2026-12-30 | 기간을 말하는 말(시간, 분, 초, 달, 개월, 년)을 여기서 가르친다 | Ji 별도지정(2026-12-30): Round 20 Q2 |
| 다루는 것 | 확정 근거 2026-12-30 | 요일, 오전/오후, 반, 주(week)도 여기서 가르친다 | Ji 별도지정(2026-12-30): Round 20 Q3. 내용의 단서는 raw YT-Numbers-5-1, YT-Numbers-5-2 |
| 다루는 것 | 확정 근거 2026-12-30 | 시, 시간, 분, 초 | V8 Numbers-5 brainstorm, 9월 피드백 |
| 다루는 것 | 확정 근거 2027-01-02 | 몇일 VS 며칠: 왜 며칠로 쓰는지 여기서 설명한다. 몇 년과 몇 월은 두 단어라 띄어 쓰지만 며칠은 한 단어다. 소리로 까닭을 설명하지 않는다. 몇일로 붙여 쓰는 것이 가장 흔한 오류이고, 몇일은 how many days, 며칠은 which day라고 많이들 잘못 안다. 정식으로는 어느 쪽이든 며칠이다. Hangul-6에서는 설명하지 않는다 | V8 Numbers-5 brainstorm, 9월 피드백, Ji 별도지정(2026-12-30), Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | 5월 = 5월달. informal하게 5월달도 자주 쓴다는 것만 간략히 말한다. 달을 붙이는 까닭은 없다고 한다 | 9월 피드백, Ji 별도지정(2026-12-30), Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2026-12-30 | Year/month/day, hours, minutes | V8 Numbers-5 brainstorm |
| 다루는 것 | 확정 근거 2026-12-30 | How to count dates, months. Ji가 Korean Days(하루, 이틀, 사흘)와 Korean Months(한 달, 두 달) 자료를 이 레슨으로 옮겼다 | V8 Numbers-5 brainstorm, [261103_log.md](../../../00_daily_worklog/261103_log/261103_log.md), [260930_log.md](../../../00_daily_worklog/260930_log/260930_log.md) 3행(며칠·월달. 옛 Numbers-4가 지금의 Numbers-5) |
| 다루는 것 | 확정 근거 2026-12-30 | 날짜는 year, month, day 순서로 쓴다. 달은 이름이 따로 없이 숫자 + 월이고, 6월은 유월, 10월은 시월이다 | raw Ji-Numbers-5-1, YT-Numbers-5-5 |
| 다루는 것 | 확정 근거 2027-01-02 | 학생이 걸릴 만한 곳: 이십일이 20일인지 숫자 21인지(21일은 이십일 일로 풀어 준다), 사흘을 4일로 아는 것 | raw Ji-Numbers-5-1, YT-Numbers-5-6, Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | 하루부터 열흘까지 하나씩 다 가르친다. 하루부터 나흘, 그리고 열흘은 자주 쓰고 닷새부터 아흐레는 드물다. 보름(15일)은 굉장히 흔하고 스무날(20일)은 드물다. 이 말은 길이에만 쓰고 달력 날짜에는 쓰지 않는다 | raw YT-Numbers-5-6, Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | 일, 날, 낮의 차이를 번외로 말한다. 일은 날짜와 날수에 쓰고 Sino-Korean 숫자 뒤에만 온다. 날은 어떤 날인지를 말한다(추운 날, 맑은 날, 기쁜 날). 낮은 밤의 반대말이다 | Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | 주일은 Sino-Korean하고만 쓰고 몇 주 동안인지에만 쓴다. 주는 두 숫자와 다 쓰고, 그달의 몇째 주인지에도 쓴다(첫째 주부터 다섯째 주). 일주일이 일 주보다 흔하다 | Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | 달은 Native-Korean(한 달, 두 달), 개월과 년은 Sino-Korean(일 개월, 일 년)과 짝이다. 석 달, 넉 달도 있지만 세 달, 네 달이 훨씬 흔하다. 개월이 조금 더 격식 있지만 아기의 나이는 일상에서도 개월로 센다 | Ji 별도지정(2026-12-30), raw YT-Numbers-5-1, Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2026-12-30 | 24시간: 시간(hours)은 한 시간, 두 시간처럼 Native-Korean을 쓴다. 그런데 24시간은 "스물네 시간"보다 "이십사 시간"이 더 흔하다. 한국에는 24시간 영업하는 가게가 많아서 "이십사 시간"이 하나의 표현으로 굳어졌다고 설명한다 | Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2027-01-02 | 24시간제(군대 시간)는 시까지 모두 Sino-Korean으로 읽는다고 알려 준다. 공일 시부터 공구 시까지 공이 붙고, 십 시부터 빠지고, 십삼 시에서 이십삼 시 다음 자정은 공공 시다. 시, 분, 초를 다 말하는 예를 오전과 오후 하나씩 둔다. 일상생활에서는 흔히 쓰지 않는다고 말한다 | Ji 별도지정(2026-12-30), raw Ji-Numbers-5-1, Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | 날짜 없이 때를 짚는 말도 여기서 가르친다: 오늘, 어제(어저께), 그제(그저께), 그그저께(사전에는 그끄저께), 내일, 모레(내일모레), 글피, 그글피, 금일, 명일, 익일, 올해(금년), 작년, 재작년, 내년, 내후년(원래 3년 뒤였지만 지금은 2년 뒤가 사실상 표준), 후년(드물다). 이번 주, 지난주, 다음 주는 다루지 않았다 | Numbers-5 draft v2_ji_01에 적은 Ji 피드백(2027-01-02), Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | 요일은 일곱 개를 먼저 다 말하고, 앞 글자의 한자 뜻(달, 불, 물, 나무, 금, 흙, 해)으로 외우게 한다. 빠르게 말할 때의 월화수목금토일도 준다. 월의 month, 일의 day라는 뜻은 헷갈리니 말하지 않는다 | Numbers-5 draft v2_ji_01에 적은 Ji 피드백(2027-01-02), Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2027-01-02 | 사람을 세는 분(Native-Korean)과 시각의 분(Sino-Korean, 나눈다는 뜻의 한자)은 다른 단어다. 앞의 숫자로 구별한다(세 분, 삼 분) | Numbers-5 draft v2_ji_01에 적은 Ji 피드백(2027-01-02), Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| 레슨 사이 | 확정 근거 2027-01-01 | ← Numbers-2: Sino-Korean 숫자를 배웠고, 날짜에 쓴다는 것과 이 레슨에서 배운다는 것만 들었다. 분·초에 Sino-Korean을 쓴다는 것은 여기서 처음 배운다. 연, 월, 일도 그 숫자로 말한다 | Ji 별도지정(2026-12-30), Numbers-2 draft FINAL, raw YT-Numbers-5-1, YT-Numbers-5-2 |
| 레슨 사이 | 확정 근거 2027-01-02 | ← Numbers-4: 시간에는 Native-Korean과 Sino-Korean이 같이 쓰인다고 들었고, 시간 단위에는 Sino-Korean하고만 쓰는 counter가 많다는 것도 들었다. 어느 단위인지는 듣지 않았다. 여기서 시와 시간은 Native-Korean, 분·초는 Sino-Korean이라고 나눠 보여 준다 | Ji 별도지정(2026-12-30), Numbers-3 draft v4_ji_02에 적은 Ji 피드백(2027-01-01), Numbers-4 draft v10_ji_05에 적은 Ji 피드백(2027-01-02) |
| 레슨 사이 | 확정 근거 2027-01-02 | ← Numbers-4: 몇 시예요?를 배웠다. 여기서 시각을 세 시 삼십 분처럼 말하는 법을 가르친다. 대답 문장(세 시예요, 세 시 삼십 분이에요)은 말로 하지 않고 화면에만 둔다 | Ji 별도지정(2026-12-30), Numbers-4 outline_ji 끝 절(How many), Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| 레슨 사이 | 확정 근거 2027-01-02 | ← Numbers-4: 정식 규칙은 99까지 Native-Korean이지만 실생활에서는 20부터 이십 개도 쓴다고 배웠다. 여기서 이십사 시간은 실생활에서 섞어 쓰던 것이 아예 굳어진 경우라고 잇는다. 틀린 말로 들리지 않게 한다 | Ji 별도지정(2026-12-30), 갱신안 Ji 승인(2027-01-02) |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Numbers-2: 0을 공 또는 영으로 읽는다고 배웠다. 여기서 공일시를 그것과 연결한다 | Ji 별도지정(2026-12-30) |
| 레슨 사이 | 확정 근거 2027-01-02 | → Numbers-6: 다음은 한국어로 간단한 수학을 말하는 법이라고 예고한다 | Ji 별도지정(2026-12-30), Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| 레슨 사이 | 확정 근거 2027-01-02 | → Numbers-7: 아기의 개월 수를 말하면서, 태어난 해에 한 살이고 다음 해가 시작할 때 모두 두 살이 된다는 것과 12월 31일에 태어난 아기의 예를 먼저 짧게 말한다. Korean age라는 이름은 화면에만 나오고, Numbers-7을 예고하지 않는다 | Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| 레슨 사이 | 확정 근거 2027-01-02 | → Numbers-6: 시각의 분은 "나누다"라는 뜻의 한자(分)라고 가르친다. Numbers-6의 이분의 일에 있는 분도 같은 한자다. 여기서는 분수를 말하지 않는다 | Numbers-5 draft FINAL(Ji 확정 2027-01-02), raw HTSK-Numbers-6-3, 갱신안 Ji 승인(2027-01-02) |
| 레슨 사이 | 확정 근거 2027-01-02 | → 1-5: 몇 월 며칠이에요?, 구월 십칠 일이에요, 무슨 요일이에요?를 통째로만 익힌다. 이에요/예요를 받침에 따라 나누는 규칙은 말하지 않는다. 영향: 1-5(확인 필요 행) | Numbers-5 draft FINAL(Ji 확정 2027-01-02), 갱신안 Ji 승인(2027-01-02) |
| 레슨 사이 | 확정 근거 2027-01-02 | → 1-14: 요일을 물을 때는 몇이 아니라 무슨을 쓴다고 가르친다. 요일에는 숫자가 없기 때문이고, 무슨은 "what"이라고만 말한다. 무엇(뭐)과 무슨의 차이는 말하지 않는다. 영향: 1-14(확인 필요 행) | Numbers-5 draft FINAL(Ji 확정 2027-01-02), V8 1-14 brainstorm, 갱신안 Ji 승인(2027-01-02) |
| 레슨 사이 | 확정 근거 2027-01-02 | → 4-6: 이번 주, 지난주, 다음 주, 이번 달, 지난달, 다음 달은 여기서 가르치지 않고 4-6 Time words에서 가르친다. 대사에서 예고하지는 않는다. 영향: 4-6 | Ji 별도지정(2027-01-02): 4-6으로 보낸다. V8에는 이 말의 자리가 없었다 |
| 레슨 사이 | 확정 근거 2027-01-02 | → 5-1: 추운 날, 맑은 날, 기쁜 날을 예로 들며, 날 앞에는 어떤 날인지를 나타내는 말이 온다고만 말한다. 그 말을 만드는 문법은 말하지 않는다. 영향: 5-1(확인 필요 행) | Numbers-5 draft FINAL(Ji 확정 2027-01-02), V8 5-1 brainstorm, 갱신안 Ji 승인(2027-01-02) |
| 레슨 사이 | 참고 | → 3-1, 3-3: 시간에 붙는 에, 부터, 까지는 Time & Place 레슨에서 다룬다 | V8 3-1 Title, 3-3 brainstorm, raw YT-Numbers-5-2 |

- 자료 메모: `outline_ji` 없음. Ji의 판단은 V8 brainstorm, worklog, 9월 피드백, 2026-12-30 답에 있다. raw [5_Dates_Time/](../../01_raw/01_by_level_lesson/03_Numbers/5_Dates_Time/): 01_Ji_draft 1개(참고. "다음 레슨은 counter words"는 옛 순서다), 02_yt_md 7개.
- 상태: Ji 확인 2026-12-30. 영어 대사 최종본 Ji 확정 2027-01-02 ([Numbers-5_draft_FINAL.md](03_Numbers/5_Dates_Time/draft/Numbers-5_draft_FINAL.md)). outline v2(FINAL에 맞춤) Ji 확인 2027-01-02 ([Numbers-5_outline_v2.md](03_Numbers/5_Dates_Time/outline/Numbers-5_outline_v2.md))

#### Numbers-6 Doing Math in Korean

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 꼭 이해시킬 것 | 확정 근거 2027-01-02 | 수학에는 Sino-Korean을 쓴다. 배 앞에는 Native-Korean을 쓰지만(두 배, 세 배), 2.5배처럼 소수가 오면 Sino-Korean으로 읽는다(이 쩜 오 배) | raw YT-Numbers-6-1, HTSK-Numbers-6-3, Ji 별도지정(2027-01-02): 2.5배도 다룬다 |
| 꼭 이해시킬 것 | 확정 근거 2026-12-30 | 분수는 영어와 반대로 분모를 먼저 읽는다(이분의 일). "둘로 나눈 것 가운데 하나"라는 뜻이다 | raw Ji-Numbers-2-1 Math, YT-Numbers-6-1, HTSK-Numbers-6-3 |
| 다루는 것 | 확정 근거 2026-12-30 | 사칙연산은 간략히, 이름과 식 하나씩: 삼 더하기 오는 팔, 십 빼기 사는 육, 이 곱하기 삼은 육, 십 나누기 이는 오. V8의 etc에는 소수점과 마이너스만 넣고, 루트와 제곱은 다루지 않는다 | Ji 별도지정(2026-12-30): Round 20 Q4. raw에는 사칙연산을 읽는 말이 없다 |
| 다루는 것 | 확정 근거 2027-01-02 | 삼 더하기 오는 팔 같은 식은 통째로 익히게 한다. 식에 들어가는 은/는의 문법은 설명하지 않고, 수학을 할 때는 equals로 생각해도 된다고만 한다 | Ji 별도지정(2027-01-02), Ji 대사 피드백(Numbers-6 draft v2_ji_01, 2027-01-02), Numbers-6 draft FINAL(Ji 확정 2027-01-02) |
| 다루는 것 | 확정 근거 2026-12-30 | 배와 분수(분의)는 직접 설명한다. 배는 Olleh 영상에 없어 HTSK-Numbers-6-3을 쓴다 | 9월 피드백, Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | "분의"의 발음 [부네]도 곁들여 다룬다 | Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | 더하기, 빼기, 나누기, 곱하기, 배, 분의, etc | V8 Numbers-6 brainstorm |
| 다루는 것 | 확정 근거 2026-12-30 | 소수점은 점으로 읽고 점 뒤는 숫자를 하나씩 읽는다(삼 점 일사). 0은 점 앞에서 영, 점 뒤에서 보통 공이다 | raw Ji-Numbers-2-1 Math, YT-Numbers-6-1 |
| 다루는 것 | 확정 근거 2026-12-30 | 2분의 1은 보통 반이라고 한다 | raw HTSK-Numbers-6-3 |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Numbers-2: 마이너스와 영을 배웠다. 여기서 그 말로 음수와 소수점 앞의 0을 읽는다 | Numbers-2 outline_ji 6 |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Numbers-2: 전화번호에서 0을 공이라고 읽었다. 여기서 소수점 뒤의 0도 보통 공이라고 잇는다 | Agent 제안, Ji 승인(2026-12-30, Numbers 수정 plan), raw Ji-Numbers-2-1 Math |
| 레슨 사이 | 확정 근거 2027-01-01 | ← Numbers-2: 0.15를 영쩜일오로 읽는 것을 봤다. 여기서 소수를 읽는 법으로 넓힌다 | Numbers-2 draft FINAL |
| 레슨 사이 | 확정 근거 2027-01-01 | ← Numbers-2: 점수의 점은 앞 글자의 받침에 따라 점이나 쩜이라고 배웠다(삼점). 여기서 소수점의 점은 앞 숫자와 상관없이 쩜이라고 짚어 준다(3.14 = 삼쩜일사) | Agent 제안, Ji 승인(2027-01-01) |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Numbers-4: 두 개, 세 개처럼 둘이 두, 셋이 세로 바뀌는 것을 배웠다. 여기서 두 배, 세 배도 같다고 잇는다 | raw HTSK-Numbers-6-3 |
| 레슨 사이 | 확정 근거 2027-01-02 | ← Numbers-4: twice는 두 번, three times는 세 번이라고 배웠다. 여기서 번은 어떤 일이 몇 번 일어났는지, 배는 크기나 양이 몇 배인지라고 구별한다 | Numbers-6 draft FINAL(Ji 확정 2027-01-02), 갱신안 Ji 승인(2027-01-02) |
| 레슨 사이 | 확정 근거 2027-01-02 | ← Numbers-5: 열 시 반의 반을 배웠다. 여기서 2분의 1도 보통 반이라고 한다고 잇는다 | Agent 제안, Ji 승인(2026-12-30, Numbers 수정 plan), raw HTSK-Numbers-6-3, Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| 레슨 사이 | 확정 근거 2027-01-02 | ← Numbers-5: 시각의 분이 "나누다"라는 뜻의 한자(分)라고 배웠다. 여기서 이분의 일의 분도 같은 한자라고 이어, "둘로 나눈 것 가운데 하나"를 설명한다 | Numbers-5 draft FINAL(Ji 확정 2027-01-02), raw HTSK-Numbers-6-3, 갱신안 Ji 승인(2027-01-02) |
| 레슨 사이 | 확정 근거 2026-12-30 | → Numbers-7: 다음은 나이라고 예고한다 | Ji 별도지정(2026-12-30) |
| 레슨 사이 | 확정 근거 2027-01-02 | → 1-1, 2-1: 는과 은이 무엇인지는 아직 배우지 않았다고 하고, 수학을 할 때는 equals로 생각해도 된다고만 한다. 는과 은은 1-1과 2-1에서 배운다 | Ji 대사 피드백(Numbers-6 draft v2_ji_01, 2027-01-02), Numbers-6 draft FINAL(Ji 확정 2027-01-02) |
| 레슨 사이 | 확정 근거 2027-01-02 | → 1-6: 분의의 의가 에처럼 소리 나지만 모든 의가 그렇지는 않다는 것까지만 말한다. 소유를 나타내는 의는 말하지 않는다. 영향: 1-6(확인 필요 행) | Numbers-6 draft FINAL(Ji 확정 2027-01-02), 갱신안 Ji 승인(2027-01-02) |
| 레슨 사이 | 확정 근거 2027-01-02 | → 5-11: 두 배, 세 배, 네 배, 이쩜오 배까지만 가르치고, 비교하는 문장은 말하지 않는다. 영향: 5-11(확인 필요 행) | Numbers-6 draft FINAL(Ji 확정 2027-01-02), 갱신안 Ji 승인(2027-01-02) |
| 레슨 사이 | 참고 | → 5-11, 5-12: 두 배 더 강해요처럼 비교하는 문장(보다, 만큼, 에 비해서)은 Comparison 레슨의 문법이다 | V8 5-11, 5-12 brainstorm, raw HTSK-Numbers-6-3 |
| 자료 지정 | 확정 근거 2026-12-30 | YT-Numbers-6-1(Olleh rebelz)의 수학 부분을 전부 가져온다. 루트와 제곱은 뺀다 | 9월 피드백, Ji 별도지정(2026-12-30) |

- 자료 메모: `outline_ji`와 Ji_draft가 없다. Numbers-2의 Ji_draft(Ji-Numbers-2-1)에 Math 절이 있다(참고). raw [6_Doing_Math_in_Korean/](../../01_raw/01_by_level_lesson/03_Numbers/6_Doing_Math_in_Korean/): 02_yt_md 1개, 04_HTSK 2개. YT-Numbers-6-1은 제곱을 "제국"으로 잘못 적었다. HTSK-Numbers-6-1은 Numbers-2, 3, 4에 있는 것과 같은 글이고, 수학은 Sino-Korean을 쓴다는 말만 있다.
- 상태: Ji 확인 2026-12-30. 영어 대사 최종본 Ji 확정 2027-01-02 ([Numbers-6_draft_FINAL.md](03_Numbers/6_Doing_Math_in_Korean/draft/Numbers-6_draft_FINAL.md)). outline v2(FINAL에 맞춤) Ji 확인 2027-01-02 ([Numbers-6_outline_v2.md](03_Numbers/6_Doing_Math_in_Korean/outline/Numbers-6_outline_v2.md))

#### Numbers-7 Age

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 꼭 이해시킬 것 | 확정 근거 2026-12-30 | international age(만 나이)는 0살에서 시작해 생일마다, Korean age(세는 나이)는 1살에서 시작해 1월 1일마다 한 살을 먹는다. 계산은 올해 - 태어난 해 + 1 | raw Ji-Numbers-7-1, YT-Numbers-7-3 |
| 다루는 것 | 확정 근거 2026-12-30 | 살 vs 세: 세는 여기서 가르친다. 가르칠 때 Numbers-4에서 가르친 살을 remind 시킨다 | V8 Numbers-7 brainstorm, Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | 빠른 년생 | V8 Numbers-7 brainstorm, 9월 피드백, Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | 제도 설명보다 나이 표현의 언어, 문화 차이에 집중한다 | 9월 피드백, Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | Korean age vs international | V8 Numbers-7 brainstorm |
| 다루는 것 | 확정 근거 2026-12-30 | 만 나이 법은 한 번만 말한다: 법은 만 나이로 바뀌었지만, 일상 인간관계, 사회, 문화에서는 사실상 바뀐 것이 없다 | Ji 별도지정(2026-12-30): 조사 결과를 보고 A |
| 다루는 것 | 확정 근거 2026-12-30 | 살은 Native-Korean, 세는 Sino-Korean과 짝이다(팔십오 세). 세는 격식 있는 자리나 어르신의 나이에 쓴다 | raw YT-Numbers-4-2 "Formal Age Counting with 세", Ji 별도지정(2026-12-30) |
| 다루는 것 | 확정 근거 2026-12-30 | 태어난 해로 나이를 말하는 년생(구십년생, 구공년생) | raw Ji-Numbers-7-1, YT-Numbers-7-2 |
| 다루는 것 | 확정 근거 2026-12-30 | 빠른 년생은 1월부터 3월 초에 태어나 한 해 일찍 입학한 사람이다. 2009년에 입학 기준일이 1월 1일로 바뀌어 새로 생기지 않는다 | raw Ji-Numbers-7-1, YT-Numbers-7-1 |
| 다루는 것 | 확정 근거 2026-12-30 | 배경(레슨에는 위의 법 한 문장만 넣는다): 2023-06-28부터 행정·민사상 나이는 따로 정한 것이 없으면 만 나이다. 초등학교 입학, 술·담배, 병역, 공무원 시험은 태어난 해 기준이다(2023년 6월 법제처 설명 기준. 법 조문 원문은 확인하지 못함). Ji_draft의 음주 나이와 2025년 기준 계산은 outline 때 다시 본다 | [법제처: 바뀌는 것과 바뀌지 않는 것](https://moleg.go.kr/board.es?mid=a10501000000&bid=0048&act=view&list_no=135757) |
| 다루는 것 | 확정 근거 2027-01-02 | 나이 계산, 년생, 빠른 년생의 예는 가상의 인물로 든다. Ji의 나이와 태어난 해는 대사에도 화면에도 밝히지 않는다. Ji_draft는 Ji 본인을 예로 쓰므로 설명하는 방법만 가져온다 | Ji 별도지정(2027-01-02), 갱신안 Ji 승인(2027-01-03) |
| 레슨 사이 | 확정 근거 2026-12-30 | 다음에 무엇을 배우는지 예고하지 않고 Numbers 섹션만 닫는다 | Ji 별도지정(2026-12-30) |
| 레슨 사이 | 확정 근거 2027-01-02 | ← Numbers-4: 살과 몇 살이세요?를 배웠고, 한국의 나이는 여기서 자세히 배운다고 들었다. 여기서 살을 떠올리게 하고 세와 Korean age를 가르친다 | Numbers-4 outline_ji 4, 끝 절(How many), Ji 별도지정(2026-12-30), Numbers-4 draft v2_ji_01에 적은 Ji 피드백(2027-01-02) |
| 레슨 사이 | 확정 근거 2026-12-30 | ← Numbers-2, Numbers-5: 0을 공이라고 읽는 것(2)과 년(5)을 배웠다. 여기서 구공년생을 읽는다 | Agent 제안, Ji 승인(2026-12-30, Numbers 수정 plan), raw Ji-Numbers-7-1 |
| 레슨 사이 | 확정 근거 2027-01-02 | ← Numbers-5: 태어난 해에 한 살이고 다음 해가 시작할 때 모두 두 살이 된다는 것을 아기의 개월 수를 말하면서 짧게 들었다(12월 31일에 태어난 아기는 다음 날 두 살). Korean age라는 이름은 화면에서만 봤고, 올해에서 태어난 해를 빼고 1을 더하는 계산은 듣지 않았다. 여기서 그 셈에 이름을 주고 자세히 가르친다 | Numbers-5 draft FINAL(Ji 확정 2027-01-02) |
| 레슨 사이 | 확정 근거 2026-12-31 | ← Numbers-1: Olleh rebelz의 Korea's Two Number Systems Explained 영상 링크가 이 레슨의 lesson summary file에 있고, 섹션을 끝낸 뒤 복습으로 보라고 들었다. summary file에 그 링크를 넣는다(YT-Numbers-1-5) | Ji 대사 피드백(Numbers-1 draft v4_ji_02, 2026-12-31) |
| 레슨 사이 | 확정 근거 2027-01-02 | → 1-2: 빠른 년생은 같은 학년이라 친구로 지낸다는 데까지만 말한다. 호칭과 반말은 꺼내지 않는다. 영향: 1-2(확인 필요 행) | Ji 별도지정(2027-01-02), 갱신안 Ji 승인(2027-01-03) |
| 레슨 사이 | 참고 | → 1-2, 1-8: 1-2는 동갑과 나이에 따른 말투를, 1-8은 첫 만남에 나이를 묻는 까닭을 다룬다. 형, 누나, 오빠, 언니 같은 호칭은 Ji_draft가 Level 1의 대명사 레슨으로 미룬다 | 1-2 draft v10_ji_04, 1-8 outline_ji, raw Ji-Numbers-7-1 |
| 레슨 사이 | 참고 | → 1-5: 나이가 어떻게 되세요?는 1-5에서 통째로 외우게 한다 | [261114_log.md](../../../00_daily_worklog/261114_log/261114_log.md) 243행(Ji 요청 2026-11-14) |
| 레슨 사이 | 참고 | → 1-2: 지금 1-2 판은 Korean age 계산법을 Numbers-7에서 배운 것으로 보고 다시 가르치지 않는다 | 1-2 draft v10_ji_04의 동갑 자리 주석 |
| 자료 지정 | 확정 근거 2026-12-30 | 1-2의 나이 설명을 참고하고 1-2와 coherent하게 기획한다. 1-2 FINAL은 아직 없어 지금 최신 판은 [1-2_draft_v10_ji_04.md](Level_1/2_Showing_Respect/draft/1-2_draft_v10_ji_04.md)의 7, 9, 11절이다 | Ji 별도지정(2026-12-30) |

- 자료 메모: `outline_ji` 없음. Ji의 판단은 V8 brainstorm, 9월 피드백, 2026-12-30 답이다. [260930_log.md](../../../00_daily_worklog/260930_log/260930_log.md) 3행에 Ji가 나이 문화의 경계를 정했다고 적혀 있고, 그 내용은 9월 피드백에 있다. raw [7_Age/](../../01_raw/01_by_level_lesson/03_Numbers/7_Age/): 01_Ji_draft 1개(참고. Ji 본인이 빠른 년생이라는 경험이 있다), 02_yt_md 3개(2018년, 2020년 영상).
- 상태: Ji 확인 2026-12-30

### Level 1

레벨 상태: 예시. 1-2, 1-3, 1-10은 형식을 보이려고 쓴 예시 항목이다. Level 1 레슨 계획을 짤 때 일괄 갱신한다(Ji, 2026-12-03).

#### 1-1 How Korean works (golden sample)

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 레슨 사이 | 확정 근거 2027-01-02 | ← Numbers-6: 는과 은을 수학을 할 때는 equals로 생각해도 된다고 들었다. 여기서 는이 topic marker라는 것을 처음 배운다. 대사는 고칠 필요가 없다. 학생은 Numbers를 듣지 않고 올 수 있다 | Numbers-6 항목 레슨 사이 "→ 1-1, 2-1" 행, 갱신안 Ji 승인(2027-01-02) |

- 상태: golden sample. 이 항목에는 위 행만 있다

#### 1-2 Showing Respect (golden sample)

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 레슨 사이 | 확정 근거 2026-12-01 | → 1-10: 요(Informal High)와 니다(Formal High)의 차이, 곧 정확히 언제 쓰는지는 1-10에서 가르친다. 그 구분에는 "습니다에는 context marker를 함께 쓸 수 없다"가 필요하다. 1-2에서는 예고만 한다. | V8 1-2 brainstorm, Ji 지적 log 2026-11-27(1-2 v4→v5 인터뷰, [_archive/261205_lessons정리/Level_1/2_Showing_Respect/1-2_v5/1-2_v4tov5_edit_log.md](../../../_archive/261205_lessons정리/Level_1/2_Showing_Respect/1-2_v5/1-2_v4tov5_edit_log.md) 24행), Ji 확인 2026-12-01(근거표 논리-3 행 24) |
| 레슨 사이 | 기록 근거 | → 1-3: 1-3은 1-2의 네 가지 구분을 전제로 "Yes/No에는 존댓말과 반말 두 가지뿐"이라고 말한다. | 1-3 outline_ji 2)의 1 |
| 레슨 사이 | 확인 필요 | ← Numbers-7: 빠른 년생은 태어난 해가 달라도 같은 학년이라 친구로 지낸다고 들을 예정이다(Numbers-7 대사는 아직 없다). 지금 1-2 판의 9절은 같은 해에 태어난 사람만 친구가 될 수 있다고 말한다. 빠른 년생이 예외라는 한마디가 필요하다. 어떻게 말할지 1-2 대사를 고칠 때 확인한다 | Numbers-7 항목 레슨 사이 "→ 1-2" 행, 1-2 draft v10_ji_04 |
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

#### 1-5 A is B - To be 이다

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 레슨 사이 | 확인 필요 | ← Numbers-4: 몇 개예요?, 세 개예요, 세 명이에요를 통째로 익혔고, 이에요/예요를 받침에 따라 나누는 규칙은 듣지 않았다. 학생은 Numbers를 듣지 않고 올 수 있다. 이 레슨에서 어떻게 다룰지 이 섹션 계획 때 확인한다 | Numbers-4 항목 레슨 사이 "→ 1-5" 행 |
| 레슨 사이 | 확인 필요 | ← Numbers-5: 몇 월 며칠이에요?, 구월 십칠 일이에요, 무슨 요일이에요?를 통째로 익혔고, 이에요/예요의 규칙은 여기서도 듣지 않았다. 위의 Numbers-4 행과 같이 이 섹션 계획 때 확인한다 | Numbers-5 항목 레슨 사이 "→ 1-5" 행 |

- 상태: 확인 요청만

#### 1-6 Pronouns & Possessive & Plural

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 레슨 사이 | 확인 필요 | ← Numbers-6: 이분의 일의 분의가 [부네]로 소리 나고, 모든 의가 에처럼 소리 나지는 않는다고 들었다. 소유를 나타내는 의는 듣지 않았다. 학생은 Numbers를 듣지 않고 올 수 있다. 의의 소리를 여기서 이어받을지 이 섹션 계획 때 확인한다 | Numbers-6 항목 레슨 사이 "→ 1-6" 행 |

- 상태: 확인 요청만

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

#### 1-13 Honorific & Humble Speech

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 레슨 사이 | 확인 필요 | ← Numbers-4: Numbers-4가 사람을 셀 때 명과 분을 구분하며 Honorific은 1-13에서 배운다고 예고한다. 학생은 honorific verb가 있어서 예요가 세요로 바뀐다는 것까지 짧게 들었다. 이 레슨에서 이어받을지 이 섹션 계획 때 확인한다 | Numbers-4 항목 레슨 사이 "→ 1-13" 행 |

- 상태: 확인 요청만

#### 1-14 Questions

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 레슨 사이 | 확인 필요 | ← Numbers-5: 무슨 요일이에요?를 통째로 익혔고, 요일에는 숫자가 없어서 몇이 아니라 무슨을 쓴다고 들었다. 무슨은 "what"이라고만 들었고 무엇(뭐)과의 차이는 듣지 않았다. 학생은 Numbers를 듣지 않고 올 수 있다. 무엇과 무슨을 비교할 때 여기서 출발할지 이 섹션 계획 때 확인한다 | Numbers-5 항목 레슨 사이 "→ 1-14" 행 |

- 상태: 확인 요청만

### Level 2

#### 2-1 은는 & 이가 (golden sample)

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 레슨 사이 | 확정 근거 2027-01-02 | ← Numbers-6: 는과 은을 수학을 할 때는 equals로 생각해도 된다고 들었다. 그 밖의 쓰임에 대한 말은 Numbers에서 듣지 않았다. 학생은 Numbers를 듣지 않고 올 수 있다 | Numbers-6 항목 레슨 사이 "→ 1-1, 2-1" 행, 갱신안 Ji 승인(2027-01-02) |

- 상태: golden sample. 이 항목에는 위 행만 있다

### Level 4

#### 4-6 Adverbs #1 - Time words

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 레슨 사이 | 확정 근거 2027-01-02 | ← Numbers-5: 오늘, 어제, 내일, 올해, 작년, 내년 같은 말은 배웠다. 이번 주, 지난주, 다음 주, 이번 달, 지난달, 다음 달은 배우지 않았고 여기서 가르친다 | Ji 별도지정(2027-01-02), Numbers-5 항목 레슨 사이 "→ 4-6" 행 |

- 상태: 아직 채우지 않음. Ji가 정한 위 행만 있다

### Level 5

#### 5-1 Verb → Adjective #1 - Intro to Modifier (Present Tense)

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 레슨 사이 | 확인 필요 | ← Numbers-5: 추운 날, 맑은 날, 기쁜 날을 예로만 들었고, 추운과 맑은을 만드는 문법은 듣지 않았다. 이 예를 다시 꺼낼지 이 섹션 계획 때 확인한다 | Numbers-5 항목 레슨 사이 "→ 5-1" 행 |

- 상태: 확인 요청만

#### 5-11 Comparison #1 - More, Less, Most

| 칸 | 구분 | 내용 | 출처 |
|---|---|---|---|
| 레슨 사이 | 확인 필요 | ← Numbers-6: 두 배, 세 배, 네 배, 이쩜오 배를 배웠다. 비교하는 문장(두 배 더 강해요)은 듣지 않았다. 학생은 Numbers를 듣지 않고 올 수 있다. 배를 여기서 이어받을지 이 섹션 계획 때 확인한다 | Numbers-6 항목 레슨 사이 "→ 5-11" 행 |

- 상태: 확인 요청만
