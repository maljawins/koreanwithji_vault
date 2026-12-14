# Brian 결정 목록

Ji가 정한 것 가운데 Brian 일에 닿는 것. 줄마다 근거 원문 위치를 단다. 옛 결정은 지우지 않고 "→ 닫힘 / 방향 바뀜 / 번복(날짜, 근거)"을 단다(brian.md 메모리 표).
만든 때: 2026-12-12, Brian. 같은 날 메인 세션이 Ji 답(D-261212-3~6, 2026-12-11 절)을 반영. 2026-12-13 Brian이 D-261212-7~9와 "→ 바뀜" 줄을 더함(brian_guide §3-4 1). 아직 옮기지 않은 것: 12-04·12-05 grilling, [instructions/재료/13_대사_guide_v3_재료.md](../../../02_product/02_course_creation/instructions/재료/13_대사_guide_v3_재료.md), [14_outline_guide_v3_재료.md](../../../02_product/02_course_creation/instructions/재료/14_outline_guide_v3_재료.md), [00_agenda.md](../../../_archive/261214_세션기록정리/대사_퀄리티_261208/00_agenda.md)의 결정(MEMORY.md "아직 없는 것").
경로: [raw/](raw/), [grilling/](grilling/)은 [.claude/agent-memory/brian/](./) 아래다.

---

## 2026-12-12 agent 세팅 계획

원문: [raw/261212_agent세팅계획_Ji원문.md](raw/261212_agent세팅계획_Ji원문.md). 흐름과 나머지 결정(dwight는 Brian 전용 sonnet subagent, 지시서는 Brian이 문서를 가리키며 씀, Hangul-1 새로, 두 판 제출과 주석, 파일 이름, revision_guide 시점)은 계획서 [02_product/셀프지속개선계획/261212_brian_dwight_계획.md](../../../02_product/셀프지속개선계획/261212_brian_dwight_계획.md) §3에 있다. 여기 옮기지 않는다.

### D-261212-1. selfcheck system에서 Brian이 할 일은 대사 편집, 검토, 수정이다
- Ji 원문: "selfcheck system에 대한 Ji 최종 결정: Brian이 할 일은 대사편집, 검토, 수정이다 → 이해도를 통해 Ji의 "입맛"에 맞춰서"
- 뜻(Brian): Brian은 dwight판을 고쳐 Brian 수정본을 내고, 고친 곳마다 수정 의도를 주석으로 단다. 고칠 기준은 가이드만이 아니라 Brian의 이해도(판정 데이터와 패턴)다. 그래서 Brian판과 dwight판의 차이가 "가이드와 맥락 밖에 Brian이 더 아는 것"이고, Ji가 Brian판을 고친 곳이 Brian 이해도의 빈 곳이다.
- 번복한 것: D-261211-4(셀프 점검 전에 대사 가이드 v3 확정본을 만든다). Ji 2026-12-12: "잠정목록 1-4 번복이다." Hangul-1에서 Brian은 [대사_guide_v3_초안.md](../../../_archive/261212_대사가이드_v3초안/대사_guide_v3_초안.md)로 고친다. → 바뀜(2026-12-12 대사_guide_v3, CLAUDE.md §1-1 1. 2026-12-13 호출 지시: dwight v1도 "평가 기준은 지금 대사_guide_v3", 그때 기준이나 지시서에서 온 곳은 같이 가린다).
- 닿는 곳: `self_check_system.md` [확정]에 한 줄 넣음(Ji 2026-12-12 Q3 (나) OK).
- 더한 것(Ji 2026-12-12): 셀프 검토는 Brian이 직접 하거나, 메인 세션 agent가 Brian의 셀프 검토 체계를 그대로 써서 한다. 그때 쓰는 것이 revision_guide.md다(Ji 2026-12-12). production_guide_v3 §3, CLAUDE.md §1-1 2에 반영(메인 세션).

