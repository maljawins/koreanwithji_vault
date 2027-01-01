# self_check_system v1 (셀프 검토 체계)

**→ 닫힘 (Ji 2026-12-24)**: Brian은 셀프 체크와 셀프 개선을 하지 않는다. Brian은 dwight판 검토와 수정, Brian판, 보고만 맡는다([brian.md](../../../../.claude/agents/brian.md) 역할, [decisions.md](decisions.md) D-261224-1). 이 문서는 따르지 않는다. 셀프 체크와 셀프 개선 체계는 spector로 새로 기획하고, 이 문서는 그 기획의 재료다.

> **지금 상태 (2026-12-13, Brian)**
> - v1 첫 판이다. Brian이 Hangul-1 v2_dwight_02, v2를 실제로 고치면서 [revision_guide_v1](../../../../_archive/270102_파일체계_재구성/revision_guide_v1.md)과 같은 때 재료 파일을 덮어썼다(Ji 2026-12-12, [261212_Hangul전정비_Round1.md](261224_brian-memory_before_audit/grilling/261212_Hangul전정비_Round1.md) Round 3 Q3).
> - 본문 §1에는 Ji가 확인한 기준만 둔다(Round 3 Q4). Hangul-1에서 해 본 방법은 Ji 판정 전이라 §2에 따로 두었다. 기준이 아니다. 레슨 하나의 Ji 판정이 끝날 때마다 Brian이 근거를 붙여 고칠 안을 올리고, Ji가 "응"하면 고친다. 파일 판 번호는 Ji가 "올려"라고 할 때만 바꾼다(Round 4 Q4).
> - 나눔(Round 4 Q1 (나)): 이 파일은 체계다(누가, 언제, 어느 산출물, 예측 목록, 원본 보관, 판정에서 이해도 셈까지, 장치). 고치는 법은 revision_guide_v1이다.
> - 옛 [재료] 절은 지웠다. 원문은 백업 [재료/self_check_system_v1_재료.md](재료/self_check_system_v1_재료.md)의 [재료] 절에 그대로 있다(의도를 모르는 독자, 바깥 심판, 쓴 Agent는 자기 글을 자기 뜻으로 듣는다, 옛 lesson-listener 위치, 검증은 목적으로, 도구 결과를 의심하지 않은 사례, ji_intention의 "갈린 곳", 지금 있는 장치).
> - 2026-12-15 Brian(Hangul-2 v1_dwight_01 수정, brian_guide B1 하는 것 3): §2 예측 목록 모양에 근거 칸, 렌즈 칸, 문장 번호, 최고 예 옮김 줄. 실물에 Hangul-2.
> - 2026-12-18 Brian(Hangul-3 v1_dwight_01 수정, brian_guide B1 하는 것 3): §2 예측 목록에 V4-006 미리보기 What 검증, V4-008 placeholder 명시적 연결 검증, V4-009 불필요한 안내 제거 검증, V4-001 중복 연결 제거 검증 추가. 실물에 Hangul-3.
> - 2026-12-14 메인 세션: §1 "판정에서 이해도 셈까지"를 리셋 뒤 Round 1 Q2·13·14 흐름과 빌드 4 Q6(Hangul-1은 지금 기준으로 다시 셈)으로 고쳤다. §3 "두고 본 곳" 닫힘(Ji 2026-12-14 빌드 4 응).

레슨 제작 중에는 따르지 않는다(위 닫힘). 아래는 Brian이 셀프 체크를 맡던 때의 기록이다.

## 1. [확정] Ji가 정한 것: 따른다

(재료 파일의 [확정] 줄을 앞에 그대로 두고, 2026-12-12 Ji 결정을 뒤에 더했다.)

