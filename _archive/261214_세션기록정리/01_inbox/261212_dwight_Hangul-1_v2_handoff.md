# dwight 호출 handoff: Hangul-1 대사 v2

작성: 2026-12-12, 메인 세션. Ji 요청: "dwight를 부를 핸드오프 프롬프트 써줘."

## 메인 세션이 할 일

1. 부르기 전 확인:
   - 지시서 [261212_Hangul-1_v4_dwight_03_대사_지시서.md](../../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/지시서/261212_Hangul-1_v4_dwight_03_대사_지시서.md)가 있는지.
   - 산출물 자리 [Hangul-1_draft_v4_dwight_03.md](../../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v4_dwight_03.md)가 아직 없는지. 이미 있으면 부르지 않고 Ji에게 묻는다.
2. vault 맨 위(`c:\vault\koreanwithji_vault`)에서 `dwight` 서브에이전트를 부른다(CLAUDE.md §10).
3. 아래 "dwight에게 줄 프롬프트" 블록 안을 한 글자도 바꾸지 않고 그대로 넘긴다. 내용을 보태거나 줄이지 않는다. 할 일, 입력, 열지 않는 것은 지시서에 다 있다(dwight_guide §7).
4. dwight 보고는 토씨 하나 바꾸지 않고 Ji에게 전하고, 원문을 `.claude/agent-memory/dwight/reports/{YYMMDD}_Hangul-1_v2_보고.md`에 저장한다(dwight_guide §5. `{YYMMDD}`는 부른 날).

배경(dwight에게는 넘기지 않는다):
- 이번 판은 `대사_guide_v3`를 재는 테스트다. Brian판(`draft/Hangul-1_draft_v1_brian.md`, 보고 [261212_Hangul-1_v3_brian_01_보고.md](../../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_v3_brian_01_보고.md))과 비교한다(Ji 2026-12-12).
- Brian판과 Brian 보고 내용은 dwight에게 넘기지 않는다. dwight가 같은 자리에서 걸리는지가 비교로 보려는 것이다.
- 비교 조건 차이: Brian은 대사_guide_v3를 작성 기록까지 전체로 보았고, dwight는 지시서 칸 6대로 작성 기록 앞(107행)까지만 연다(Ji 2026-12-12 질문 4).
- 지시서는 메인 세션이 쓴다(Ji 2026-12-12). 같은 날 첫 호출은 지시서 파일 없이 대화로 넘겨서 Ji가 취소했다(남긴 파일 없음).

## dwight에게 줄 프롬프트

```
Dwight, 지시서대로 Hangul-1 영어 대사 v2를 써 줘.

지시서: 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/지시서/261212_Hangul-1_v4_dwight_03_대사_지시서.md

## Ji 원문 (2026-12-12)
"동시에 dwight도 불러서 dwight판 v2 작성하게 시켜놔."
"v2 작성 중에 dwight v1 자기가 전에 쓴 판 못보게 프롬프트에 지시해줘"

시작 순서는 네 정의 "시작할 때"대로 한다(MEMORY.md, dwight_guide.md, 지시서). 보고는 dwight_guide §5 모양으로 한다.
```
