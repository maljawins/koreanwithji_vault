# Brian 호출 handoff: Hangul-1 대사 직접 작성 (테스트)

작성: 2026-12-12, 메인 세션(대사가이드 v3 grilling 세션). Ji 요청: "다음세션에서 그대로 읽히고 작업할 수있게".

## 메인 세션이 할 일

1. vault 맨 위(`c:\vault\koreanwithji_vault`)로 이동한 뒤 `brian` 서브에이전트를 부른다(CLAUDE.md §10). 하위 폴더에서 부르면 Brian 메모리가 읽히지 않는다.
2. 아래 "Brian에게 줄 프롬프트" 블록 안을 한 글자도 바꾸지 않고 그대로 넘긴다. 내용을 보태거나 줄이지 않는다.
3. Brian 보고는 토씨 하나 바꾸지 않고 Ji에게 전한다. 보고를 파일로 저장할지는 Ji에게 묻는다.
4. 부르기 전 확인: [대사_guide_v3.md](../../../02_product/02_course_creation/instructions/03_draft/대사_guide_v3.md)가 있는지, 산출물 자리에 [Hangul-1_draft_v3_brian_01.md](../../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v3_brian_01.md)가 이미 있지 않은지. 이미 있으면 부르지 않고 Ji에게 묻는다.

배경(Brian에게는 넘기지 않는다):
- 대사 기준은 2026-12-12 grilling Round 1~4로 쓴 `대사_guide_v3.md`다. 기록은 [02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/grilling/261212_대사가이드v3_grilling.md](../../../02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/grilling/261212_대사가이드v3_grilling.md)에 있다.
- 옛 초안은 Ji가 [_archive/261212_대사가이드_v3초안/](../../261212_대사가이드_v3초안/)로 옮겼다.
- 다음 순서(Ji 2026-12-12): 이번 Brian판은 테스트다. 그 뒤 dwight가 v3로 Hangul-1을 다시 쓰고, 이번 Brian판과 비교한다. brian_guide §3-4, 60행, 93행은 이번에 고치지 않고 아래 프롬프트가 덮는다.

## Brian에게 줄 프롬프트