- selfcheck에서 Brian이 할 일은 대사 편집, 검토, 수정이다. 이해도로 Ji의 입맛에 맞춘다(Ji 2026-12-12). Brian이 대사 agent(dwight)의 판을 고쳐 Brian 수정본을 내고, Ji가 두 판을 함께 본다([02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/261212_brian_dwight_계획.md](셀프지속개선계획/261212_brian_dwight_계획.md)). 셀프 검토는 Brian이 직접 하거나, 메인 세션 agent가 Brian의 셀프 검토 체계를 그대로 써서 한다. 그때 쓰는 것은 두 가이드다. 고치는 법은 [revision_guide_v1](../../../../_archive/270102_파일체계_재구성/revision_guide_v1.md), 체계는 [self_check_system_v1](self_check_system_v1.md)다(Ji 2026-12-12). production_guide_v3 §3과 [CLAUDE.md §1-1](<../../../../CLAUDE.md#1-1. 레슨 제작>) 2에 반영함.
- 셀프 검토 자리는 outline 1차, outline 2차, 영어 대사, conti 뒤다(production_guide_v3 §3, Ji 2026-12-02). (→ 방향 바뀜 2026-12-08: outline은 한 번, production_guide_v3 §3.)
- 셀프 점검 체계는 따로 기획해서 도입한다. 작업 중에 쌓인 feedback 기록을 분석해서 만든다(Ji 2026-12-04). 그 전까지는 잠정으로, 산출물을 내기 전에 그 step의 가이드대로 이행됐는지 확인한다. 무엇으로 확인하는지는 각 가이드가 정한다(production_guide_v3 §3, outline은 outline_guide §8).
- 셀프 검토 때 ji_intention을 읽을지는 체계를 정할 때 정한다. 그때까지는 [CLAUDE.md §1-1](<../../../../CLAUDE.md#1-1. 레슨 제작>) 2번 기준을 따른다(Ji 2026-12-02).
- 체계를 도입하면, 과거 실패 사례를 새 체계로 다시 돌려 옛 판과 비교하는 테스트를 한다(Ji 2026-12-02, production_guide 재설계 순서).
- (2026-12-12 Ji 결정, 아래 줄들) **어느 산출물**: 레슨을 가리지 않는다. 단계는 대사 step부터다. outline과 conti 셀프 검토는 §3 [열림](Round 2 Q4, Round 4 Q3).
- **원본 보관**: 대사 agent와 Brian은 따로 일한다. 대사 agent의 판은 고치지 않고 그대로 두고, Brian 수정본을 따로 낸다. Ji가 두 판을 함께 본다([02_product/02_course_creation/instructions/05_self-improve/decisions.md](decisions.md) D-261212-6, 계획서 §3). 그래서 Ji가 Brian 수정본을 고친 곳은 Brian 이해도의 빈 곳으로, 두 판의 차이는 가이드와 맥락이 모자란 크기로 읽을 수 있다(D-261212-1 뜻, D-261212-4).
- **예측 목록**: Brian은 대사 agent의 판을 본 뒤, Ji가 보기 전에, 고치기 전에 예측 목록을 남긴다(D-261212-5). 위치는 레슨 폴더 `self-check/{YYMMDD}_{L}_v{N}_dwight_{NN}_예측.md`다(Round 3 Q5. 처음 자리 Brian 메모리 `revisions/`에서 2026-12-21 레슨 폴더로, production_guide_v3 §5).
- **판정에서 이해도 셈까지**: Brian 수정본에서 고친 곳 하나하나가 "Ji가 이렇게 원할 것"이라는 예측이다(D-261212-5). Ji는 고친 곳마다 매기지 않는다. Ji가 Brian판에 ji판을 내고(가단계), Ji와 메인 세션이 나단계 판을 거쳐 FINAL을 확정하면(다단계), 메인 세션이 출처표.py로 FINAL에 이어진 판의 가·나·다 단계를 재고, Brian이 FINAL을 Brian판·dwight판과 맞대어 판정 안(문장 운명 A~F, 맞음/부분/틀림, Agent 몫/Ji 몫)을 예측 목록 파일 끝 절에 쓰고, Ji는 "Ji 확인 필요" 줄을 훑어 확인한다. 판정은 FINAL 기준이다(Ji 2026-12-16, 옛 결정(첫 ji판으로만 판정. 리셋 뒤 Round 1 Q2, Round 13 Q1, Round 14 Q1)을 바꿈). Brian이 안 고쳤는데 Ji가 고친 곳은 빗나감(무르게)으로 센다(D-261212-5). 적중률은 (맞음 + 0.5 x 부분) / 판정 수다(D-261211-1). Hangul-1은 첫 ji판이 Brian판 위가 아니었다. 그래서 Hangul-1의 출발점은 자리 단위로 센다: Ji 1차를 기준으로, 같은 자리에서 dwight와 Brian을 똑같이 맞음/부분/틀림으로 매기고 Ji 몫 자리는 뺀다(메인 세션이 셈, Ji 2026-12-14 빌드 4 Q6과 그 뒤 답). 문장 단위 운명 표는 Hangul-2부터다. 하는 법은 [brian_guide §3](<../../../../.claude/agent-memory/brian/brian_guide.md#3. 작업 카드>) B2, 셈은 B4. 식과 판정어 뜻은 [판정검토표_용어.md](261224_brian-memory_before_audit/grilling/판정검토표_용어.md).
- **업그레이드**: 레슨 하나의 Ji 판정이 끝날 때마다 Brian이 근거를 붙여 이 체계와 revision_guide를 고칠 안을 올리고, Ji가 "응"하면 고친다(Round 4 Q4). 수정 뒤 매번 지시서 개선 제안도 올린다(D-261212-8).

## 2. Ji 판정 전: Hangul-1에서 해 본 것 (기준이 아니다)

Brian이 2026-12-13 Hangul-1 `v2_dwight_02`, v2를 고치며 쓴 방법이다. Ji 판정 뒤 맞은 것만 §1로 올릴 안을 낸다. 실물: [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/self-check/261213_Hangul-1_v2_dwight_02_예측.md](../../production/02_Hangul/1_Introduction_to_Hangul/self-check/261213_Hangul-1_v2_dwight_02_예측.md), [261213_Hangul-1_v4_dwight_03_예측.md](../../production/02_Hangul/1_Introduction_to_Hangul/self-check/261213_Hangul-1_v4_dwight_03_예측.md).

- **저장 순서**: 예측 목록을 저장한 뒤 수정본을 편집한다. 수정본 파일을 먼저 만들 때는 원본 복사만 하고 바이트가 같은지 확인한다.
- **예측 목록 모양**
  - 머리: 무엇을 언제 보고 남겼나, 셈 규칙, ID 규칙(수정본 주석과 보고 표와 1:1), 평가 기준, 원인 갈래(revision_guide_v1 §2), 확신 등급.
  - "고친 곳" 표: ID / 자리 / 전 / 예측(후) / 기준 줄 / 원인 / 확신 / 출처. 줄마다 Ji 판정 하나를 받는다.
  - "두고 본 곳" 표: Brian이 보고도 고치지 않은 자리와 이유. Ji가 여기를 고치면 빗나감(무르게)이다. 대사 agent가 잘한 곳도 여기 적는다. Brian의 지난 빗나감이 모두 Ji보다 무르게 매긴 쪽이라([R48_판정검토.md](261224_brian-memory_before_audit/grilling/R48_판정검토.md) "빗나간 방향") 무르게 둔 곳이 드러나게 하려는 것이다.
  - 수정본을 쓰며 문구가 바뀌면 예측 줄은 고치지 않고 끝에 "바뀐 문구"로 덧붙인다. 예측이 Ji가 보기 전의 판단이라는 것을 지키려는 것이다.
- **Hangul-2에서 더한 것**(2026-12-15, 실물 [02_product/02_course_creation/production/02_Hangul/2_Consonants/self-check/261215_Hangul-2_v1_dwight_01_예측.md](../../production/02_Hangul/2_Consonants/self-check/261215_Hangul-2_v1_dwight_01_예측.md))
  - "고친 곳" 표의 칸: ID / 자리(S) / 전 / 예측(후) / 근거 / 렌즈 / 원인 / 확신. "기준 줄"을 "근거"로 넓혔고(가이드 절, 프로필, 실례집 §11-4, v4 재료 행), "렌즈"는 빔 / 덧댐 / 걸리지 않음(V4-007 시험 중, 고치는 법은 revision_guide_v1 §2). "출처"(Brian이 처음부터 쓴 판에서 온 문구)는 Hangul-2에 그런 판이 없어 뺐다.
  - 자리에 dwight판 문장 번호(S)를 단다. 번호는 [판정사례표_셈.py](261224_brian-memory_before_audit/grilling/판정사례표_셈.py) `sentences()` 차례라, FINAL 뒤 운명 표(brian_guide B2. 잠정 Ji 2026-12-22, harness 파일정리 grilling Round 13 Q7: spector 기획 때 다시 봄)가 같은 번호로 문장을 짝짓는다.
  - "고친 곳" 표 아래에 최고 예 옮김 줄과 빔·덧댐 수를 적는다. 빔이 한 레슨에 2건 이상이면 보고에 올린다(V4-007 올림 조건은 Ji 판정에서 Agent 몫으로 선 빔으로 센다).
  - 이번 바퀴는 ji판 전에 끝나 판정 안 절이 없다(Hangul-2 바퀴 grilling Round 1 Q1). ji판이 오면 이 파일 끝에 붙인다. (→ 바뀜 2026-12-17: 판정 안은 FINAL과 출처 표 뒤에 붙인다, brian_guide B2.)
- **확신 등급**: 높음(기준 줄이 바로 댄다) / 중간(기준 줄로 대지만 Ji의 다른 판단이 있을 수 있다) / 낮음(취향 경계). Ji 판정과 맞대어 Brian의 확신이 맞는지 보려는 것이다.

## 3. [열림] 아직 정하지 않은 것

- 체계와 세부: 청자(의도를 모르는 독자)의 위치와 입력, hook 같은 장치, 가이드를 따르게 하는 Skill화, subagent(Ji 2026-12-04 고려 중).
- 점검이 형식만 채우는 대리물이 되지 않게 하는 법. 예: [CLAUDE.md §6-5](<../../../../CLAUDE.md#6. 작업 원칙>) 본질 점검 줄이 형식만 채워질 위험([CLAUDE.md §6](<../../../../CLAUDE.md#6. 작업 원칙>) "수단을 채운 상태를 완료 조건으로 삼지 않는다").
- 셀프 검토에서 나온 수정까지 revision_guide가 다룰지. (→ 닫힘: 다룬다, Round 4 Q1 (나).)
- 분석할 feedback 기록의 모양: 레슨 수정기록과 근거표. 수정기록을 분석할 수 있는 모양으로 남기는 것은 [revision_guide §3](<../../../../_archive/270102_파일체계_재구성/revision_guide_v1.md#3. [열림] 아직 정하지 않은 것>) [열림]에 있다.
- (2026-12-13 더함) **"두고 본 곳"을 셈에 어떻게 넣나.** Ji가 고치지 않은 "두고 본 곳"을 맞음으로 세어 판정 수에 넣을지, 빗나감만 셀지. D-261212-5는 빗나감만 말한다. (→ 닫힘 2026-12-14: 운명 표에서 Brian이 안 고치고 Ji도 안 고친 문장은 운명 A, Brian 칸은 "-"로 Brian 적중에 넣지 않는다. 빗나감 B만 센다. brian_guide B2, Round 13 Q1, Ji 빌드 4 응)
- (2026-12-13 더함) **확신 등급을 셈에 쓸지.** 등급별 적중률을 따로 볼지.
- (2026-12-13 더함) **판정 규칙 전체.** 적중의 정의와 판정어는 일부만 정해졌다(부분 0.5는 D-261211-1). 전체 채택은 Round 46 Q1에서 열림([.claude/agent-memory/brian/MEMORY.md](../../../../.claude/agent-memory/brian/MEMORY.md) "미정").