### D-261212-2. "맥락 없는 새 Agent" 정책을 바꾼다. dwight에게 메모리와 맥락을 준다
- Ji 원문: "3. 맥락 없는 새 Agent 정책 수정한다. dwight에게는 메모리와 맥락을 줘서 제대로 작성하게 한다."
- 뜻(Brian): 대사를 쓰는 agent를 "가이드와 실례집만 든 빈 agent"로 시험하지 않는다. dwight는 자기 메모리([.claude/agent-memory/dwight/](../dwight/))와 Brian 지시서가 가리키는 맥락을 받고 쓴다.
- dwight 맥락을 고른 기준(Brian 2026-12-12): Ji가 확인한 vault 문서만 가리킨다. Brian 메모리는 가리키지 않는다. → Ji가 메인 세션에 재검토를 시킴(2026-12-12, 메인 세션 보고). 결과가 나면 여기 단다. → 결과(2026-12-12 저녁, 계획서 §3 "읽기·쓰기 체계"): 맥락 절은 [dwight/dwight_guide.md](../dwight/dwight_guide.md)로 옮김. Hangul-1 v1 때 받은 원문은 [dwight/reports/261212_Hangul-1_당시_맥락.md](../dwight/reports/261212_Hangul-1_당시_맥락.md)에 얼림.
- → 닫힘: 완료 조건은 D-261212-4.

### D-261212-3. 잠정 결정 목록에 대한 Ji 답은 이해도 셈에 넣지 않는다
- Ji 원문(2026-12-12): "(a), (b) 잠정목록으로 같은 질문을 두 번 세게 하지 않는다. 잠정목록은 _archive로 보관처리했음." "위에 말한대로 잠정목록은 카운트 하지 않게 한다." "brian의 데이터 잠정목록 가리키게 하는 사항 없게해줘"
- 번복한 것: 계획 1번("brian은 ... 잠정목록에 대해 판단한 기록도 데이터로 쓰도록 한다").
- 한 것(메인 세션 2026-12-12): 판정사례표에서 S7 6행을 빼고, 그 답으로 매긴 기존 행(7, 48, 235, 252, 269)을 그 답 전의 판정으로 되돌림. R45 Q1-B(269)는 맞음 → 보류. baseline 출발점을 다시 얼림. Brian 메모리 안에서 그 목록과 원문 사본을 가리키는 줄을 없앰. 원문 사본과 1판 baseline 사본은 Brian 메모리 밖으로 옮김.
- 그 답에 든 Ji 결정은 결정으로 따른다(아래 2026-12-11 절). 판정으로 세지 않을 뿐이다.

### D-261212-4. 2차 목적 완료 조건 B를 바꾼다 (Ji 2026-12-12, Brian Q1 OK)
- 새 문구: 메모리와 맥락을 받은 대사 agent(dwight)가 Brian 지시서(→ 바뀜: 메인 세션이 쓴 지시서, D-261212-7)대로 쓰고 Brian이 고친 판에서, Ji가 고칠 곳이 취향 수준뿐. dwight판과 Brian판의 차이가 레슨마다 줄어드는지도 같이 본다(그 차이는 가이드와 맥락이 모자란 크기).
- 옛 문구(Round 24): 맥락 없는 새 Agent가 가이드 v3와 실례집만 들고 레슨을 처음부터 썼을 때, Ji가 고칠 곳이 취향 수준뿐.
- → 바뀜(Ji 2026-12-14, 대사퀄리티 지속개선 grilling Round 2 Q1·Round 4 Q1·Q2): 최종 목표는 Ji가 직접 쓴 대사와 구별되지 않는 판, 지금 단계 기준은 Ji의 수정이 전부 Ji 몫뿐(Agent 몫 0). 분류 "실패/취향"은 "Agent 몫/Ji 몫"으로. 정본은 [대사_guide_v3.md](../../../02_product/02_course_creation/instructions/대사_guide_v3.md) §0. 기록은 [grilling/261213_대사퀄리티_지속개선_grilling.md](grilling/261213_대사퀄리티_지속개선_grilling.md).
- 반영한 곳(메인 세션): brian.md 2차 목적·A-2 정의, [대사_guide_v3_초안.md](../../../_archive/261212_대사가이드_v3초안/대사_guide_v3_초안.md) §0, [instructions/재료/13_대사_guide_v3_재료.md](../../../02_product/02_course_creation/instructions/재료/13_대사_guide_v3_재료.md) §0.

