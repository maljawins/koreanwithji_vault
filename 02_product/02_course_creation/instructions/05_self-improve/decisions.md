# Brian 결정 목록

Ji가 정한 것 가운데 Brian 일에 닿는 것. 줄마다 근거 원문 위치를 단다. 옛 결정은 지우지 않고 "→ 닫힘 / 방향 바뀜 / 번복(날짜, 근거)"을 단다([brian.md](../../../../.claude/agents/brian.md) 메모리 표).
만든 때: 2026-12-12, Brian. 같은 날 메인 세션이 Ji 답(D-261212-3~6, 2026-12-11 절)을 반영. 2026-12-13 Brian이 D-261212-7~9와 "→ 바뀜" 줄을 더함(`brian_guide` §3-4 1). 2026-12-14 Brian이 D-261214-1~4를 더함(빌드 2, `brian_guide` B5). 2026-12-15 메인 세션이 D-261215-1, Brian이 D-261215-2~5(Hangul-2 바퀴 grilling, `brian_guide` B1 여는 것 1)를 더함. 아직 옮기지 않은 것: 12-04·12-05 grilling, [재료/13_대사_guide_v3_재료.md](재료/13_대사_guide_v3_재료.md), [14_outline_guide_v3_재료.md](재료/14_outline_guide_v3_재료.md), [00_agenda.md](../../../../_archive/261214_세션기록정리/대사_퀄리티_261208/00_agenda.md)의 결정(MEMORY.md "아직 없는 것"). → 바뀜(대사퀄리티 지속개선 grilling Round 11 Q1, Ji 2026-12-14): 옮기지 않고 필요할 때 원천을 연다. MEMORY.md에 "아직 없는 것" 절은 없어졌고, 이 뜻은 MEMORY 데이터 색인 [decisions.md](decisions.md) 행에 있다. 2026-12-24 메인 세션이 D-261224-1과 "→ 방향 바뀜(… D-261224-1)" 줄을 더함(Ji 지시).
경로: [raw/](261224_brian-memory_before_audit/raw/), [grilling/](261224_brian-memory_before_audit/grilling/)은 [.claude/agent-memory/brian/](../../../../.claude/agent-memory/brian/) 아래다.

---

## 2026-12-24 Brian 역할 축소 (메인 세션 기록, Ji 결정)

원문: conversation_log 2026-12-24(Ji 지시 세 번).