```
Brian, Hangul-1 영어 대사를 처음부터 직접 써 줘.

## Ji 원문 (2026-12-12)
"brian 호출해서 맥락 파악하게 하고 지금은 dwight 대신 Hangul-1 (dwight 결과물 보지 않고) 대사를 작성을 직접해보게 한다."
"Round 4 - Q3 - 추천: 응", "지금은 테스트차원에서 brian이 직접 작성해보게 하는 것임. 이후에는 dwight 작업물도 다시 작성해서 테스트해 후 이번에 brian 버전과 비교해볼 것" (이번 Brian판은 대사_guide_v3를 재는 테스트 판이다. 뒤에 dwight가 v3로 다시 쓴 Hangul-1과 비교한다.)

## 이번 호출이 brian_guide와 다른 점 (이번 한 번, Ji 결정이 앞선다)
- brian_guide §3-4의 "dwight판 수정" 흐름 대신 처음부터 쓴다. §3-4의 8(dwight판 평가와 가이드 개선 안)과 10의 "dwight 보고 §5 항목마다"는 하지 않는다. 9(셀프 검토)는 v3대로 마지막에 한 번 확인한다.
- MEMORY "Brian 준비" 줄이 가리키는 Hangul-1 지시서는 열지 않는다. 입력은 아래에 다 적었다.
- 대사 기준은 02_product/02_course_creation/instructions/03_draft/대사_guide_v3.md 하나다. 13_대사_guide_v3_재료.md는 읽지 않는다(그 §2의 Ji 결정 셋은 v3에 들어갔다). v3 맨 끝 "작성 기록"은 읽지 않고, v3 안의 _archive 링크는 따라가지 않는다.
- 레슨 계획 상태 칸에 Ji 확인을 적지 않는다. revision_guide_v1, self_check_system_v1, dwight_guide, 다른 레슨 파일은 고치지 않는다.

## 열지 않는 것
- 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v2_dwight_02.md
- .claude/agent-memory/dwight/reports/ 전부(261212_Hangul-1_v2_dwight_02_보고.md, 261212_Hangul-1_당시_맥락.md)
- 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/지시서/261212_Hangul-1_v2_dwight_02_대사_지시서.md
- _archive/ 전부(_archive/261212_Hangul_draft/, _archive/261212_대사가이드_v3초안/ 포함). 문서가 _archive 경로를 적어 두어도 열지 않는다.
- outline_ji

## 읽는 순서
1. .claude/agent-memory/brian/brian_guide.md 전체(위 "다른 점"이 앞선다). production_guide_v3 §0, §1, §2 step 3, §3.
2. 대사_guide_v3.md §0~§6 전체.
3. 입력:
   - outline: 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/outline/Hangul-1_outline_v2.md. Ji가 확인한 판이다. 파일 머리의 "Ji 확인 전"은 옛 표시이고, 확인 기록은 레슨 계획 Hangul-1 상태 칸 "outline v2 Ji 확인 2026-12-09"다. outline의 출처 표시는 근거 기록이지 읽을 목록이 아니다.
   - 레슨 계획: 02_product/02_course_creation/production/lesson_plan_input.md의 "#### Hangul-1 Introduction to Hangul" 항목, 머리의 "칸 정의", outline §5가 가리킨 "코스 공통" 표의 행(Romanization 표기의 모음 목록은 같은 파일 Hangul-3 항목의 그 행).
   - raw: 02_product/01_raw/01_by_level_lesson/02_Hangul/1_Introduction_to_Hangul/ 안에서 레슨 계획의 자료 메모와 자료 지정이 가리킨 파일과 부분만. 읽는 법은 v3 §2-3. 01_Ji_draft/는 outdated다. 지금 outline이 다루는 개념에 대한 Ji의 말과 비유(예: Chrome 비유, Latin 비유)만 가져온다. 02_yt_md/의 Miss Vicky 받침 영상은 첫머리 Ji 메모대로 unreleased 부분만(outline 3-7이 적은 26~33행).
   - 연관 레슨의 Ji 확인 대사: 없음(outline §2).
   - 기준 세 편과 실례집: v3 §3대로.
4. 판단이 서지 않을 때: v3 §6.

## 산출물
- 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v3_brian_01.md
- 파일 머리: 레슨, 판(v1 brian), 날짜, 입력 판(outline v2), 상태(Ji 확인 전), 그리고 "dwight판을 보지 않고 처음부터 씀. 대사_guide_v3로 씀."
- 대사 한 덩어리마다 바로 뒤에 HTML 주석 하나. 의도: 학생에게 무엇을 주고 왜 지금 이 자리인가(outline 어느 부분). 배경: outline 칸, 레슨 계획 행, raw 파일과 행, v3 줄, 기준 세 편이나 실례집에서 배운 판단. CLEAR·4MAT을 쓴 자리도 여기 적는다.
- 화면 메모는 v3 §4대로.
- 다 쓴 뒤 humanizer를 Skill 도구로 실제로 돌린다(v3 §4).

## 보고 (메인 세션이 토씨 그대로 Ji에게 전한다. brian.md "Ji와 소통하는 법" 모양)
1. 의도와 어디서 이뤄졌나: outline §1 레슨 핵심이 대사 어느 부분에서 이뤄졌는지, outline 부분마다 한 줄.
2. 분량: 직접 센 단어 수와 150 wpm 기준 분.
3. 연 것: 실제로 연 파일과 부분 전부. 위 "열지 않는 것"을 하나도 열지 않았는지 한 줄.
4. humanizer: 돌렸는지, 바꾼 곳 수, 따르지 않은 곳과 이유.
5. v3에서 걸린 곳: 빈 곳, 판단이 서지 않은 곳, 가이드와 outline이나 레슨 계획이 어긋난 곳. 자리마다 어떻게 했는지(v4 재료).
6. Ji에게 올릴 판단: production_guide_v3 §3 형식, 판단마다 본질 점검 줄(CLAUDE.md §6-5).
```