### D-261212-5. Hangul-1에서 Brian 이해도를 세는 법 (Ji 2026-12-12, Brian Q2 OK)
- Brian 수정본에서 고친 곳 하나하나를 "Ji가 이렇게 원할 것"이라는 예측으로 본다. Ji가 두 판을 판정할 때 고친 곳마다 맞음/부분/틀림을 매긴다. Brian이 안 고쳤는데 Ji가 고친 곳은 빗나감(무르게)으로 센다.
- 따로 예측 목록은 dwight판을 본 뒤, Ji가 보기 전에 수정 단계에서 남긴다.
- 바꾼 것: A-1 보고 Q5, brian.md 1차 목적 "첫 적용" 줄.

### D-261212-6. dwight와 Brian은 따로 일한다. Ji가 메인 세션에서 직접 부른다
- Ji 원문(2026-12-12): "dwight, brian 따로 작업한다. 오늘 내가 main session으로 직접 dwight를 불러서 Hangul-1 작성시켜볼 수 있게한다. 그리고 brian을 불러서 dwight 대사를 수정을 맡겨본다."
- 뜻: 지시서를 메인 세션이 넘기는 대신 Ji가 메인 세션에서 dwight를 부른다. dwight판이 나오면 Ji가 Brian을 불러 수정을 맡긴다. 지시서 머리와 §5 보고 줄을 메인 세션이 이 뜻에 맞춰 고침.

### D-261212-7. 지시서는 메인 세션이 쓴다
- Ji 원문(2026-12-12, v2 지시서 3행에 메인 세션이 옮김): "v2 - 응 네가 쓴다. 앞으로도 네가 쓴다."
- 뜻: dwight 지시서는 메인 세션이 dwight_guide §7의 칸만 채워 쓴다. Brian은 지시서를 쓰지도 직접 고치지도 않는다.
- 번복한 것: 계획서 §3 "Brian이 dwight 지시서를 직접 쓴다"(그 줄에 "→ 바뀜"이 이미 있음).
- 닿는 곳: brian_guide §3-3(옮김), dwight_guide §7, production_guide_v3 §2 step 3, dwight 정의 "역할".

### D-261212-8. Brian은 dwight판을 고친 뒤 매번 지시서 개선 제안을 올린다
- 근거(Ji 2026-12-12, 원문은 메인 세션 전달. 적힌 곳: brian_guide §3-4 8, dwight_guide §7 첫 줄, dwight 정의 "역할"): Brian은 지시서를 직접 고치지 않고, 수정 작업 뒤 매번 지시서 개선 제안을 올린다. Ji의 "응" 뒤 메인 세션이 반영한다.
- 첫 적용: 2026-12-13 Hangul-1 dwight v1·v2 수정 보고([reports/261213_Hangul-1_dwight수정_보고.html](reports/261213_Hangul-1_dwight수정_보고.html) "지시서 개선 제안").

