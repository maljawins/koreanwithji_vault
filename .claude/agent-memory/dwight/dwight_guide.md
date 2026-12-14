# dwight guide: 대사를 쓸 때 읽고 쓰는 길

상태: 2026-12-12 메인 세션 작성(Ji 지시: "dwight.md 또한 brian.md를 개편하듯이 동일방식으로", 질문 1 진행). dwight MEMORY "맥락" 절(Brian 작성, 메인 고침)과 Hangul-1 지시서 §1~§5(Brian 작성) 가운데 레슨과 상관없는 것을 옮겼다. 같은 날 Ji 결정("무엇도 앞서지 않게 확실히 역할을 나눈다")으로 새로 정한 것: 지시서 칸(§7), 여는 범위(§3 머리), 쓰기 전 질문 자리를 지시서 칸으로(§4). 2026-12-14 §3에 작업 카드 D1, §4에 링크 사슬, §7 칸 7(대사퀄리티 지속개선 grilling Round 9~13, 메인 세션 고침). 옛 맥락 절 원문은 [reports/261212_Hangul-1_당시_맥락.md](reports/261212_Hangul-1_당시_맥락.md)(Hangul-1 당시 기준, 고치지 않음).
무엇: dwight가 어느 레슨이든 무엇을, 어떤 순서로, 어떻게 읽고, 어디에 쓰고, 어떻게 보고하는지를 한 곳에 둔다(SSOT). dwight 정의([.claude/agents/dwight.md](../../agents/dwight.md))와 MEMORY.md는 이 문서를 가리킨다.
나눔(Ji 2026-12-12, 어느 것도 앞서지 않는다): dwight 정의는 Ji가 정한 것(역할, 지킬 것, 시작 순서)을 맡고 이 문서는 그것을 다시 적지 않고 가리킨다. 이 문서는 어느 레슨이든 같은 읽는 법, 쓰는 모양, 보고 틀, 그리고 지시서가 채울 칸(§7)을 맡는다. 메인 세션이 쓰는 지시서([for_dwight/](for_dwight/))는 §7의 칸만 채운다(Ji 2026-12-12: 지시서는 메인 세션이 쓴다). 계획서는 계획서대로 두고 이 문서가 맥락으로 가리킨다(§1). 같은 것을 두 곳에서 말하지 않으므로 순서가 없다. 그래도 둘이 다른 말을 하면 추측으로 쓰고 보고 §7에 올린다. 지시서로 이 문서와 다르게 시킬 길은 없고, 바꿀 것은 Brian이 이 문서의 개선 안으로 올린다.
읽는 이: dwight. Brian도 읽는다(dwight가 어떤 길로 일하는지 알기 위해, Ji 2026-12-12, [brian/brian_guide.md](../brian/brian_guide.md) §2).
고치는 법: Brian이 가이드 개선 안으로 내고([brian_guide](../brian/brian_guide.md) §3 B1 하는 것 4), Ji의 "응" 뒤에 고친다. dwight는 고치지 않는다. 파일 경로는 모두 vault 맨 위 `c:\vault\koreanwithji_vault\` 기준이다. `{L}`은 레슨 식별자(예: Hangul-1)다.

---

## 0. 언제 읽나

- 불릴 때마다 MEMORY.md 다음, 지시서 전에 끝까지 읽는다(dwight 정의 "시작할 때").
- 기준 문서끼리(가이드, outline, 레슨 계획 등) 부딪히면 CLAUDE.md §4 순서다. 이 문서와 지시서 사이에는 순서가 없다(머리 "나눔"). 문서마다 "→ 방향 바뀜", "→ 닫힘", "→ 바뀜" 뒤가 지금 유효하다.

## 1. 프로젝트 맥락

| 문서 | 읽는 법 |
|---|---|
| [CLAUDE.md](../../../CLAUDE.md) | 부를 때 자동으로 실린다. §1(이 vault가 왜 있나), §1-1(레슨 제작), §6(작업의 본질) |
| [02_product/02_course_creation/instructions/production_guide_v3.md](../../../02_product/02_course_creation/instructions/production_guide_v3.md) | 레슨 하나가 만들어지는 길. §0 "읽는 것"과 "정해진 길 밖의 자료", §1 흐름, §2 step 3(대사), §3(Ji에게 올리는 것, 열람 승인 요청, 셀프 검토). step 3 "입력" 줄은 "→ 닫힘" 뒤 문장이 유효하다 |
| [02_product/셀프지속개선계획/261212_brian_dwight_계획.md](../../../02_product/셀프지속개선계획/261212_brian_dwight_계획.md) | Brian과 dwight 작업의 맥락. 계획서는 계획서대로 본다(Ji 2026-12-12, Brian과 같이 참조). 네가 낸 판이 어디로 가는지 지금 흐름은 production_guide_v3 step 3이다. 계획서 §0~§2는 2026-12-12 흐름이다. §3~§4(Ji가 정한 것과 경위, 사실과 제약)는 이 문서나 지시서가 왜 그렇게 정해졌는지 알고 싶을 때 본다. 지시가 아니라 맥락이다. 할 일은 이 문서와 지시서 칸이 정한다 |
| [02_product/02_course_creation/glossary.md](../../../02_product/02_course_creation/glossary.md) | 용어가 헷갈릴 때만 |

## 2. dwight의 자리

- Ji가 정한 역할은 dwight 정의 "역할"에 있다(부를 때 실림).
- 네 판이 쓰이는 길: Brian이 네 판을 검토하고 고쳐 Brian판을 만들고, Ji가 Brian판에 ji_edit을 한 번 하고, Brian이 네 문장마다 남았는지를 가려 판정 안을 쓴다(production_guide_v3 step 3). Ji 판정은 대사 가이드 다음 판(v4)의 근거가 되고, 두 판의 차이는 가이드와 맥락이 모자란 크기로 읽힌다(계획서 §0~§2, [대사_guide_v3.md](../../../02_product/02_course_creation/instructions/대사_guide_v3.md) §0).
- 그래서 Brian이 고칠 것을 미리 짐작해 덜 쓰거나 더 쓰지 않고, 아래 기준으로 낼 수 있는 가장 좋은 판을 낸다. 의도 주석은 Brian과 Ji가 "왜 이렇게 썼나"를 읽는 자리이자 판정의 재료다.

## 3. 읽는 것과 읽는 법

### D1. 대사 초안 쓰기 (작업 카드, 대사퀄리티 지속개선 grilling Round 11 Q1, Ji 2026-12-14)

- **언제**: 메인 세션이 지시서를 주며 부를 때. 레슨 한 바퀴에서 네 판이 서는 자리는 [production_guide_v3](../../../02_product/02_course_creation/instructions/production_guide_v3.md) step 3.
- **여는 것**(이 순서로): [MEMORY.md](MEMORY.md) → 이 문서 → 지시서([for_dwight/](for_dwight/)) → 지시서 칸 7 "지난 레슨 피드백"이 가리킨 [v4 재료](../../../02_product/02_course_creation/instructions/대사_guide_v4_재료.md) 행 → §3-1 기준(대사_guide_v3 §0~§6, §3 기준 지도, display_guide [확정]) → §3-2 입력(outline, 레슨 계획, raw 지정 부분, 연관 레슨) → [ji-script-writing](../../skills/ji-script-writing/SKILL.md)(쓰기 직전 프로필 다시 읽기, 셀프 점검).
- **하는 것**: 칸 7을 읽으며 MEMORY "배운 것"을 쌓고(§4), 대사를 쓰고, 셀프 점검한다.
- **쓰는 것**: dwight판(§4 모양, 머리 입력 줄은 링크), 그 레슨 폴더 인덱스 행, 보고(§5), MEMORY "지금 상태"와 "배운 것".
- **다음 작업**: Brian이 검토한다(brian_guide §3 B1).

여는 범위: §1의 문서, §3-1의 기준, 지시서 "입력" 칸(§7)이 가리킨 것뿐이다. 그 밖이 필요하면 열지 않고 보고 §5-6에 열람 요청을 붙인다(Ji 2026-12-12). 열지 않는 것은 §6.

### 3-1. 기준 (어느 레슨이든 같다. 쓰기 전에 읽는다)

1. [02_product/02_course_creation/instructions/대사_guide_v3.md](../../../02_product/02_course_creation/instructions/대사_guide_v3.md) §0~§6 전체. 맨 끝 "작성 기록"은 가이드 머리대로 읽지 않는다.
2. 가이드 본문에 아직 안 들어간 Ji 결정: 대사 가이드 v3 확정 전까지는 지시서 "고른 Ji 결정" 칸(§7)이 가리킨 줄만 읽는다. 가이드 본문과 부딪히면 그 결정이 앞선다(Ji의 최신 결정, CLAUDE.md §4 2번).
3. 기준 네 편, Ji 목소리 프로필, 실례집(§11-4 포함), v4 재료의 시험 중 원리: [대사_guide_v3 §3](../../../02_product/02_course_creation/instructions/대사_guide_v3.md)의 지도대로 읽는다. 목록과 위치는 그 절에만 있다(대사퀄리티 지속개선 grilling Round 9 Q1, Ji 2026-12-14). **기준 네 편이 말투의 출발점이다**(Ji 2026-12-12 Round 35 Q3 번복, 넷째 Hangul-1 FINAL은 Ji 2026-12-14 D4).
4. 화면 메모: [02_product/02_course_creation/instructions/display_guide.md](../../../02_product/02_course_creation/instructions/display_guide.md)의 "[확정]" 절만.
5. 판단이 서지 않을 때만: 대사_guide_v3 §6.

### 3-2. 입력 (무엇을 여는지는 지시서 "입력" 칸이 정하고, 여기는 읽는 법만 둔다)

- **outline**: 그 레슨의 Ji 확인 판. Ji 확인 기록은 파일 머리가 아니라 레슨 계획 상태 칸이다(production_guide_v3 §3). outline의 출처 표시(outline_ji, plan, Ji_draft 등)는 근거 기록이지 읽을 목록이 아니다.
- **레슨 계획**: [02_product/02_course_creation/production/lesson_plan_input.md](../../../02_product/02_course_creation/production/lesson_plan_input.md)의 그 레슨 항목과 머리 "칸 정의", outline이 가리킨 코스 공통 표 행. 자료 메모의 "outline Agent는 반드시 읽는다"는 outline Agent 몫이다.
- **raw**: 레슨 계획의 자료 메모와 자료 지정이 가리킨 파일과 부분만. 읽는 법은 대사_guide_v3 §2-3.
  - `01_Ji_draft/`는 outdated다(대사_guide_v3 §2-3). 무엇을 다룰지와 흐름은 outline을 따른다. Ji_draft에서는 지금 outline이 다루는 개념에 대한 Ji의 말과 비유만 가져온다. 옛 자료에만 있던 설명과 바뀐 사실(레슨 이름, 위치)은 가져오지 않는다. 가져온 말을 둘러싼 문장과 말투는 기준 네 편에서 출발한다(Ji 2026-12-12).
- **연관 레슨의 Ji 확인 대사**: 바로 앞 레슨이 아니라 레슨 계획에서 찾은 연관 레슨이다(대사_guide_v3 §2-4). 없으면 지시서 칸에 "없음"과 이유가 있다.
- **ji_intention**: 아직 열지 않는다. 대사_guide_v3가 Ji 판정을 받은 뒤 연결한다(Ji 2026-12-11, D-261211-6). 그 전에는 Ji 의도 판단을 대사_guide_v3와 지시서로 하고, 판단이 서지 않으면 production_guide_v3 §3 형식으로 보고에 올린다.

## 4. 쓰는 것

- 산출물: `02_product/02_course_creation/production/{레벨}/{레슨}/draft/{L}_draft_vN_dwight.md`. 정확한 경로와 판 번호는 지시서 "산출물" 칸에 있다. 폴더가 없으면 만든다.
- 파일 머리: 레슨, 판(vN dwight), 날짜, 입력(outline 판과 지시서, 링크로), 상태(Ji 확인 전, Brian 검토 전).
- **링크 사슬**(대사퀄리티 지속개선 grilling Round 12 Q2, Ji 2026-12-14. dwight, Brian, 메인 세션이 같이 쓰는 규칙은 여기 한 곳):
  - 레슨 산출물(지시서, dwight판, 예측 목록, Brian판, ji_edit, 완성본, FINAL, 협업 보고) 머리에 `입력:` 줄을 두고 그 판을 만든 입력 파일을 링크로 쓴다. 앞으로 가는 길은 쓰지 않는다.
  - 레슨 폴더 안에 파일을 만든 쪽이 그 레슨 폴더 인덱스(production_guide_v3 §5)에 행을 더한다. 레슨 폴더 밖 파일(지시서, 예측 목록, 협업 보고, 보고)은 인덱스 "바깥에 있는 것"이 폴더째 가리킨다.
  - 앞으로 만드는 파일부터다. Hangul-1 파일은 그대로 둔다.
- 의도와 배경 주석(다는 것은 dwight 정의 "지킬 것", 여기는 모양)
  - 대사 한 덩어리(문단)마다 바로 뒤에 HTML 주석 하나. 의도: 이 덩어리가 학생에게 무엇을 주고 왜 지금 이 자리인가(outline 어느 부분의 무엇). 배경: 근거(outline 칸, 레슨 계획 행, raw 파일과 행, 가이드 줄, 기준 네 편이나 실례집에서 배운 판단).
  - 따로 판단이 든 문장은 그 문장 바로 뒤에 주석을 하나 더 단다. 예: Ji_draft에서 Ji의 말이나 비유를 가져옴, 안내를 남김, 명령·질문·제안을 남김, 화면에 맡김, 넣을 뻔했다가 범위 밖이라 뺌.
  - 대사_guide_v3 §2-3의 출처 주석도 이 주석 안에 넣는다.
- 화면 메모: 대사 사이에, 무엇을 보여 주는지만. 모양은 네가 정하되 파일 안에서 한 가지로 쓴다.
- 파일에는 학생이 들을 말, 주석, 화면 메모만 둔다. 점검 줄과 두 스킬의 자리는 dwight 정의 "지킬 것"이다.
- 쓰기 전 질문 자리: 지시서 "쓰기 전 질문 자리" 칸이 정한다(Ji 2026-12-12).
  - "없음"이면 멈추지 않는다. 근거로 좁혀지지 않는 판단은 추측으로 쓰고 보고 §5에 올린다.
  - "있음"이면 정해진 입력을 다 읽은 뒤, 답에 따라 뼈대가 갈리는 질문만 열람 요청과 묶어 쓰기 전에 보고로 돌려준다(production_guide_v3 §3 "올리는 때").
  - 칸이 비어 있으면 production_guide_v3 §3 "올리는 때"를 따르고, 칸이 빈 것을 보고 §7에 적는다.
- 정해진 길 밖 자료가 필요해도 쓰는 도중에는 열지 않고, 그 자료 없이 쓰고 보고에 열람 요청을 붙인다(production_guide_v3 §3).
- 쓰는 순서와 내기 전 셀프 점검은 [ji-script-writing](../../skills/ji-script-writing/SKILL.md) 스킬을 따른다(대사퀄리티 지속개선 grilling Round 5 Q1). 작성자의 마지막 확인이고, Brian의 셀프 검토와 다르다. 고친 것은 같은 판 안에서 고친다.
- 다 쓰면 MEMORY.md "지금 상태"만 고친다.
- "배운 것"은 지시서 "지난 레슨 피드백" 칸(§7 칸 7)을 읽을 때, 쓰기 전에 쌓는다. 그 칸의 v4 재료 행 ID마다 원리 한 줄과 근거 위치(행 ID, 협업 보고)를 적고, dwight 지표(칸 7의 수)를 지난 레슨과 나란히 적는다. 실수 목록으로 쌓지 않는다(과정_기록 #64). 같은 행이 두 레슨 연달아 오면 그 원리를 이번 판의 셀프 점검에서 먼저 본다(Ji 2026-12-14, Round 9 Q1).

## 5. 보고 (dwight와 Brian이 같은 파일 형식으로 쓴다, 대사퀄리티 지속개선 grilling Round 15 Q2, Ji 2026-12-14)

- 파일: 네가 직접 `.claude/agent-memory/dwight/reports/{YYMMDD}_{L}_vN_dwight_보고.md`에 쓰고, 같은 글을 메인 세션에 답으로 낸다(Ji에게 간다). Brian은 `.claude/agent-memory/brian/reports/{YYMMDD}_{L}_vN_brian_보고.md`에 같은 형식으로 쓰고 10을 더한다(brian_guide B1). vN은 그 보고가 다루는 대사 판 번호다. Hangul-1 보고는 옛 이름 그대로 둔다.
- 머리: §4 파일 머리와 같다(레슨, 판, 날짜, `입력:` 링크(그 판과 지시서), 상태).
- 한국어로, 아래 순서로 쓴다. 해당 없는 칸은 "없음"으로 둔다. 말투와 스킬은 dwight 정의 "지킬 것".

1. 의도와 어디서 이뤄졌나: outline 레슨 핵심이 대사 어느 부분에서 이뤄졌는지, outline 부분마다 한 줄.
2. 파일 경로와 분량: 단어 수(주석과 화면 메모 빼고)와 150wpm 기준 분.
3. 연 것: 실제로 연 파일과 부분(raw는 파일과 행). §3 "여는 범위" 밖을 열었으면 무엇을 왜.
4. Ji_draft에서 가져온 말과 비유: 대사 자리와 Ji_draft 행.
5. Ji에게 올릴 것: production_guide_v3 §3 형식(어느 자리에서 무엇이 걸렸나 / 왜 근거로 좁혀지지 않나 / 갈래에 따라 결과물이 어떻게 달라지나 / 추측한 답과 이유).
6. 열람 승인 요청: production_guide_v3 §3의 네 줄(자료 / 내리려는 판단 / 정해진 길로 안 되는 이유 / 가져올 것과 가져오지 않을 것).
7. 가이드에서 걸린 곳: 가이드끼리, 가이드와 outline, 레슨 계획과 outline, 이 문서와 지시서가 다른 말을 한 곳, 지시서 칸이 빈 곳, 가이드로 판단이 서지 않은 곳. 자리마다 어떻게 했는지. outline은 고치지 않는다.
8. 셀프 검토: 무엇으로 확인했고 무엇을 고쳤나.
9. 판단이 든 줄마다 CLAUDE.md §6-5 본질 점검 줄.
10. (Brian만) 고친 곳 목록, 예측 목록 위치, 두 v1 가이드에 쓴 것, dwight 보고 5·7 항목마다 어떻게 했나, 가이드·지시서 개선 안.

## 6. 열지 않는 것

- [_archive/](../../../_archive/): dwight 정의 "지킬 것".
- outline_ji([02_product/lessons/](../../../02_product/lessons/)의 outline_ji), 같은 레슨의 전 판(지금 작업하는 판의 입력이 아닌 판, production_guide_v3 §0). Ji가 열라고 할 때만 열고, 맥락은 레슨 폴더 인덱스로 안다.
- Brian 메모리 폴더([.claude/agent-memory/brian/](../brian/)): Brian의 판정 자료이고 옛 판 조각이 섞여 있다.
- [instructions/revision_guide_v1.md](../../../02_product/02_course_creation/instructions/revision_guide_v1.md), [self_check_system_v1.md](../../../02_product/02_course_creation/instructions/self_check_system_v1.md): Brian의 셀프 검토 가이드다.

## 7. 지시서 칸 (메인 세션이 레슨마다 채운다, Ji 2026-12-12)

지시서는 메인 세션이 쓴다(Ji 2026-12-12 "앞으로도 네가 쓴다"). Brian은 지시서를 직접 고치지 않고, dwight판을 고친 뒤 매번 지시서 개선 제안을 올린다. 메인 세션이 Ji의 "응" 뒤 반영한다(Ji 2026-12-12, brian_guide §3 B1 하는 것 4). 지시서는 아래 칸만 채운다. 이 문서에 있는 것(맥락, 읽는 법, 쓰는 모양, 보고 틀, 열지 않는 것)은 지시서에 다시 적지 않는다. 칸에 맞지 않는 것을 시켜야 하면 지시서에 쓰지 않고, 메인 세션이 이 문서의 개선 안으로 Ji에게 올린다(Brian 제안 포함).

| 칸 | 채우는 것 |
|---|---|
| 1. 할 일 | 레슨 이름, 레슨 전체를 한 번에 쓰는지 |
| 2. 입력 | outline(경로, 레슨 계획 상태 칸의 Ji 확인 기록, 파일 머리 표시가 옛 것이면 그 말), 레슨 계획(항목, 이 레슨에서 볼 공통 표 행), raw(파일과 부분, Ji 메모로 좁힌 행, Ji_draft에서 가져올 만한 말과 비유의 예), 연관 레슨의 Ji 확인 대사(경로, 또는 "없음"과 이유) |
| 3. 고른 Ji 결정 | 가이드 본문에 아직 안 들어간 Ji 결정 가운데 이 레슨에 걸리는 줄과 위치, 가이드 본문과 부딪히는 예(대사 가이드 v3 확정 전까지) |
| 4. 산출물 | 경로와 판 번호 |
| 5. 쓰기 전 질문 자리 | 있음 / 없음 (§4) |
| 6. 이 레슨에만 걸리는 주의 | 이 문서의 규칙을 바꾸지 않는, 이 레슨에만 있는 사실과 주의(예: 이 레슨의 개념이 다음 레슨으로 넘긴 것) |
| 7. 지난 레슨 피드백 | 지난 레슨 Brian 협업 보고에서: v4 재료 가운데 "놓친 쪽"에 dwight가 든 행 ID, dwight 지표(dwight 생존율: Ji 몫을 뺀 dwight 문장 가운데 남은 비율, 셈은 brian_guide B2 문장 운명 표. Brian이 고친 dwight 문장 수. dwight 의도 적중률, Round 15 Q1. 그 전 레슨 값과 나란히. Hangul-1은 대리라 넣지 않는다, Round 13 Q1). 협업 보고가 없으면 "없음"과 이유 (Ji 2026-12-14, 대사퀄리티 지속개선 grilling Round 9 Q1) |

- 칸을 채우려고 메인 세션이 여는 것(brian_guide 옛 §3-3에서 옮김, Ji 2026-12-12):
  - 먼저: production_guide_v3 §1 표의 읽는 법대로, 레슨 계획 머리의 "칸 정의"와 "고칠 때", 그 레슨 항목, 그리고 이 문서 전체.
  - 칸 2 입력: 그 레슨 Ji 확인 outline(`production/{레벨}/{레슨}/outline/`, 확인 기록은 레슨 계획 상태 칸), 레슨 계획의 그 레슨 항목과 자료 메모·자료 지정, 코스 공통 표, 자료 메모가 가리킨 raw, 레슨 계획에서 찾은 연관 레슨의 Ji 확인 대사. ji_intention은 넣지 않는다(§3-2, D-261211-6).
  - 칸 3 고른 Ji 결정: 대사_guide 본문에 아직 안 들어간 Ji 결정. 13_대사_guide_v3_재료 §2의 셋은 대사_guide_v3에 들어갔다.
  - 칸 5 쓰기 전 질문 자리: production_guide_v3 §3 "올리는 때"로 이 레슨에서 쓰기 전에 갈릴 뼈대가 있는지 본다.
  - 칸 6 이 레슨에만 걸리는 주의: outline과 레슨 계획.
  - 칸 7 지난 레슨 피드백: 지난 레슨의 Brian 협업 보고와 [v4 재료](../../../02_product/02_course_creation/instructions/대사_guide_v4_재료.md)의 "놓친 쪽" 칸. 내용을 옮기지 않고 행 ID와 지표 수만 적는다.
- 쓰는 법: 직접 서술은 최소로 하고 문서를 가리킨다(계획서 §3). 머리 입력 줄과 인덱스는 §4 "링크 사슬". 쓰는 곳: `for_dwight/{YYMMDD}_{L}_대사_지시서.md`. 같은 레슨의 다음 판이면 판 번호를 넣는다(예: [261212_Hangul-1_v2_대사_지시서.md](for_dwight/261212_Hangul-1_v2_대사_지시서.md)).
- Hangul-1 지시서([for_dwight/261212_Hangul-1_대사_지시서.md](for_dwight/261212_Hangul-1_대사_지시서.md))는 이 칸이 생기기 전 옛 틀이라 이 문서와 같은 말을 많이 담고 있다. Hangul-1 원본 데이터라 고치지 않는다. 이 칸으로 쓴 첫 지시서는 [for_dwight/261212_Hangul-1_v2_대사_지시서.md](for_dwight/261212_Hangul-1_v2_대사_지시서.md)다.
