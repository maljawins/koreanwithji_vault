# self_check_system v1 (셀프 검토 체계)

> **지금 상태 (2026-12-13, Brian)**
> - v1 첫 판이다. Brian이 Hangul-1 dwight v1, v2를 실제로 고치면서 [revision_guide_v1](revision_guide_v1.md)과 같은 때 재료 파일을 덮어썼다(Ji 2026-12-12, [.claude/agent-memory/brian/grilling/261212_Hangul전정비_Round1.md](../../../.claude/agent-memory/brian/grilling/261212_Hangul전정비_Round1.md) Round 3 Q3).
> - 본문 §1에는 Ji가 확인한 기준만 둔다(Round 3 Q4). Hangul-1에서 해 본 방법은 Ji 판정 전이라 §2에 따로 두었다. 기준이 아니다. 레슨 하나의 Ji 판정이 끝날 때마다 Brian이 근거를 붙여 고칠 안을 올리고, Ji가 "응"하면 고친다. 파일 판 번호는 Ji가 "올려"라고 할 때만 바꾼다(Round 4 Q4).
> - 나눔(Round 4 Q1 (나)): 이 파일은 체계다(누가, 언제, 어느 산출물, 예측 목록, 원본 보관, 판정에서 이해도 셈까지, 장치). 고치는 법은 revision_guide_v1이다.
> - 옛 [재료] 절은 지웠다. 원문은 백업 [`재료/self_check_system_v1_재료.md`](재료/self_check_system_v1_재료.md)의 [재료] 절에 그대로 있다(의도를 모르는 독자, 바깥 심판, 쓴 Agent는 자기 글을 자기 뜻으로 듣는다, 옛 lesson-listener 위치, 검증은 목적으로, 도구 결과를 의심하지 않은 사례, ji_intention의 "갈린 곳", 지금 있는 장치).

레슨 제작 중에는 §1 [확정]만 따른다.

## 1. [확정] Ji가 정한 것: 따른다

(재료 파일의 [확정] 줄을 앞에 그대로 두고, 2026-12-12 Ji 결정을 뒤에 더했다.)

- selfcheck에서 Brian이 할 일은 대사 편집, 검토, 수정이다. 이해도로 Ji의 입맛에 맞춘다(Ji 2026-12-12). Brian이 대사 agent(dwight)의 판을 고쳐 Brian 수정본을 내고, Ji가 두 판을 함께 본다([02_product/셀프지속개선계획/261212_brian_dwight_계획.md](../../셀프지속개선계획/261212_brian_dwight_계획.md)). 셀프 검토는 Brian이 직접 하거나, 메인 세션 agent가 Brian의 셀프 검토 체계를 그대로 써서 한다. 그때 쓰는 것은 두 가이드다. 고치는 법은 [revision_guide_v1](revision_guide_v1.md), 체계는 [self_check_system_v1](self_check_system_v1.md)다(Ji 2026-12-12). production_guide_v3 §3과 CLAUDE.md §1-1 2에 반영함.
- 셀프 검토 자리는 outline 1차, outline 2차, 영어 대사, conti 뒤다(production_guide_v3 §3, Ji 2026-12-02). (→ 방향 바뀜 2026-12-08: outline은 한 번, production_guide_v3 §3.)
- 셀프 점검 체계는 따로 기획해서 도입한다. 작업 중에 쌓인 feedback 기록을 분석해서 만든다(Ji 2026-12-04). 그 전까지는 잠정으로, 산출물을 내기 전에 그 step의 가이드대로 이행됐는지 확인한다. 무엇으로 확인하는지는 각 가이드가 정한다(production_guide_v3 §3, outline은 outline_guide §8).
- 셀프 검토 때 ji_intention을 읽을지는 체계를 정할 때 정한다. 그때까지는 CLAUDE.md §1-1 2번 기준을 따른다(Ji 2026-12-02).
- 체계를 도입하면, 과거 실패 사례를 새 체계로 다시 돌려 옛 판과 비교하는 테스트를 한다(Ji 2026-12-02, production_guide 재설계 순서).
- (2026-12-12 Ji 결정, 아래 줄들) **어느 산출물**: 레슨을 가리지 않는다. 단계는 대사 step부터다. outline과 conti 셀프 검토는 §3 [열림](Round 2 Q4, Round 4 Q3).
- **원본 보관**: 대사 agent와 Brian은 따로 일한다. 대사 agent의 판은 고치지 않고 그대로 두고, Brian 수정본을 따로 낸다. Ji가 두 판을 함께 본다([.claude/agent-memory/brian/decisions.md](../../../.claude/agent-memory/brian/decisions.md) D-261212-6, 계획서 §3). 그래서 Ji가 Brian 수정본을 고친 곳은 Brian 이해도의 빈 곳으로, 두 판의 차이는 가이드와 맥락이 모자란 크기로 읽을 수 있다(D-261212-1 뜻, D-261212-4).
- **예측 목록**: Brian은 대사 agent의 판을 본 뒤, Ji가 보기 전에, 고치기 전에 예측 목록을 남긴다(D-261212-5). 위치는 `.claude/agent-memory/brian/revisions/{레슨}/`이고, 레슨 폴더에는 판 사이 수정기록만 둔다(Round 3 Q5).
- **판정에서 이해도 셈까지**: Brian 수정본에서 고친 곳 하나하나가 "Ji가 이렇게 원할 것"이라는 예측이다. Ji가 두 판을 판정할 때 고친 곳마다 맞음/부분/틀림을 매긴다. Brian이 안 고쳤는데 Ji가 고친 곳은 빗나감(무르게)으로 센다(D-261212-5). 적중률은 (맞음 + 0.5 x 부분) / 판정 수다(D-261211-1). 식과 판정어 뜻은 [.claude/agent-memory/brian/grilling/판정검토표_용어.md](../../../.claude/agent-memory/brian/grilling/판정검토표_용어.md).
- **업그레이드**: 레슨 하나의 Ji 판정이 끝날 때마다 Brian이 근거를 붙여 이 체계와 revision_guide를 고칠 안을 올리고, Ji가 "응"하면 고친다(Round 4 Q4). 수정 뒤 매번 지시서 개선 제안도 올린다(D-261212-8).