### D-261212-9. Hangul-1 v2: dwight와 Brian이 같은 입력과 대사_guide_v3로 따로 쓴다
- 근거(Ji 2026-12-12, 메인 세션 전달. 적힌 곳: v2 지시서 §6, [reports/261212_Hangul-1_v1_brian_보고.md](reports/261212_Hangul-1_v1_brian_보고.md) 머리): v2는 대사_guide_v3를 재는 테스트다. Brian도 같은 입력과 v3로 Hangul-1을 따로 썼고([Hangul-1_draft_v1_brian.md](../../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v1_brian.md)), dwight는 v1을 보지 않고 처음부터 v2를 썼다. Ji가 두 판을 비교한다.
- 뒤이은 일(2026-12-13 호출): Brian이 dwight v1, v2를 각각 고친다. 수정본 이름은 [Hangul-1_draft_v1_dwight_brian수정.md](../../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v1_dwight_brian수정.md), [Hangul-1_draft_v2_dwight_brian수정.md](../../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v2_dwight_brian수정.md)(brian_guide §3-4 6의 `{L}_draft_vN_brian`과 다름. `_v1_brian`이 이미 처음부터 쓴 판이라서다. 이름 규칙 안은 호출 2).

---

## 2026-12-13 호출 1 Q1~Q5 Ji 답과 그 뒤 결정

원문: 호출 2 프롬프트(메인 세션, 2026-12-13 15:18). 경위는 conversation_log 2026-12-13 14:20, 14:28, 14:33, 15:07, 15:16.

### D-261213-1. native Korean word 정의와 3-6 block 자리 문장은 둔다 (Q1, Q3)
- Ji 원문: "Q1. 둔다" "Q3. 둔다"
- 뜻: native Korean word = "originally Korean, as opposed to borrowed from Chinese"(호출 1 수정본 문구). 3-6에서 "block에 자음 자리가 하나(와 받침)"라서 영어처럼 자음이 몰리지 못한다는 이유를 말한다. 둘 다 outline보다 한 걸음 간 문장이지만 Ji가 받았다.

### D-261213-2. Romanization은 코스 전체에서 Hangul 섹션에서만 쓴다 (Q2)
- Ji 원문: "Q2. Numbers에도 안 쓸거다. romanization이 쓰이는 곳은 전체 코스중에 Hangul section하나뿐이다."
- 반영: 레슨 계획 코스 공통 271행(메인 세션 2026-12-13 14:28). 섹션 순서는 Hangul, Numbers, Level 1~12.
- 닿는 곳: 대사의 "From Level one on"은 Numbers를 비워 둔다. outline v2 58행도 같다(Ji에게 보인 판이라 메인이 안 고침, 보고만).

### D-261213-3. 평가 기준은 최신 기준이다. 대상과 기준은 Ji가 메인 세션을 통해 전한다 (Q4 고친 답)
- Ji 원문(14:28): "2차 호출 때 1차 호출 때 brian의 수정작업물을 대상으로 자기의 평가를 재점검해서 이번 audit 때 어떻게 improve할 수 있는지 본질에 맞게 고민하고 다양한 관점에서 접근한다. 어떤 작업물을 평가하라는지는 Ji가 메인세션을 통해 전달해줄 것."
- 반영(메인 세션): brian_guide §3-2(14:33), revision_guide_v1 §1-1 끝 줄(15:07).

### D-261213-4. 가이드 밖 어긋남은 메인 세션이 찾아 고친다 (Q5)
- Ji 원문: "Q5. 이것 메인세션이 찾아서 보고하도록"
- 반영: production_guide_v3 15·25·28·30·118·119·139·194행, ji_intention 97행(14:20).

### D-261213-5. 호출 2는 vault 전부 열람 (이번 호출만)
- Ji 원문: "이 때는 brian에게 vault내 모든 자료들에 액세스 승인." "이번 호출 시에는 작업데이터와 + vault내 모든 데이터 액세스 허용"
- 예외는 그대로: .env 등 키 파일(Hard Stop 4), raw 읽기만(Hard Stop 3). 다음 호출부터는 brian_guide §5가 다시 산다.

---

## 2026-12-11 Ji 결정 (Ji가 직접 쓴 답, 원문 인용)

원문 파일은 Ji가 보관 처리했고 가리키지 않는다(D-261212-3). 결정은 아래 인용으로 남긴다. 판정으로 세지 않는다.

