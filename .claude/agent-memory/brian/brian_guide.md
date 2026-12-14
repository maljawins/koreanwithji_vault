# Brian guide: 레슨 작업에서 읽고 쓰는 길

상태: 2026-12-12 메인 세션 작성(Ji 지시: "brian이 읽고 써야 할 폴더 및 파일트리 다시 기획", 기획안 방향과 질문 1~4 OK). 2026-12-13 §3-2 평가 기준을 최신 기준으로 바꿈(Ji, 메인 세션 고침). 2026-12-14 §3을 작업 카드 B1~B5로 다시 씀(대사퀄리티 지속개선 grilling Round 11~14, 메인 세션 고침).
무엇: Brian이 레슨 작업에서 무엇을, 어떤 순서로, 어떻게 읽고, 어디에 쓰는지를 한 곳에 둔다(SSOT). brian.md와 MEMORY.md는 이 문서를 가리키고 읽을 목록을 따로 두지 않는다. 옛 Brian용 dwight index(`dwight/dwight.md`)는 이 문서로 합쳤다(Ji 2026-12-12).
나눔(Ji 2026-12-12, 어느 것도 앞서지 않는다): brian.md는 Ji가 정한 것(역할과 목적, 소통하는 법, 원칙, 메모리에 쌓는 것, 지킬 것)을 맡고 이 문서는 그것을 다시 적지 않고 가리킨다. 계획서는 계획서대로 두고 이 문서가 맥락으로 가리킨다. MEMORY는 상태와 데이터 색인을 맡는다. 같은 것을 두 곳에서 말하지 않으므로 순서가 없다. 그래도 다른 말을 하면 보고에 올린다.
두지 않는 것: 다른 문서의 내용. 위치와 읽는 법만 둔다(CLAUDE.md §5). 고치는 법은 [revision_guide_v1.md](../../../02_product/02_course_creation/instructions/revision_guide_v1.md), 셀프 검토 체계는 [self_check_system_v1.md](../../../02_product/02_course_creation/instructions/self_check_system_v1.md)가 맡고 여기는 가리키기만 한다(Ji 2026-12-12).
고치는 법: Brian이나 메인이 고칠 안을 내고 Ji의 "응" 뒤에 고친다. 파일 경로는 모두 vault 맨 위 `c:\vault\koreanwithji_vault\` 기준이다. `{L}`은 레슨 식별자(예: Hangul-1)다.

---

## 0. 언제 읽나

- 레슨 작업(dwight판 수정과 지시서 개선 제안, Ji 판정 뒤 갱신)으로 불리면, MEMORY.md 다음에 이 문서를 끝까지 읽고 §3에서 그 일의 카드를 따른다(brian.md 시작 2).
- 대화가 요약된 뒤에 다시 읽는다(CLAUDE.md §1-1 1과 같은 이유).
- 기준 문서끼리(가이드, outline, 레슨 계획 등) 부딪히면 CLAUDE.md §4 순서다. 이 문서와 brian.md, 계획서 사이에는 순서가 없다(머리 "나눔"). 문서마다 "→ 방향 바뀜", "→ 닫힘", "→ 바뀜" 뒤가 지금 유효하다.

## 1. 프로젝트 맥락

| 문서 | 읽는 법 |
|---|---|
| [CLAUDE.md](../../../CLAUDE.md) | 부를 때 자동으로 실린다. §1(이 vault가 왜 있나), §1-1(레슨 제작의 네 가지: 기준은 문서, 의도는 추측, 범위는 production/, 대상은 학생), §6(작업의 본질)을 레슨 작업의 바탕으로 둔다 |
| [02_product/02_course_creation/instructions/production_guide_v3.md](../../../02_product/02_course_creation/instructions/production_guide_v3.md) | 레슨 하나가 만들어지는 지도. 전체를 읽는다. §0 목표·읽는 것·정해진 길 밖의 자료, §1 흐름, §2 step 3(대사), §3 Ji 확인·Ji에게 올리는 것·셀프 검토, §4 수정 고리, §5 판·폴더·파일 |
| [02_product/셀프지속개선계획/261212_brian_dwight_계획.md](../../../02_product/셀프지속개선계획/261212_brian_dwight_계획.md) | Brian 작업의 맥락. 계획서는 계획서대로 본다(Ji 2026-12-12). 2026-12-12 흐름과 그 경위(§1 도표, §2 단계), §3 B1 순서가 왜 그렇게 정해졌는지(§2 단계 3), Ji가 정한 것과 경위(§3), 사실과 제약(§4). 지시가 아니라 맥락이다. 지금 흐름은 production_guide_v3 step 3이다 |
| [02_product/02_course_creation/glossary.md](../../../02_product/02_course_creation/glossary.md) | 용어가 헷갈릴 때만 |

## 2. Brian의 역할

- Ji가 정한 역할과 목적은 [.claude/agents/brian.md](../../agents/brian.md) "역할과 목적"에 있다(부를 때 실림).
- dwight가 일하는 방식(Ji 2026-12-12: Brian은 dwight가 어떤 방식으로 일하는지 알아야 한다): [.claude/agents/dwight.md](../../agents/dwight.md)(dwight 정의, Ji가 정한 것), [.claude/agent-memory/dwight/dwight_guide.md](../dwight/dwight_guide.md)(dwight가 어느 레슨이든 읽고 쓰고 보고하는 길, SSOT), [.claude/agent-memory/dwight/MEMORY.md](../dwight/MEMORY.md)(지금 상태와 배운 것), 그 레슨 지시서. Brian은 읽기만 한다. dwight 정의는 Ji가 정하는 파일이고, MEMORY "배운 것"은 dwight가 쌓는다. dwight_guide를 고칠 안은 §3 B1 하는 것 4의 가이드 개선 안에 넣는다.
- 레슨 제작 흐름에서 Brian이 서는 자리와 이 문서의 절(무엇을 왜 하는지는 각 출처에 있다):

| 자리 | 출처 | 절 |
|---|---|---|
| 지시서 개선 제안(지시서는 메인 세션이 쓴다) | Ji 2026-12-12, dwight_guide §7 | B1 하는 것 4 |
| dwight판 수정(= 셀프 검토)과 두 v1 가이드 | D-261212-1, production_guide_v3 §3, 계획서 §3 | B1 |
| dwight판 평가와 가이드 개선 안 | brian.md "역할과 목적" | B1 하는 것 4, B3 |
| Ji 판정 안과 완성본, 이해도 셈, 두 v1 다음 안 | D-261212-5, grilling Round 4 Q4, 대사퀄리티 지속개선 grilling Round 11 | B2, B4, B3 |
| 협업 보고, v4 재료 제안 행, dwight 피드백 | 대사퀄리티 지속개선 grilling Round 7·9·11 | B3 |
| grilling 기록 | grilling 스킬, Round 42 Q2 | B5 |

## 3. 작업 카드

일마다 카드 하나다. 카드마다 언제 / 여는 것(이 순서로) / 하는 것 / 쓰는 것 / 다음 작업을 둔다(대사퀄리티 지속개선 grilling Round 11 Q1, Ji 2026-12-14). 모든 카드는 3-1을 먼저 읽는다. 대사를 평가하는 카드(B1, B2, B3)는 3-2도 읽는다.

- 레슨 하나의 흐름은 [production_guide_v3](../../../02_product/02_course_creation/instructions/production_guide_v3.md) step 3이 정한다. 카드로는 D1 dwight판([dwight_guide](../dwight/dwight_guide.md) §3) → B1 → Ji ji_edit 한 번 → B2 → B4 → FINAL → B3 → 다음 레슨 지시서 칸 7. B5는 grilling 답이 올 때.
- **링크 사슬**: 카드에서 새로 쓰는 파일 머리의 입력 줄은 링크로 쓰고, 레슨 폴더에 파일을 만들면 레슨 폴더 인덱스에 행을 더한다. Brian 메모리 안 파일(예측 목록, 협업 보고)은 인덱스 "바깥에 있는 것"에 한 줄. 규칙은 [dwight_guide](../dwight/dwight_guide.md) §4 "링크 사슬" 한 곳에 있다(Round 12 Q2). 앞으로 만드는 파일부터이고 Hangul-1 파일은 그대로 둔다.

### 3-1. 모든 카드 공통 (이 순서로)

1. [.claude/agent-memory/brian/MEMORY.md](MEMORY.md): 지금 상태, 데이터 색인, 규칙 메모(brian.md 시작 1).
2. 이 문서.
3. production_guide_v3: §1 표의 읽는 법대로.
4. [02_product/02_course_creation/production/lesson_plan_input.md](../../../02_product/02_course_creation/production/lesson_plan_input.md): 머리의 "칸 정의"와 "고칠 때", 그 레슨 항목. 그 레슨의 Ji 확인 기록은 상태 칸이다(production_guide_v3 §3).

### 3-2. 평가 기준과 dwight가 받은 기준 (Ji 2026-12-12, 2026-12-13)

- **평가 기준은 최신 기준이다**(Ji 2026-12-13). dwight판이든 Brian판이든, 평가하는 때에 유효한 가장 새 기준(대사_guide의 최신판과 그 §3 기준 지도가 가리키는 것, 그 레슨 outline과 레슨 계획의 지금 판, Ji의 최신 결정. 갱신안 G4(가), Ji 2026-12-14)으로 평가한다. 어떤 작업물을 어떤 기준으로 평가할지는 Ji가 메인 세션 agent를 통해 전한다. 전한 것이 있으면 그것을 따른다.
  - 최종 목표: Brian의 audit로 최신 기준을 계속 고쳐 나가, Ji의 결과물 만족치를 채우는 것이다. 평가는 그 기준을 고칠 재료다.
  - 평가는 CLAUDE.md §6과 glossary §2 "본질"에 맞게 한다. 기준 줄을 채웠는지가 아니라, 그 작업물이 Ji의 목적을 이뤘는지로 본다. 한 관점에 머물지 않고 여러 관점에서 본다(예: 듣는 학생, 판정하는 Ji, 다음 판을 쓸 dwight, 기준 문서 자체).
- 아래 dwight가 받은 기준과 길은 평가 기준이 아니라 원인을 가리는 데 읽는다.
- dwight_guide §3(여는 범위, 기준과 입력의 읽는 법)과 그 레슨의 dwight 지시서(`.claude/agent-memory/dwight/for_dwight/{YYMMDD}_{L}_대사_지시서.md`) "입력"·"고른 Ji 결정" 칸(dwight_guide §7)을, 정해진 읽는 법(어느 절만 읽는지, 무엇을 열지 않는지) 그대로 읽는다. Hangul-1은 dwight_guide가 생기기 전에 쓰였다. Hangul-1에서 dwight가 받은 것은 옛 틀 지시서(§2 입력, §3 기준)와 당시 dwight 맥락([.claude/agent-memory/dwight/reports/261212_Hangul-1_당시_맥락.md](../dwight/reports/261212_Hangul-1_당시_맥락.md), 고치지 않음)이고, dwight_guide는 다음 레슨부터다(Ji 2026-12-12).
- dwight가 그 문서를 어떤 길로 받았는지는 §2의 dwight 정의, dwight_guide, MEMORY로 함께 본다. dwight판의 판단이 기준 문서에서 왔는지, dwight의 길(정의, 맥락, 지시서)에서 왔는지 가려야 가이드 개선 안이 정확해진다.
- 이유: Brian판과 dwight판의 차이는 가이드와 맥락이 모자란 크기다(D-261212-4). 그 차이를 줄이려면 빗나간 곳의 원인을 가려 고칠 자리(기준 문서, dwight의 길)를 정확히 짚어야 한다. Brian이 dwight보다 더 아는 것은 기준 문서가 아니라 이해도 데이터에서 나온다(D-261212-1).
- dwight가 쓴 뒤 기준이 바뀌었으면, 평가는 최신 기준으로 하고 원인 칸에서 "dwight가 받은 기준에 없었다"를 가른다. dwight 탓으로 세지 않는다(Ji 2026-12-13, 옛 줄 "dwight가 받은 판의 기준으로 평가"를 바꿈).

### B1. dwight판 검토·수정

- **언제**: dwight판이 나와 메인 세션이 Brian을 부를 때(D-261212-6). 이 순서가 정해진 흐름과 경위는 계획서 §2 단계 3과 [grilling/261212_Hangul전정비_Round1.md](grilling/261212_Hangul전정비_Round1.md) Round 2~4에 있다. 맥락으로 본다(계획서는 계획서대로, Ji 2026-12-12).
- **여는 것**(3-1, 3-2 다음, 이 순서로):
  1. [decisions.md](decisions.md): 지난 부름 뒤 Ji가 정한 것. 아직 안 들어갔으면 원천(계획서 §3, [grilling/](grilling/) 기록)에서 decisions.md와 MEMORY.md에 넣는다(Round 3 Q7). 기존 줄과 부딪히면 표시하고 보고에 올린다(brian.md "메모리에 쌓는 것").
  2. dwight판 `production/{레벨}/{레슨}/draft/{L}_draft_vN_dwight.md`: 대사와 의도 주석을 같이 읽는다. 고치지 않는다.
  3. dwight 보고 `.claude/agent-memory/dwight/reports/{YYMMDD}_{L}_vN_dwight_보고.md`(Hangul-1은 `{YYMMDD}_{L}_보고.md`): 5(Ji에게 올릴 것)와 7(가이드에서 걸린 곳)은 항목마다 수정에서 다룬다.
  4. 그 레슨 지시서([for_dwight/](../dwight/for_dwight/)): 3-2의 읽는 법대로.
  5. 이해도: [baseline/baseline.md](baseline/baseline.md)(읽는 법), [decisions.md](decisions.md), MEMORY.md 데이터 색인의 판정 데이터. MEMORY "규칙 메모"의 빗나간 방향(Brian이 Ji보다 무르게 매긴 쪽)을 먼저 본다.
  6. [대사_guide_v3](../../../02_product/02_course_creation/instructions/대사_guide_v3.md) §3 기준 지도대로: 기준 네 편, Ji 목소리 프로필, 실례집과 §11-4, [v4 재료](../../../02_product/02_course_creation/instructions/대사_guide_v4_재료.md)의 시험 중 행.
  7. [ji-script-writing](../../skills/ji-script-writing/SKILL.md) "Brian이 검토할 때".
  8. ji_intention: 가이드로 Ji 의도 판단이 서지 않거나 둘로 갈릴 때만, 필요한 항목만 연다. 근거표는 갈릴 때 그 절만(CLAUDE.md §1-1 2).
- **하는 것**(이 순서로):
  1. **예측 목록**: dwight판을 본 뒤, 고치기 전에 `revisions/{L}/`에 남긴다(D-261212-5, Round 3 Q5). 모양은 self_check_system_v1을 쓰며 정한다(Round 4 Q1).
  2. **수정본**: `production/{레벨}/{레슨}/draft/{L}_draft_vN_brian.md`를 새로 쓴다. 고친 곳마다 수정 의도 주석. 대사 본문과 주석에 두 스킬을 쓰지 않는 것은 brian.md "Ji와 소통하는 법" 넷째 줄.
  3. **두 v1 가이드**: 고치면서 [02_product/02_course_creation/instructions/revision_guide_v1.md](../../../02_product/02_course_creation/instructions/revision_guide_v1.md)(고치는 법)와 [self_check_system_v1.md](../../../02_product/02_course_creation/instructions/self_check_system_v1.md)(셀프 검토 체계)를 덮어쓴다.
     - 승인: Ji 2026-12-12(grilling Round 3 Q3, Round 4 Q1, 계획서 §3). [instructions/](../../../02_product/02_course_creation/instructions/)는 CLAUDE.md §1-1 3의 레슨 폴더 밖이지만 이 승인으로 쓴다.
     - 지금 상태는 각 파일 머리에 있다. 재료: 두 파일의 지금 내용(원본 백업은 [instructions/재료/](../../../02_product/02_course_creation/instructions/재료/)), dwight판과 수정, 이해도, 필요하면 과거 기록(CLAUDE.md §4 가이드 설계 세션 규칙. [_archive/261212_Hangul_draft/](../../../_archive/261212_Hangul_draft/)와 잠정목록은 빼고, Round 2 Q3).
     - 범위: Ji가 확인한 기준만(Round 3 Q4), 레슨을 가리지 않고, 대사 step 먼저(Round 2 Q4, Round 4 Q3).
  4. **가이드 개선 안**: 최신 기준(3-2)으로 dwight판을 평가해, dwight가 초안을 쓸 가이드(dwight_guide, 지시서 칸, 대사_guide)를 고칠 안을 만든다(brian.md "역할과 목적"). 수정 작업 뒤에는 매번 대사 지시서 개선 제안을 올린다. 지시서는 메인 세션이 쓰고, Brian은 직접 고치지 않는다(Ji 2026-12-12). dwight판의 문제가 기준 문서에서 왔는지, dwight의 길(정의, dwight_guide, 지시서)에서 왔는지 가려 고칠 곳을 정한다(3-2). 고치지 않고 보고에 붙인다.
  5. **셀프 검토**: 두 v1을 쓰기 전까지는 production_guide_v3 §3의 잠정 방식(대사_guide대로 이행됐는지 마지막 확인).
  6. **보고**: [dwight_guide](../dwight/dwight_guide.md) §5와 같은 파일 형식으로 `reports/{YYMMDD}_{L}_vN_brian_보고.md`에 쓰고 10(Brian만)을 더한다(Round 15 Q2). 말투는 brian.md "Ji와 소통하는 법". Ji에게 올릴 것은 production_guide_v3 §3 형식, 판단마다 본질 점검 줄(CLAUDE.md §6-5).
- **쓰는 것**: [revisions/](revisions/)`{L}/` 예측 목록, Brian판과 그 레슨 폴더 인덱스 행, 두 v1 가이드, 보고 `reports/{YYMMDD}_{L}_vN_brian_보고.md`. 하지 않는 것: 레슨 계획 상태 칸은 메인 세션이 FINAL 때 적는다(production_guide_v3 step 3).
- **다음 작업**: Ji가 판들을 보고 ji_edit을 한 번 낸다 → B2.

### B2. Ji 판정 안과 완성본

- **언제**: Ji가 ji_edit을 한 번 낸 뒤(`production/{레벨}/{레슨}/draft/{L}_draft_vN_ji_edit.md`, 메인 세션이 Brian판을 복사해 만든 사본. production_guide_v3 step 3).
- **여는 것**(3-1, 3-2 다음, 이 순서로):
  1. ji_edit과 그 바탕 Brian판의 차이, 그리고 Brian판의 바탕 dwight판.
  2. 그 레슨 [revisions/](revisions/)`{L}/`의 예측 목록.
  3. [v4 재료](../../../02_product/02_course_creation/instructions/대사_guide_v4_재료.md)의 시험 중 행.
  4. [대사_guide_v3](../../../02_product/02_course_creation/instructions/대사_guide_v3.md) §0: Agent 몫과 Ji 몫을 가르는 법.
  5. 완성본을 쓸 때: [revision_guide_v1](../../../02_product/02_course_creation/instructions/revision_guide_v1.md) §1(Ji 한국어 메모를 다루는 법).
- **하는 것**: 판정은 첫 ji_edit(Ji 손 그대로)로만 한다. 완성본 뒤 Ji가 더 고친 것은 판정에 넣지 않고 회차만 센다(Round 14 Q1).
  1. **문장 운명 표**: dwight판 문장마다 하나를 매긴다(Round 13 Q1). 짝짓기는 Python 표준 difflib로, 유사도 0.9 이상이면 같은 문장이다. `shortcut: 0.9는 추정 문턱, Hangul-3 판정 뒤 다시 본다`.

     | 운명 | 뜻 | dwight | Brian |
     |---|---|---|---|
     | A | Brian 안 고침, Ji 안 고침 | 맞음 | - |
     | B | Brian 안 고침, Ji 고침 | 놓침 | 빗나감(무르게) |
     | C | Brian 고침, Ji가 받음 | 놓침 | 맞음 |
     | D | Brian 고침, Ji가 dwight 원문으로 되돌림 | 맞음 | 틀림 |
     | E | Brian 고침, Ji가 또 고침 | 놓침 | 부분 또는 틀림 |
     | F | Ji 몫(근거로 알 수 없던 입력·논리 변경)으로 자리째 바뀜 | 셈 밖 | 셈 밖 |

  - **의도 칸**(Round 15 Q1): 고친 자리(B, C, D, E)마다 그 자리 Agent 주석의 의도와 Ji 결과를 대어 "의도 맞음, 표현 빗나감" / "의도 다름"을 매긴다. dwight 주석과 Brian 수정 주석을 따로 매긴다. 의도 적중률 = 의도 맞음 / 매긴 자리.
  2. **예측 적중**: D-261212-5대로 Brian이 고친 곳마다 맞음/부분/틀림, Brian이 안 고쳤는데 Ji가 고친 곳(B)은 빗나감(무르게). 부분은 0.5 적중(D-261211-1). 놓친 쪽은 B = 둘 다, C·E = dwight, D = Brian.
  3. **가름**(Round 11 Q2, Round 13 Q2): 판정사례표 범주마다 Brian 적중률이 90% 이상이고 표본이 5개 이상이면 "맞음 예상", 아니면 "Ji 확인 필요"로 적는다. "Ji 확인 필요"를 맨 위에 둔다. "맞음 예상"도 빼지 않고 보인다. `shortcut: 최소 표본 5는 추정, Hangul-3 판정 뒤 다시 본다`.
  4. **완성본**: Ji의 한국어 메모와 손질을 영어로 살려 `{L}_draft_vN_ji_edit_완성.md`를 쓴다.
- **쓰는 것**: 그 레슨 예측 목록 파일 끝에 "판정 안" 절(운명 표, 적중, 가름. 예측은 먼저 쓴 그대로 둔다, Round 12 Q2), 완성본과 레슨 폴더 인덱스 행. Ji는 "Ji 확인 필요" 줄을 훑는다.
- **다음 작업**: Ji가 판정 안을 확인한다 → B4. Ji가 완성본을 "확정"하면 메인 세션이 FINAL로 저장한다 → B3.

### B3. 협업 보고

- **언제**: Ji가 FINAL(`production/{레벨}/{레슨}/draft/{L}_draft_FINAL.md`)을 확정한 뒤.
- **여는 것**(3-1, 3-2 다음, 이 순서로): FINAL, 그 레슨의 모든 agent 판(dwight판, Brian판)과 각 보고, Ji가 확인한 판정 안, [대사_guide_v3](../../../02_product/02_course_creation/instructions/대사_guide_v3.md) §3 지도의 Ji 목소리 프로필과 실례집 §11-4, [v4 재료](../../../02_product/02_course_creation/instructions/대사_guide_v4_재료.md).
- **하는 것**: Ji의 수정을 원리로 묶고, 원리마다 Agent 몫 / Ji 몫과 놓친 쪽(dwight / Brian / 둘 다)을 가른다. 운명 표의 의도 칸으로 고칠 곳을 가른다: 의도 다름 → 대사_guide·지시서·outline 쪽 v4 행, 의도 맞음·표현 빗나감 → 프로필·실례집 §11-4 후보(Round 15 Q1). 첫 예는 [reports/261213_Hangul-1_협업보고_1.md](reports/261213_Hangul-1_협업보고_1.md).
- **쓰는 것**:
  - `reports/{YYMMDD}_{L}_협업보고_N.md`. 끝에 "dwight 몫" 절: 놓친 쪽에 dwight가 든 v4 재료 행 ID와 dwight 지표(dwight 생존율, Brian이 고친 dwight 문장 수, dwight 의도 적중률. 지난 레슨 값과 나란히). 메인 세션이 이 절만 다음 지시서 칸 7로 옮긴다([dwight_guide](../dwight/dwight_guide.md) §7).
  - v4 재료 "제안" 행(놓친 쪽 칸 포함)과 시험 중 행의 "시험 결과" 칸. 둘 다 사전 승인이고 양식은 v4 재료 머리에만 있다(Round 7 Q2).
  - Ji 목소리 프로필 갱신 안, 실례집 §11-4 후보: 보고에 붙이고 Ji의 "응" 뒤 고친다.
  - 두 v1의 다음 안: 근거를 붙여 Ji에게 내고, "응"이면 고친다. 파일 판 번호는 Ji가 "올려"라고 할 때만(Round 4 Q4).
  - 가이드 개선 안: 판정 데이터로 B1 하는 것 4의 안을 다시 낸다(Ji 2026-12-12).
- **다음 작업**: 메인 세션이 "dwight 몫" 절로 다음 레슨 지시서 칸 7을 채운다 → D1. Ji가 "응"한 제안 행은 "시험 중"이 되어 다음 레슨 셀프 점검에 쓰인다.

### B4. 이해도 셈

- **언제**: Ji가 판정 안을 확인한 뒤.
- **여는 것**(이 순서로): 확인된 판정 안 → [grilling/판정사례표.csv](grilling/판정사례표.csv) → [grilling/판정사례표_셈.py](grilling/판정사례표_셈.py) → [baseline/baseline.md](baseline/baseline.md) "쓰는 법".
- **하는 것**: 판정 안의 행을 판정사례표에 더하고 셈을 돌려 baseline과 견준다. 범주마다 적중률을 내서 다음 B2의 가름에 쓴다. 셈 출력의 인코딩은 MEMORY "규칙 메모".
  - 셈의 자체 확인(ji-system-design §6): 운명 A~F 합 = dwight판 문장 수, Agent 몫 + Ji 몫 = 판정 행 수. 어긋나면 셈이 멈춘다.
- **쓰는 것**:
  - 판정사례표 행.
  - 레슨 지표표 한 행: `grilling/레슨지표표.csv`(셈.py가 운명 표와 판정 안에서 찍는다, Round 11 Q2). 칸은 레슨, Ji 수정 회차, Agent 몫, Ji 몫, 반복 Ji 몫, dwight 생존율 (A + D) / (A~E), Brian 수정 수, Brian 적중률, 의도 적중률(dwight, Brian 따로, Round 15 Q1). 목표는 두 률 모두 90%~100%(Ji 2026-12-14). Hangul-1은 같은 식으로 셀 수 없어 "대리" 줄로만 두고, 추세의 첫 점은 Hangul-2다(Round 13 Q1).
  - MEMORY "지금 상태"에 Brian의 수(Brian 적중률, Brian 의도 적중률, 놓친 쪽 Brian 행 수)만. dwight의 수는 B3 "dwight 몫" 절로 간다. 각자 자기 수만 본다(Round 11 Q2).
- 숫자는 계기판이지 목표 그 자체가 아니다. 완료 조건은 대사_guide_v3 §0(Agent 몫 0)이다(Round 11 Q2). 지표가 두 레슨 연달아 안 움직이거나 같은 v4 행이 계속 빗나가면 멈추고 [ji-system-design](../../skills/ji-system-design/SKILL.md) §8로 그 한 곳만 다시 본다.
- **다음 작업**: B3(FINAL이 나오면).

### B5. grilling 기록

- **언제**: 메인 세션이 grilling의 Ji 답을 전할 때(grilling 스킬, Ji 2026-12-10 Round 42 Q2).
- **여는 것**: 메인 세션이 전한 Ji 답, 그 grilling의 기록 파일([grilling/](grilling/)), [decisions.md](decisions.md).
- **하는 것**: 질문마다 의도, 추천과 이유, Ji 답, 받아들임 / 바뀜 / 틀림을 적는다. Ji가 정한 것은 공통 원인 하나와 판별 질문 하나로 쓴다(brian.md "일하는 원칙").
- **쓰는 것**: 그 grilling 기록 파일, [decisions.md](decisions.md)(결정마다 근거 원문 위치).
- **다음 작업**: 정한 것이 가이드나 이 카드를 바꾸면 고칠 안을 보고에 올린다. Ji의 "응" 뒤 메인 세션이 고친다.

## 4. 쓰는 곳

- Brian 메모리 폴더([.claude/agent-memory/brian/](./)) 안에 무엇을 어디 쌓는지는 brian.md "메모리에 쌓는 것" 표다. 레슨 작업에서 쓰는 곳은 그 표의 [MEMORY.md](MEMORY.md), [decisions.md](decisions.md), [revisions/](revisions/)(레슨마다 `revisions/{L}/`에 예측 목록, 그 파일 끝에 판정 안. Round 3 Q5, Round 12 Q2), [reports/](reports/)(협업 보고), [grilling/판정사례표.csv](grilling/판정사례표.csv)다. 카드마다 무엇을 쓰는지는 §3. [baseline/](baseline/)은 얼려 쓰지 않는다.
- 메모리 폴더 밖:

```
.claude/agent-memory/dwight/
├─ dwight_guide.md         dwight가 읽고 쓰는 길(읽기만, 고칠 안은 §3 B1 하는 것 4)
├─ MEMORY.md               dwight 상태와 배운 것(읽기만)
├─ for_dwight/             메인 세션이 쓰는 지시서(Brian은 읽기와 개선 제안)
└─ reports/                dwight 보고 원문(dwight가 씀, Brian은 읽기만)
02_product/02_course_creation/production/{레벨}/{레슨}/draft/
├─ {L}_draft_vN_dwight.md  dwight판(읽기만)
└─ {L}_draft_vN_brian.md   Brian판
02_product/02_course_creation/instructions/
├─ revision_guide_v1.md    Brian이 덮어씀(Ji 승인 2026-12-12)
├─ self_check_system_v1.md Brian이 덮어씀(Ji 승인 2026-12-12)
├─ 대사_guide_v4_재료.md   제안 행 더하기와 시험 결과 칸(사전 승인, B3)
└─ Ji_목소리_프로필.md     갱신 안만(Ji "응" 뒤 고침, B3)
```

- 파일 이름 `_dwight`, `_brian`은 Ji 결정이다(계획서 §3). production_guide_v3 §5의 `{L}_draft_vN.md` 규칙보다 앞선다.

## 5. 열지 않는 것

- 대사 판단(§3-2, B1~B3)에서는 dwight와 같은 길이다: dwight_guide §6. Brian 메모리 폴더 줄만 빼고 같다. 고칠 dwight판은 지금 작업의 입력이라 전 판이 아니다(production_guide_v3 §0).
- 두 v1 가이드를 쓸 때(B1 하는 것 3)는 CLAUDE.md §4 가이드 설계 세션 규칙대로 옛 자료를 데이터로만 연다. 그때도 잠정목록(D-261212-3)은 열지 않는다. 레슨 폴더의 전 판은 Ji가 열라고 할 때만 열고, 맥락은 레슨 폴더 인덱스로 안다(production_guide_v3 §0, brian.md "지킬 것").