## 2. Ji 판정 전: Hangul-1에서 해 본 것 (기준이 아니다)

Brian이 2026-12-13 Hangul-1 dwight v1, v2를 고치며 쓴 방법이다. Ji 판정 뒤 맞은 것만 §1로 올릴 안을 낸다. 실물: [.claude/agent-memory/brian/revisions/Hangul-1/261213_v1_dwight_예측.md](../../../.claude/agent-memory/brian/revisions/Hangul-1/261213_v1_dwight_예측.md), [261213_v2_dwight_예측.md](../../../.claude/agent-memory/brian/revisions/Hangul-1/261213_v2_dwight_예측.md).

- **저장 순서**: 예측 목록을 저장한 뒤 수정본을 편집한다. 수정본 파일을 먼저 만들 때는 원본 복사만 하고 바이트가 같은지 확인한다.
- **예측 목록 모양**
  - 머리: 무엇을 언제 보고 남겼나, 셈 규칙, ID 규칙(수정본 주석과 보고 표와 1:1), 평가 기준, 원인 갈래(revision_guide_v1 §2), 확신 등급.
  - "고친 곳" 표: ID / 자리 / 전 / 예측(후) / 기준 줄 / 원인 / 확신 / 출처. 줄마다 Ji 판정 하나를 받는다.
  - "두고 본 곳" 표: Brian이 보고도 고치지 않은 자리와 이유. Ji가 여기를 고치면 빗나감(무르게)이다. 대사 agent가 잘한 곳도 여기 적는다. Brian의 지난 빗나감이 모두 Ji보다 무르게 매긴 쪽이라([.claude/agent-memory/brian/grilling/R48_판정검토.md](../../../.claude/agent-memory/brian/grilling/R48_판정검토.md) "빗나간 방향") 무르게 둔 곳이 드러나게 하려는 것이다.
  - 수정본을 쓰며 문구가 바뀌면 예측 줄은 고치지 않고 끝에 "바뀐 문구"로 덧붙인다. 예측이 Ji가 보기 전의 판단이라는 것을 지키려는 것이다.
- **확신 등급**: 높음(기준 줄이 바로 댄다) / 중간(기준 줄로 대지만 Ji의 다른 판단이 있을 수 있다) / 낮음(취향 경계). Ji 판정과 맞대어 Brian의 확신이 맞는지 보려는 것이다.

## 3. [열림] 아직 정하지 않은 것

- 체계와 세부: 청자(의도를 모르는 독자)의 위치와 입력, hook 같은 장치, 가이드를 따르게 하는 Skill화, subagent(Ji 2026-12-04 고려 중).
- 점검이 형식만 채우는 대리물이 되지 않게 하는 법. 예: CLAUDE.md §6-5 본질 점검 줄이 형식만 채워질 위험(CLAUDE.md §6 "수단을 채운 상태를 완료 조건으로 삼지 않는다").
- 셀프 검토에서 나온 수정까지 revision_guide가 다룰지. (→ 닫힘: 다룬다, Round 4 Q1 (나).)
- 분석할 feedback 기록의 모양: 레슨 수정기록과 근거표. 수정기록을 분석할 수 있는 모양으로 남기는 것은 [revision_guide](revision_guide_v1.md) §3 [열림]에 있다.
- (2026-12-13 더함) **"두고 본 곳"을 셈에 어떻게 넣나.** Ji가 고치지 않은 "두고 본 곳"을 맞음으로 세어 판정 수에 넣을지, 빗나감만 셀지. D-261212-5는 빗나감만 말한다.
- (2026-12-13 더함) **확신 등급을 셈에 쓸지.** 등급별 적중률을 따로 볼지.
- (2026-12-13 더함) **판정 규칙 전체.** 적중의 정의와 판정어는 일부만 정해졌다(부분 0.5는 D-261211-1). 전체 채택은 Round 46 Q1에서 열림([.claude/agent-memory/brian/MEMORY.md](../../../.claude/agent-memory/brian/MEMORY.md) "미정").