### D-261211-1. 이해도는 예측 적중률로 잰다. 부분은 0.5 적중
- Ji 원문: "이해도는 예측 적중률로 잰다 OK 부분을 0.5로 세자는 안 OK"
- 식: 적중률 = (맞음 + 0.5 × 부분) / (맞음 + 부분 + 틀림). Ji 직접과 보류는 세지 않는다([grilling/판정검토표_용어.md](grilling/판정검토표_용어.md)).

### D-261211-2. Hangul-1 작업 순서를 바꾼다
- Ji 원문: "지금 계획 변경 → 메인 세션에서 outline 점검 후 brian을 통해 Hangul-1 대사를 새로 작업해볼 것"
- → 방향 바뀜(Ji 2026-12-12): 계획서 흐름(Brian 지시서 → dwight 대사 → Brian 수정).

### D-261211-3. 대사 Agent는 레슨 계획에서 찾은 연관 레슨을 본다
- Ji 원문: "대사 Agent는 앞 레슨을 보는 게 아니라 레슨 계획에서 연관된 레슨을 찾아서 본다.가 정확함."
- 반영(Ji 2026-12-12 Q3 (라) OK): [대사_guide_v3_초안.md](../../../_archive/261212_대사가이드_v3초안/대사_guide_v3_초안.md) §2-4, production_guide_v3 §0 예와 step 3 입력 줄.

### D-261211-4. 셀프 점검은 Brian을 통해, 그 전에 대사 가이드 v3 확정본
- Ji 원문: "셀프 점검은 brian을 통해 진행할 것임. 그 전에 brian 셀프 점검 시 쓸 대사 가이드 v3 확정본을 만든다. (동일한 가이드를 대사 agent가 instruction으로 받게 한다.)"
- → 번복(Ji 2026-12-12): D-261212-1.

### D-261211-5. 학생 위치는 레슨 계획과 outline을 크로스 검증해 잡는다
- Ji 원문: "학생 위치를 잡는 법은 레슨 계획과 아웃라인을 크로스 검증한다. (1-3과도 연관이 있음) 그래야 커리큘럼 상 이전의 관련있었던 레슨의 내용을 찾아서 대사에서 reference할 수 있음. 이 시스템을 잘 구축해놓으면 내가 누누이 강조했던 커리큘럼 전체의 "맥락"을 정확히 코스 전반에 걸쳐 녹여낼 수 있음. 아직 커리큘럼상 초반이기 때문에 build as we go한다."

### D-261211-6. 대사 Agent가 ji_intention을 여는 때: 제안은 OK, 실행은 v3 확정본 뒤
- Ji 원문: "이건 제안 OK. 단 아직은 대사 agent를 만들기 이전이니 실행은 보류. 대사 가이드는 우선 v3 초안을 따른다. v3 확정본나오면 그때 대사 agent에게 연결 예정 (brian과 대사 agent 둘 다 볼 수 있도록 한다.)"

### D-261211-7. 가이드에 "잠정"으로 적힌 것을 다시 볼 때
- Ji 원문: "revision_guide.md작성은 Hangul-1의 수정작업을 진행하면서 동시에 진행한다. 그전까지는 잠정." "다른 섹션 결정이 영향을 줄 때 또한 위에 revision_guide.md를 만들면서 다룬다." "input_guide.md 28행 - 맞다 brian판 Hangul-1 초안을 테스트하기 전까지는 아직은 잠정이다." "영향 받는 레슨 찾기(잠정) 체계는 1-5에서 답변한 내용대로 구축한다." "Hangul-1 대사 완성 후 conti까지 가면서 conti_guide 혹은 display_guide.md 또는 필요하다면 둘 다를 완성할 때 확정한다.이 때 production_guide_v3.md 96행 판별 질문을 시작점으로 한다."
- revision_guide 시점은 Ji 2026-12-12 답 5(만족 갈래, v3 확정과 같은 때)로 좁혀짐(계획서 §3).