### D-261224-1. Brian은 dwight판 검토와 수정, Brian판, 보고만 맡는다. 셀프 체크와 셀프 개선은 spector로 새로 기획한다
- Ji 원문(2026-12-24): "현재 brian은 'dwight판 검토와 수정, Brian판, 보고' 만 맡도록 한다. 나머지 B2, B3, B4, 지시서 개선 제안, 예측 목록은 전부 spector를 어떻게 만들지 기획할 때 쓸 재료들임. (예전에 brian이 어떻게 했었는지 참고용. 셀프체크, 셀프개선체계 build는 새로 접근할 예정.)" / "레슨지표표, 판정사례표 등은 self-check와 self-improve, 즉 앞으로 만들 spector가 할 일이다." / "vault내 전부 brian이 셀프검토, 셀프개선한다는 내용 남지 않게 coherent하게 맞춰줘."
- 뜻: Brian은 예측 목록, 판정 안, 이해도 셈, 레슨 지표표, 협업 보고, 지시서 개선 제안, 가이드 개선 안을 하지 않는다. 가이드와 지시서를 고칠 안은 메인 세션이 낸다. Brian 보고 11 "dwight 결과물 평가"는 보고의 일부라 남는다.
- 번복한 것: 아래 "→ 방향 바뀜(Ji 2026-12-24, D-261224-1)" 줄이 달린 결정의 Brian 몫.
- 닿는 곳: [brian.md](../../../../.claude/agents/brian.md) 역할, `brian_guide`, [CLAUDE.md §1-1](<../../../../CLAUDE.md#1-1. 레슨 제작>) 2, `production_guide_v3`, `revision_guide_v1`, `self_check_system_v1`, ji-script-writing, ji-system-design, dwight 문서, v4 재료, Ji 목소리 프로필, 레슨 폴더 인덱스. 손보기 전 Brian·dwight 문서 원문: [brian_dwight_문서_261224/](261224_brian-memory_before_audit/brian_dwight_문서_261224/).

---

## 2026-12-12 agent 세팅 계획

원문: [261212_agent세팅계획_Ji원문.md](261224_brian-memory_before_audit/raw/261212_agent세팅계획_Ji원문.md). 흐름과 나머지 결정(dwight는 Brian 전용 sonnet subagent, 지시서는 Brian이 문서를 가리키며 씀, Hangul-1 새로, 두 판 제출과 주석, 파일 이름, `revision_guide` 시점)은 계획서 [02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/261212_brian_dwight_계획.md §3](<셀프지속개선계획/261212_brian_dwight_계획.md#3. Ji가 정한 것 (2026-12-12)>)에 있다. 여기 옮기지 않는다.

### D-261212-1. selfcheck system에서 Brian이 할 일은 대사 편집, 검토, 수정이다
- → 방향 바뀜(Ji 2026-12-24, D-261224-1): Brian이 할 일은 dwight판 검토와 수정, Brian판, 보고다. "이해도로 입맛에 맞춘다"와 "셀프 검토는 Brian이 하거나 메인 세션이 Brian의 체계로 한다"는 spector 기획 재료다.
- Ji 원문: "selfcheck system에 대한 Ji 최종 결정: Brian이 할 일은 대사편집, 검토, 수정이다 → 이해도를 통해 Ji의 "입맛"에 맞춰서"
- 뜻(Brian): Brian은 dwight판을 고쳐 Brian 수정본을 내고, 고친 곳마다 수정 의도를 주석으로 단다. 고칠 기준은 가이드만이 아니라 Brian의 이해도(판정 데이터와 패턴)다. 그래서 Brian판과 dwight판의 차이가 "가이드와 맥락 밖에 Brian이 더 아는 것"이고, Ji가 Brian판을 고친 곳이 Brian 이해도의 빈 곳이다.
- 번복한 것: D-261211-4(셀프 점검 전에 대사 가이드 v3 확정본을 만든다). Ji 2026-12-12: "잠정목록 1-4 번복이다." Hangul-1에서 Brian은 [대사_guide_v3_초안.md](../../../../_archive/261212_대사가이드_v3초안/대사_guide_v3_초안.md)로 고친다. → 바뀜(2026-12-12 대사_guide_v3, [CLAUDE.md §1-1](<../../../../CLAUDE.md#1-1. 레슨 제작>) 1. 2026-12-13 호출 지시: v2_dwight_02도 "평가 기준은 지금 대사_guide_v3", 그때 기준이나 지시서에서 온 곳은 같이 가린다).
- 닿는 곳: [self_check_system_v1_재료.md](재료/self_check_system_v1_재료.md) [확정]에 한 줄 넣음(Ji 2026-12-12 Q3 (나) OK).
- 더한 것(Ji 2026-12-12): 셀프 검토는 Brian이 직접 하거나, 메인 세션 agent가 Brian의 셀프 검토 체계를 그대로 써서 한다. 그때 쓰는 것이 revision_guide.md다(Ji 2026-12-12). production_guide_v3 §3, [CLAUDE.md §1-1](<../../../../CLAUDE.md#1-1. 레슨 제작>) 2에 반영(메인 세션).

### D-261212-2. "맥락 없는 새 Agent" 정책을 바꾼다. dwight에게 메모리와 맥락을 준다
- Ji 원문: "3. 맥락 없는 새 Agent 정책 수정한다. dwight에게는 메모리와 맥락을 줘서 제대로 작성하게 한다."
- 뜻(Brian): 대사를 쓰는 agent를 "가이드와 실례집만 든 빈 agent"로 시험하지 않는다. dwight는 자기 메모리([.claude/agent-memory/dwight/](../../../../.claude/agent-memory/dwight/))와 Brian 지시서가 가리키는 맥락을 받고 쓴다.
- dwight 맥락을 고른 기준(Brian 2026-12-12): Ji가 확인한 vault 문서만 가리킨다. Brian 메모리는 가리키지 않는다. → Ji가 메인 세션에 재검토를 시킴(2026-12-12, 메인 세션 보고). 결과가 나면 여기 단다. → 결과(2026-12-12 저녁, 계획서 §3 "읽기·쓰기 체계"): 맥락 절은 [.claude/agent-memory/dwight/dwight_guide.md](../../../../.claude/agent-memory/dwight/dwight_guide.md)로 옮김. Hangul-1 v1 때 받은 원문은 [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_당시_맥락.md](../../production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_당시_맥락.md)에 얼림.
- → 닫힘: 완료 조건은 D-261212-4.

### D-261212-3. 잠정 결정 목록에 대한 Ji 답은 이해도 셈에 넣지 않는다
- → 방향 바뀜(Ji 2026-12-24, D-261224-1): Brian은 이 결정의 셀프 체크와 셀프 개선 몫(예측, 판정, 이해도 셈, 지표)을 하지 않는다. spector 기획 재료다.
- Ji 원문(2026-12-12): "(a), (b) 잠정목록으로 같은 질문을 두 번 세게 하지 않는다. 잠정목록은 _archive로 보관처리했음." "위에 말한대로 잠정목록은 카운트 하지 않게 한다." "brian의 데이터 잠정목록 가리키게 하는 사항 없게해줘"
- 번복한 것: 계획 1번("brian은 ... 잠정목록에 대해 판단한 기록도 데이터로 쓰도록 한다").
- 한 것(메인 세션 2026-12-12): 판정사례표에서 S7 6행을 빼고, 그 답으로 매긴 기존 행(7, 48, 235, 252, 269)을 그 답 전의 판정으로 되돌림. R45 Q1-B(269)는 맞음 → 보류. baseline 출발점을 다시 얼림. Brian 메모리 안에서 그 목록과 원문 사본을 가리키는 줄을 없앰. 원문 사본과 1판 baseline 사본은 Brian 메모리 밖으로 옮김.
- 그 답에 든 Ji 결정은 결정으로 따른다(아래 2026-12-11 절). 판정으로 세지 않을 뿐이다.

### D-261212-4. 2차 목적 완료 조건 B를 바꾼다 (Ji 2026-12-12, Brian Q1 OK)
- → 방향 바뀜(Ji 2026-12-24, D-261224-1): Brian은 이 결정의 셀프 체크와 셀프 개선 몫(예측, 판정, 이해도 셈, 지표)을 하지 않는다. spector 기획 재료다.
- 새 문구: 메모리와 맥락을 받은 대사 agent(dwight)가 Brian 지시서(→ 바뀜: 메인 세션이 쓴 지시서, D-261212-7)대로 쓰고 Brian이 고친 판에서, Ji가 고칠 곳이 취향 수준뿐. dwight판과 Brian판의 차이가 레슨마다 줄어드는지도 같이 본다(그 차이는 가이드와 맥락이 모자란 크기).
- 옛 문구(Round 24): 맥락 없는 새 Agent가 가이드 v3와 실례집만 들고 레슨을 처음부터 썼을 때, Ji가 고칠 곳이 취향 수준뿐.
- → 바뀜(Ji 2026-12-14, 대사퀄리티 지속개선 grilling Round 2 Q1·Round 4 Q1·Q2): 최종 목표는 Ji가 직접 쓴 대사와 구별되지 않는 판, 지금 단계 기준은 Ji의 수정이 전부 Ji 몫뿐(Agent 몫 0). 분류 "실패/취향"은 "Agent 몫/Ji 몫"으로. 정본은 [대사_guide_v3.md §0](<../../../../_archive/270102_파일체계_재구성/대사_guide_v3.md#0. 완료 기준>). 기록은 [261213_대사퀄리티_지속개선_grilling.md](261224_brian-memory_before_audit/grilling/261213_대사퀄리티_지속개선_grilling.md).
- 반영한 곳(메인 세션): [brian.md](../../../../.claude/agents/brian.md) 2차 목적·A-2 정의, [대사_guide_v3_초안.md §0](<../../../../_archive/261212_대사가이드_v3초안/대사_guide_v3_초안.md#0. 완료 기준>), [재료/13_대사_guide_v3_재료.md §0](<재료/13_대사_guide_v3_재료.md#0. 완료 기준 (Ji, Round 24)>).

### D-261212-5. Hangul-1에서 Brian 이해도를 세는 법 (Ji 2026-12-12, Brian Q2 OK)
- → 방향 바뀜(Ji 2026-12-24, D-261224-1): Brian은 이 결정의 셀프 체크와 셀프 개선 몫(예측, 판정, 이해도 셈, 지표)을 하지 않는다. spector 기획 재료다.
- Brian 수정본에서 고친 곳 하나하나를 "Ji가 이렇게 원할 것"이라는 예측으로 본다. Ji가 두 판을 판정할 때 고친 곳마다 맞음/부분/틀림을 매긴다. Brian이 안 고쳤는데 Ji가 고친 곳은 빗나감(무르게)으로 센다.
- 따로 예측 목록은 dwight판을 본 뒤, Ji가 보기 전에 수정 단계에서 남긴다.
- 바꾼 것: A-1 보고 Q5, [brian.md](../../../../.claude/agents/brian.md) 1차 목적 "첫 적용" 줄.

### D-261212-6. dwight와 Brian은 따로 일한다. Ji가 메인 세션에서 직접 부른다
- Ji 원문(2026-12-12): "dwight, brian 따로 작업한다. 오늘 내가 main session으로 직접 dwight를 불러서 Hangul-1 작성시켜볼 수 있게한다. 그리고 brian을 불러서 dwight 대사를 수정을 맡겨본다."
- 뜻: 지시서를 메인 세션이 넘기는 대신 Ji가 메인 세션에서 dwight를 부른다. dwight판이 나오면 Ji가 Brian을 불러 수정을 맡긴다. 지시서 머리와 §5 보고 줄을 메인 세션이 이 뜻에 맞춰 고침.

### D-261212-7. 지시서는 메인 세션이 쓴다
- Ji 원문(2026-12-12, v2 지시서 3행에 메인 세션이 옮김): "v2 - 응 네가 쓴다. 앞으로도 네가 쓴다."
- 뜻: dwight 지시서는 메인 세션이 dwight_guide §7의 칸만 채워 쓴다. Brian은 지시서를 쓰지도 직접 고치지도 않는다.
- 번복한 것: 계획서 §3 "Brian이 dwight 지시서를 직접 쓴다"(그 줄에 "→ 바뀜"이 이미 있음).
- 닿는 곳: brian_guide §3-3(옮김), dwight_guide §7, production_guide_v3 §2 step 3, dwight 정의 "역할".

### D-261212-8. Brian은 dwight판을 고친 뒤 매번 지시서 개선 제안을 올린다
- → 방향 바뀜(Ji 2026-12-24, D-261224-1): Brian은 지시서 개선 제안을 올리지 않는다. 지시서와 가이드를 고칠 안은 메인 세션이 낸다.
- 근거(Ji 2026-12-12, 원문은 메인 세션 전달. 적힌 곳: brian_guide §3-4 8, dwight_guide §7 첫 줄, dwight 정의 "역할"): Brian은 지시서를 직접 고치지 않고, 수정 작업 뒤 매번 지시서 개선 제안을 올린다. Ji의 "응" 뒤 메인 세션이 반영한다.
- 첫 적용: 2026-12-13 Hangul-1 `v2_dwight_02`·v2 수정 보고([02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261213_Hangul-1_v5_v6_brian_보고.html](../../production/02_Hangul/1_Introduction_to_Hangul/feedback/261213_Hangul-1_v5_v6_brian_보고.html) "지시서 개선 제안").

### D-261212-9. Hangul-1 v2: dwight와 Brian이 같은 입력과 대사_guide_v3로 따로 쓴다
- 근거(Ji 2026-12-12, 메인 세션 전달. 적힌 곳: v2 지시서 §6, [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_v3_brian_01_보고.md](../../production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_v3_brian_01_보고.md) 머리): v2는 대사_guide_v3를 재는 테스트다. Brian도 같은 입력과 v3로 Hangul-1을 따로 썼고([Hangul-1_draft_v3_brian_01.md](../../production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v3_brian_01.md)), dwight는 v1을 보지 않고 처음부터 v2를 썼다. Ji가 두 판을 비교한다.
- 뒤이은 일(2026-12-13 호출): Brian이 v2_dwight_02, v2를 각각 고친다. 수정본 이름은 [Hangul-1_draft_v6_brian_03.md](../../production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v6_brian_03.md), [Hangul-1_draft_v5_brian_02.md](../../production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v5_brian_02.md)(brian_guide §3-4 6의 `{L}_draft_vN_brian`과 다름. `_v1_brian`이 이미 처음부터 쓴 판이라서다. 이름 규칙 안은 호출 2).

---

## 2026-12-15 Hangul-2 바퀴 grilling Round 1~3 (Brian 기록, B1 여는 것 1)

원문: [261215_Hangul-2_바퀴_grilling.md](261224_brian-memory_before_audit/grilling/261215_Hangul-2_바퀴_grilling.md)(아래 "R1 Q1" 등. Ji 답 인용은 그 파일에 있다). log 2026-12-15 01:40~01:55. 시간 순서: 이 grilling(01:40~01:55)이 아래 feedback 폴더 결정(13:59~14:07)보다 앞이다. R1 Q4는 R2 Q5로, R1 Q5는 R2 Q4로 다시 물어 정해졌다.

### D-261215-2. Hangul-2 첫 바퀴는 Brian 수정까지 돌고, Ji 판정 없이 잴 수 있는 것만 잰다 (R1 Q1·Q3, R2 Q1·Q3)
- 공통 원인: 끝이 정해지지 않으면 conti 앞에서 멈추거나 끝났는지 모른다. 끝을 ji판 전으로 당기면 Ji 판정에서 나오는 수(Agent 몫, 운명 표, 자리 적중률)가 없으니 그 수를 이번 바퀴의 성공으로 삼지 않는다.
- 판별 질문: "이 수는 dwight판과 Brian판만으로, Ji 판정 없이 셀 수 있는가?"
- 정한 것
  - 바퀴: outline v1 그대로 → 메인 세션 지시서 → dwight판·보고 → Brian 검토·예측 목록·Brian판·보고. 끝은 Brian 수정(ji판 전)(R1 Q1 Ji 답, 추천에서 바뀜).
  - 셀 것(R2 Q3): (a) Brian이 고친 dwight 문장 수와 비율(셈.py `sentences()`), (b) 고친 곳마다 근거 칸(가이드 절, 프로필, 실례집 §11-4, V4 행, 렌즈), (c) 예측 목록은 Hangul-1 모양, 판정은 ji판 때. 레슨지표표 행은 이번에 찍지 않는다.
  - 성공 문장(R2 Q1): 멈추거나 되묻지 않고 돌고, 끝에 (1) 고친 문장 수와 근거, (2) 새 장치(v4 시험 행, 4MAT·CLEAR 렌즈, skills 주입)가 쓰였는지, (3) 지시서·가이드 개선 제안이 나와 Ji가 ji판 전에 무엇부터 고칠지 정할 수 있다. 근거: 대사_guide_v3 §0 "dwight판과 Brian판의 차이가 레슨마다 줄어드는지"는 판정 없이 잴 수 있다.
  - 잣대(R1 Q3 OK): Hangul-2에 꼭 필요한 열린 규칙만 닫고 나머지는 Hangul-1 자리셈 방식 그대로. 이번 바퀴는 Ji 판정 셈이 없어 실제로 쓰는 잣대는 R2 Q3이다.

### D-261215-3. outline v1은 셀프 점검 없이 그대로 대사 입력이고, 그것을 Ji 확인으로 적는다 (R1 Q2, R2 Q2)
- 공통 원인: 지시서 칸 2는 Ji 확인 outline을 입력으로 적는데, v1은 파일 머리에 "Ji 확인 전"이 남아 있었다.
- 판별 질문: "Ji 확인 기록은 파일 머리가 아니라 레슨 계획 상태 칸에 있는가?"(production_guide_v3 §3, dwight_guide §3-2)
- 정한 것: 레슨 계획 Hangul-2 상태 칸과 레슨 폴더 인덱스 v1 행에 "Ji 확인 2026-12-15(셀프 점검 없이 v1 그대로 대사 입력으로)". 파일 머리 "Ji 확인 전"은 그 전 표시다.

### D-261215-4. 4MAT·CLEAR는 별도 스킬이 아니라 렌즈 한 단계와 시험 행이다 (R1 Q6)
- → 방향 바뀜(Ji 2026-12-24, D-261224-1): Brian은 빔/덧댐을 가르지 않는다(ji-script-writing "Brian이 검토할 때"에서 지움). 렌즈 V4-007은 v4 재료의 시험 행으로 남는다.
- 공통 원인: Hangul-1 Agent 몫(물음, 다시 부르기, 곱씹는 맺음, 안내)이 4MAT·CLEAR를 칸처럼 채운 모양과 같았다. 별도 스킬은 체크리스트가 되기 쉽다(과정_기록 #95).
- 판별 질문: "이 문장을 지우면 학생이 왜, 어디에 붙여, 무엇을 남길지 가운데 하나를 잃는가? 잃는다면 그 일을 설명으로 했는가?"(V4-007)
- 정한 것: ji-script-writing §3에 렌즈, [v4 재료](재료/대사_guide_v4_재료.md) V4-007 시험 중. Brian은 고친 곳마다 빔/덧댐을 가른다. 올림 조건: 한 레슨에서 빔이 Agent 몫 2건 이상이면 별도 4MAT·CLEAR 스킬(D안)을 다시 본다. 대사_guide_v3 §4 Calibrate 정의에서 "진단"을 뺐다.

### D-261215-5. 실행과 확인의 길 (R2 Q4·Q5·Q6, R3 Q1)
- 정한 것
  - skills 주입은 시험 호출 없이 첫 실전 호출에서 확인한다. 지시서와 Brian 호출문에 "보고 맨 첫 줄에 미리 실린 스킬 이름"(R2 Q5). 이유: 비용 0, 실패해도 dwight_guide §4 링크가 대체 길.
  - 지시서 칸 3 = V4-002. 칸 7 = 협업보고_2 §7 dwight 몫, V4-001·002·004·005, V4-007. V4-006은 칸에 넣지 않고 셀프 점검에서(R2 Q6).
  - 정리 묶음 여섯(outline_guide_v3 머리, 과정_기록 깨진 링크, revision_guide 38·52행, 두 MEMORY와 decisions 색인, 과정_기록 #86 자리 칸, [CLAUDE.md §1-1](<../../../../CLAUDE.md#1-1. 레슨 제작>) 23행)(R2 Q4).
  - 순서(R3 Q1): 정리 묶음 → 4MAT·CLEAR 반영 → 상태 칸 → 지시서는 그 세션, dwight 호출과 Brian 호출은 핸드오프 프롬프트로 새 세션. dwight가 끝나면 Ji 확인 없이 바로 Brian을 부른다.
- 부딪힘(표시): R2 Q6은 칸 7에 협업보고_2 §7을 "넣는다"고 했고, 실제 Hangul-2 지시서 칸 7은 dwight 지표와 맞은 곳을 옮겨 적었다. 뒤 결정 D-261215-1(같은 날 14:07)은 칸 7을 "링크만, 옮겨 적지 않음"으로 바꿨다. → 뒤 결정을 따른다(Hangul-3 지시서부터). Brian 판단이라 Ji 확인 필요(Hangul-2 v1 Brian 보고 10).
- 부딪힘(표시): V4-006은 R2 Q6대로 칸 7에 없었고, dwight는 셀프 점검에서 V4-006을 돌린 기록이 없다(dwight 보고 §8). ji-script-writing §5-4는 시험 중 행을 다 본다고 적는다. 칸 7의 부분 목록이 전체 목록으로 읽혔다(Brian 추정, Hangul-2 v2_brian_01 보고 10).

## 2026-12-15 feedback 폴더 (메인 세션 기록, Ji 결정)

원문: conversation_log 2026-12-15 13:59, 14:05, 14:06, 14:07(Ji 손그림과 답 "1 OK / 2 OK 단 brian판정 ji 판정 둘 다에 대한 '배운 것'을 쌓도록 한다... / 3. 응", "feedback에 feedback_brian, feedback_dwight폴더로 나눠서 구분한다", "응. 빌드 이대로 수정한 뒤 dwight에서 brian수정까지 진행해줘").

### D-261215-1. 레슨 보고는 공용 feedback 폴더에 두고, dwight는 Brian 판정과 Ji 판정 둘 다에서 배운다
- → 방향 바뀜(Ji 2026-12-24, D-261224-1): 협업 보고와 `self-check/`는 셀프 체크 자료라 Brian이 쓰지 않는다. dwight 배운 것의 출처는 Brian 판정(Brian 보고 11) 하나다.
- 공통 원인: Brian 폴더에 판정 자료와 dwight에게 갈 피드백이 섞여 있어, 통째로 막으면 메인 세션이 옮겨 적어야 했고(지시서 칸 7) 통째로 열면 판정 자료까지 열렸다.
- 판별 질문: "이 파일은 dwight가 다음 판에서 배울 피드백인가, Brian의 판정 자료인가?"
- 정한 것
  - dwight 보고 폴더와 Brian 보고 폴더(Brian 보고, 협업 보고). 두 폴더는 dwight와 Brian이 다 읽고, 각자 자기 폴더에만 쓴다. 2026-12-21부터 자리는 레슨 폴더 `feedback/`(두 보고)와 `self-check/`(협업 보고)다(production_guide_v3 §5). Brian 폴더 `reports/`는 Ji가 따로 요청한 보고만.
  - dwight 배운 것의 출처는 둘: Brian 판정(Brian 보고 11 "dwight 결과물 평가", 정의는 dwight_guide §5)과 Ji 판정(협업 보고 "dwight 몫"). 줄마다 출처를 적고, 부딪히면 Ji 판정을 따른다.
  - 지시서 칸 7은 두 파일을 링크만 한다. 옮겨 적지 않는다(D-261214-3의 칸 7 옮기기를 바꿈).
  - dwight가 읽는 문서(dwight 폴더, feedback 폴더)는 Brian 폴더 파일을 이름으로만 쓴다(dwight_guide §6).
- 자리: [dwight_guide §4](<../../../../.claude/agent-memory/dwight/dwight_guide.md#4. 쓰는 것>)·[§5](<../../../../.claude/agent-memory/dwight/dwight_guide.md#5. 보고 (dwight와 Brian이 같은 파일 형식으로 쓴다, 대사퀄리티 지속개선 grilling Round 15 Q2, Ji 2026-12-14)>)·[§6](<../../../../.claude/agent-memory/dwight/dwight_guide.md#6. 열지 않는 것>)·[§7](<../../../../.claude/agent-memory/dwight/dwight_guide.md#7. 지시서 칸 (메인 세션이 레슨마다 채운다, Ji 2026-12-12)>), [brian_guide](../../../../.claude/agent-memory/brian/brian_guide.md) B1·B3·§4.

## 2026-12-14 셀프 지속개선 체계 grilling Round 11~15와 빌드 1 Ji 답

원문(Ji 답 인용과 질문 전문): [02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/1213_대사퀄리티 지속개선 grilling.md](<셀프지속개선계획/1213_대사퀄리티 지속개선 grilling.md>)(아래 "md"와 행 번호, 2026-12-14 빌드 2 때 센 행). 질문별 정리: [261213_대사퀄리티_지속개선_grilling.md](261224_brian-memory_before_audit/grilling/261213_대사퀄리티_지속개선_grilling.md). 체계 정본: [체계설계_최종안_261214.html](셀프지속개선계획/체계설계_최종안_261214.html). 반영된 곳(빌드 1, 메인 세션): brian_guide §3 카드, dwight_guide §3~§5·§7, production_guide_v3 step 3. 여기는 공통 원인과 판별 질문만 두고, 자세한 정의는 그 문서들을 가리킨다.
같은 날 Round 1~10(리셋 뒤)의 결정은 아직 여기 없다. D-261212-4 "→ 바뀜" 줄만 있다(빌드 2 보고에 올림).

### D-261214-1. 어느 일에 무엇을 열고 어디에 쓰는지는 한 곳에만 둔다 (Round 11 Q1, Round 12 Q2, Round 15 Q2, 빌드 1 Q1)
- → 방향 바뀜(Ji 2026-12-24, D-261224-1): Brian 작업 카드는 B1 하나다. B2~B5는 spector 기획 재료다.
- 공통 원인: 같은 길(여는 파일, 쓰는 자리, 다음 파일)을 여러 문서에 적거나 Agent가 추측하게 두면, 레슨이 쌓일수록 문서끼리 어긋나고 agent마다 다른 파일을 연다.
- 판별 질문: "이 길이 이미 작업 카드나 레슨 폴더 인덱스, 보고 형식 한 곳에 있는가? 있으면 다른 곳에는 가리키기만 한다."
- 정한 것
  - 작업 카드: brian_guide §3 B1~B5, dwight_guide §3 D1. 카드마다 언제 / 여는 것 / 하는 것 / 쓰는 것 / 다음 작업(Round 11 Q1).
  - MEMORY는 지금 상태(10줄 이내), 데이터 색인, 규칙 메모만. 이력은 이 파일과 log(Round 11 Q1). patterns.md 안 만듦, 빈 edits/ 지움(Round 11 Q1).
  - 링크 사슬: 파일 머리 `입력:` 링크 + 파일을 만든 쪽이 레슨 폴더 인덱스 행. 규칙은 dwight_guide §4 한 곳(Round 12 Q2).
  - 보고: dwight와 Brian이 같은 파일 형식으로 각자 `reports/{YYMMDD}_{L}_vN_{dwight|brian}_보고.md`에 직접 쓴다. 형식은 dwight_guide §5 한 곳, 10은 Brian만(Round 15 Q2, Ji가 dwight도 더함).
  - [brian.md](../../../../.claude/agents/brian.md) 시작 2: 레슨 작업과 grilling 기록이면 brian_guide 카드를 따른다(빌드 1 Q1).
- 원문: md 1003~1017(Round 11 Q1 질문). Ji "Round 11 - Q1 - OK / Round 11 - Q2 - OK"는 md에 인용이 없고 [conversation_log](../../../../01_inbox/conversation_log/conversation_log.md) 2026-12-14 17:00 항목에 있다. md 1111~1135(Round 12 Q2와 Ji 답 "Round 12 - Q2 - OK"), md 1300~1323(Round 15 Q2와 Ji 답), md 1273~1283(빌드 1 Q1 "Q1 - OK").
- → 바뀜: Round 11 Q1의 `다음:` 줄과 판정 안 따로 파일은 Round 12 Q2로 바뀜(`다음:` 줄 없음, 판정 안은 예측 목록 파일 끝 절).

### D-261214-2. 판정 데이터는 Ji 손에서 나온 것만, dwight와 Brian을 섞지 않고 센다 (Round 13 Q1, Round 14 Q1, Round 15 Q1)
- → 방향 바뀜(Ji 2026-12-24, D-261224-1): Brian은 이 결정의 셀프 체크와 셀프 개선 몫(예측, 판정, 이해도 셈, 지표)을 하지 않는다. spector 기획 재료다.
- 공통 원인: Agent 손(Brian 완성본, 다른 판에서 고르기, Agent가 알 수 없던 Ji 몫)이 판정 데이터에 섞이면 수가 누구의 개선도 보이지 않는다.
- 판별 질문: "이 수는 Ji가 직접 고친 첫 ji판에서, 그 agent가 근거로 알 수 있었던 자리만으로 셌나?"
- 정한 것
  - 문장 운명 표 A~F. F(Ji 몫)는 셈 밖. dwight 생존율 = (A + D) / (A~E). 짝짓기는 difflib 유사도 0.9(Round 13 Q1). 정의는 brian_guide B2.
  - Hangul-1은 같은 식으로 셀 수 없어 대리 참고값으로만 둔다. dwight 추세의 첫 점은 Hangul-2(Round 13 Q1).
  - ji 사본은 메인 세션, 판정 안과 완성본은 Brian이 같은 부름에서, 판정과 운명 표는 첫 ji판만, 그 뒤 회차는 레슨 지표표 "Ji 수정 회차"에만, FINAL 저장·레슨 계획 상태 칸·인덱스 행은 메인 세션(Round 14 Q1).
  - 운명 표 의도 칸: 고친 자리(B~E)마다 "의도 맞음, 표현 빗나감" / "의도 다름", dwight와 Brian 따로. 의도 적중률을 지표표에(Round 15 Q1).
- 원문: md 1143~1152, 1165~1173(Round 13 Q1과 Ji "둘 다 응"), md 1216~1231, 1239~1250(Round 14 Q1과 Ji "R14 Q1 - OK"), md 1288~1302, 1309~1317(Round 15 Q1과 Ji "R15 Q1 - OK").
- 부딪힘(표시, 빌드 2 보고에 올림): 예비 Round 7 Q2(Ji OK, 2026-12-13): 63.8%를 판정사례표에 "Ji 1차 고르기(대리)"로 넣는다. Round 13 Q1·Q2(설계 5-4 #5): 63.8%는 CSV 밖, 지표표에 "대리" 줄로만. → 바뀜(Round 13, 뒤 결정을 따름. Brian 판단이라 Ji 확인 필요).

### D-261214-3. 수는 계기판이다. "개선이 되나"와 "Ji가 어디를 봐야 하나"에 답하는 자리에만 쓴다 (Round 11 Q2, Round 12 Ji 답 7, Round 13 Q2)
- → 방향 바뀜(Ji 2026-12-24, D-261224-1): Brian은 이 결정의 셀프 체크와 셀프 개선 몫(예측, 판정, 이해도 셈, 지표)을 하지 않는다. spector 기획 재료다.
- 공통 원인: 수가 쌓이기만 하고 쓰이는 자리가 없거나, 작은 표본으로 Ji가 볼 곳을 빼 버리면 이해도가 Ji의 목적(Agent 몫 0, 대사_guide_v3 §0)에 닿지 않는다.
- 판별 질문: "이 수가 다음 판정에서 Ji가 볼 곳을 정하거나 레슨 사이 개선을 보이는가? 표본이 그 판단을 버틸 만큼인가?"
- 정한 것
  - 레슨 지표표: Brian 폴더 CSV 한 파일, 레슨마다 한 행. 셈.py에 더하고 새 스크립트는 만들지 않는다(Round 11 Q2). 칸은 brian_guide B4.
  - 각자 자기 수만: dwight 수는 협업 보고 "dwight 몫" 절 → 지시서 칸 7, Brian 수는 MEMORY "지금 상태"(Round 11 Q2, Round 15 Q1로 의도 적중률 더함). → 바뀜(2026-12-15, D-261215-1): 칸 7은 옮겨 적지 않고 feedback 폴더의 협업 보고를 링크한다.
  - 목표: 두 률 모두 90%~100%(Round 12 Ji 답 7).
  - 가름: 범주 적중률 90% 이상이고 표본 5개 이상이면 "맞음 예상", 아니면 "Ji 확인 필요". "맞음 예상"도 판정 안에서 빼지 않는다(Round 11 Q2 본질 점검, Round 13 Q2). 표본 5와 difflib 0.9는 shortcut, Hangul-3 판정 뒤 다시 본다.
  - 셈.py는 설계 5-4의 1~6대로 고친다(Round 13 Q2).
  - 지표가 두 레슨 연달아 안 움직이거나 같은 v4 행이 계속 빗나가면 멈추고 ji-system-design §8로 그 한 곳만 본다(Round 12 Q1 해야 8).
- 원문: md 1019~1032(Round 11 Q2), md 1127~1135(Round 12 Ji 답: "7. 목표지수를 90%~100%로 놓고 낮다/높다를 가르게한다. dwight 셈 방식을 분석하고 공정한 데이터로 바꿔놓는다. 셈.py검토한다."), md 1154~1173(Round 13 Q2와 Ji 답).

### D-261214-4. 그 밖의 Ji 결정 (정본이 다른 곳이라 가리키기만)
- 존재의 목적(Ji 2026-12-14 17:36, md 1241~1242): brian.md와 [dwight.md](../../../../.claude/agents/dwight.md) "존재의 목적" 절이 정본이다.
- git(Round 14 Q2, md 1229~1253): 지금 branch 대신 새 branch로 push까지. Ji 원문 "agent lesson system 별도 이름의 branch로 push까지 해놓는다." 빌드 1 commit은 Ji "아니 아직"(md 1277).
- Round 12 Q1(md 1102~1135): 재점검 꼭 1~3, 해야 4·6·8을 빌드에 넣음. 묶음 9는 G4(가)·G7만 남음(설계 6절). 실행은 메인 세션 빌드 1이 했다.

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
- → 방향 바뀜(Ji 2026-12-24, D-261224-1): Brian은 이 결정의 셀프 체크와 셀프 개선 몫(예측, 판정, 이해도 셈, 지표)을 하지 않는다. spector 기획 재료다.
- Ji 원문: "이해도는 예측 적중률로 잰다 OK 부분을 0.5로 세자는 안 OK"
- 식: 적중률 = (맞음 + 0.5 × 부분) / (맞음 + 부분 + 틀림). Ji 직접과 보류는 세지 않는다([판정검토표_용어.md](261224_brian-memory_before_audit/grilling/판정검토표_용어.md)).

### D-261211-2. Hangul-1 작업 순서를 바꾼다
- Ji 원문: "지금 계획 변경 → 메인 세션에서 outline 점검 후 brian을 통해 Hangul-1 대사를 새로 작업해볼 것"
- → 방향 바뀜(Ji 2026-12-12): 계획서 흐름(Brian 지시서 → dwight 대사 → Brian 수정).

### D-261211-3. 대사 Agent는 레슨 계획에서 찾은 연관 레슨을 본다
- Ji 원문: "대사 Agent는 앞 레슨을 보는 게 아니라 레슨 계획에서 연관된 레슨을 찾아서 본다.가 정확함."
- 반영(Ji 2026-12-12 Q3 (라) OK): [대사_guide_v3_초안.md §2-4](<../../../../_archive/261212_대사가이드_v3초안/대사_guide_v3_초안.md#2. 입력>), production_guide_v3 §0 예와 step 3 입력 줄.

### D-261211-4. 셀프 점검은 Brian을 통해, 그 전에 대사 가이드 v3 확정본
- → 방향 바뀜(Ji 2026-12-24, D-261224-1): Brian은 이 결정의 셀프 체크와 셀프 개선 몫(예측, 판정, 이해도 셈, 지표)을 하지 않는다. spector 기획 재료다.
- Ji 원문: "셀프 점검은 brian을 통해 진행할 것임. 그 전에 brian 셀프 점검 시 쓸 대사 가이드 v3 확정본을 만든다. (동일한 가이드를 대사 agent가 instruction으로 받게 한다.)"
- → 번복(Ji 2026-12-12): D-261212-1.

### D-261211-5. 학생 위치는 레슨 계획과 outline을 크로스 검증해 잡는다
- Ji 원문: "학생 위치를 잡는 법은 레슨 계획과 아웃라인을 크로스 검증한다. (1-3과도 연관이 있음) 그래야 커리큘럼 상 이전의 관련있었던 레슨의 내용을 찾아서 대사에서 reference할 수 있음. 이 시스템을 잘 구축해놓으면 내가 누누이 강조했던 커리큘럼 전체의 "맥락"을 정확히 코스 전반에 걸쳐 녹여낼 수 있음. 아직 커리큘럼상 초반이기 때문에 build as we go한다."

### D-261211-6. 대사 Agent가 ji_intention을 여는 때: 제안은 OK, 실행은 v3 확정본 뒤
- Ji 원문: "이건 제안 OK. 단 아직은 대사 agent를 만들기 이전이니 실행은 보류. 대사 가이드는 우선 v3 초안을 따른다. v3 확정본나오면 그때 대사 agent에게 연결 예정 (brian과 대사 agent 둘 다 볼 수 있도록 한다.)"

### D-261211-7. 가이드에 "잠정"으로 적힌 것을 다시 볼 때
- Ji 원문: "revision_guide.md작성은 Hangul-1의 수정작업을 진행하면서 동시에 진행한다. 그전까지는 잠정." "다른 섹션 결정이 영향을 줄 때 또한 위에 revision_guide.md를 만들면서 다룬다." "input_guide.md [= [input_guide.md](../01_input/input_guide.md)] 28행 - 맞다 brian판 Hangul-1 초안을 테스트하기 전까지는 아직은 잠정이다." "영향 받는 레슨 찾기(잠정) 체계는 1-5에서 답변한 내용대로 구축한다." "Hangul-1 대사 완성 후 conti까지 가면서 conti_guide 혹은 display_guide.md [= [display_guide.md](../06_display/display_guide.md)] 또는 필요하다면 둘 다를 완성할 때 확정한다.이 때 production_guide_v3.md 96행 판별 질문을 시작점으로 한다."
- revision_guide 시점은 Ji 2026-12-12 답 5(만족 갈래, v3 확정과 같은 때)로 좁혀짐(계획서 §3).
