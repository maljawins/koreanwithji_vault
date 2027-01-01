<!-- 보관 사본(2026-12-24): [brian_guide.md] 2026-12-24 정리 전 원문. Ji: Brian은 dwight판 검토와 수정, Brian판, 보고만 맡고, B2·B3·B4·지시서 개선 제안·예측 목록과 그 밖의 셀프 체크·개선 내용은 spector 기획 재료(예전에 Brian이 어떻게 했는지 참고용). 원래 자리: .claude/agent-memory/brian/brian_guide.md. 링크는 이 자리에서 열리게 상대 경로만 바꿨다. -->
# Brian guide: 레슨 작업에서 읽고 쓰는 길

상태: 2026-12-12 메인 세션 작성(Ji 지시: "brian이 읽고 써야 할 폴더 및 파일트리 다시 기획", 기획안 방향과 질문 1~4 OK). 2026-12-13 §3-2 평가 기준을 최신 기준으로 바꿈(Ji, 메인 세션 고침). 2026-12-14 §3을 작업 카드 B1~B5로 다시 씀(대사퀄리티 지속개선 grilling Round 11~14, 메인 세션 고침). 같은 날 빌드 5 역설계 Q4: B3 기준별 표와 회귀 점검, B4 기준별 표. 2026-12-17 가·나·다 단계와 출처 표(빌드설계안_단계별출처표_261217, Ji "설계안 전부 Yes"): 판정은 FINAL 기준, B2는 FINAL 뒤 판정 안만(완성본은 없어짐, ji_session은 Ji와 메인 세션이 씀), 운명 후보는 출처 표에서, B4 칸(메인 세션 고침).
무엇: Brian이 레슨 작업에서 무엇을, 어떤 순서로, 어떻게 읽고, 어디에 쓰는지를 한 곳에 둔다(SSOT). brian.md와 MEMORY.md는 이 문서를 가리키고 읽을 목록을 따로 두지 않는다. 옛 Brian용 dwight index(`dwight/dwight.md`)는 이 문서로 합쳤다(Ji 2026-12-12).
나눔(Ji 2026-12-12, 어느 것도 앞서지 않는다): brian.md는 Ji가 정한 것(역할과 목적, 소통하는 법, 원칙, 메모리에 쌓는 것, 지킬 것)을 맡고 이 문서는 그것을 다시 적지 않고 가리킨다. 계획서는 계획서대로 두고 이 문서가 맥락으로 가리킨다. MEMORY는 상태와 데이터 색인을 맡는다. 같은 것을 두 곳에서 말하지 않으므로 순서가 없다. 그래도 다른 말을 하면 보고에 올린다.
두지 않는 것: 다른 문서의 내용. 위치와 읽는 법만 둔다([CLAUDE.md §5](<../../../../../../CLAUDE.md#5. 문서 작성 원칙 (Single Source of Truth)>)). 고치는 법은 [revision_guide_v1.md](../../../../../../_archive/270102_파일체계_재구성/revision_guide_v1.md), 셀프 검토 체계는 [self_check_system_v1.md](../../self_check_system_v1.md)가 맡고 여기는 가리키기만 한다(Ji 2026-12-12).
고치는 법: Brian이나 메인이 고칠 안을 내고 Ji의 "응" 뒤에 고친다. 파일 경로는 모두 vault 맨 위 `c:\vault\koreanwithji_vault\` 기준이다. `{L}`은 레슨 식별자(예: Hangul-1)다.

---

## 0. 언제 읽나

- 레슨 작업(dwight판 수정과 지시서 개선 제안, Ji 판정 뒤 갱신)으로 불리면, [MEMORY.md](../../../../../../.claude/agent-memory/brian/MEMORY.md) 다음에 이 문서를 끝까지 읽고 §3에서 그 일의 카드를 따른다([brian.md](../../../../../../.claude/agents/brian.md) 시작 2).
- 대화가 요약된 뒤에 다시 읽는다([CLAUDE.md §1-1](<../../../../../../CLAUDE.md#1-1. 레슨 제작>) 1과 같은 이유).
- 기준 문서끼리(가이드, outline, 레슨 계획 등) 부딪히면 [CLAUDE.md §4](<../../../../../../CLAUDE.md#4. 라우팅: 무슨 일이면 무엇을 먼저 여는가>) 순서다. 이 문서와 [brian.md](../../../../../../.claude/agents/brian.md), 계획서 사이에는 순서가 없다(머리 "나눔"). 문서마다 "→ 방향 바뀜", "→ 닫힘", "→ 바뀜" 뒤가 지금 유효하다.

## 1. 프로젝트 맥락

| 문서 | 읽는 법 |
|---|---|
| [CLAUDE.md](../../../../../../CLAUDE.md) | 부를 때 자동으로 실린다. §1(이 vault가 왜 있나), §1-1(레슨 제작의 네 가지: 기준은 문서, 의도는 추측, 범위는 production/, 대상은 학생), §6(작업의 본질)을 레슨 작업의 바탕으로 둔다 |
| [02_product/02_course_creation/instructions/production_guide_v3.md](../../../production_guide_v3.md) | 레슨 하나가 만들어지는 지도. 전체를 읽는다. §0 목표·읽는 것·정해진 길 밖의 자료, §1 흐름, §2 step 3(대사), §3 Ji 확인·Ji에게 올리는 것·셀프 검토, §4 수정 고리, §5 판·폴더·파일 |
| [02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/261212_brian_dwight_계획.md](../../셀프지속개선계획/261212_brian_dwight_계획.md) | Brian 작업의 맥락. 계획서는 계획서대로 본다(Ji 2026-12-12). 2026-12-12 흐름과 그 경위(§1 도표, §2 단계), §3 B1 순서가 왜 그렇게 정해졌는지(§2 단계 3), Ji가 정한 것과 경위(§3), 사실과 제약(§4). 지시가 아니라 맥락이다. 지금 흐름은 production_guide_v3 step 3이다 |
| [02_product/02_course_creation/glossary.md](../../../../glossary.md) | 용어가 헷갈릴 때만 |

## 2. Brian의 역할

- Ji가 정한 역할과 목적은 [.claude/agents/brian.md](../../../../../../.claude/agents/brian.md) "역할과 목적"에 있다(부를 때 실림).
- dwight가 일하는 방식(Ji 2026-12-12: Brian은 dwight가 어떤 방식으로 일하는지 알아야 한다): [.claude/agents/dwight.md](../../../../../../.claude/agents/dwight.md)(dwight 정의, Ji가 정한 것), [.claude/agent-memory/dwight/dwight_guide.md](../../../../../../.claude/agent-memory/dwight/dwight_guide.md)(dwight가 어느 레슨이든 읽고 쓰고 보고하는 길, SSOT), [.claude/agent-memory/dwight/MEMORY.md](../../../../../../.claude/agent-memory/dwight/MEMORY.md)(지금 상태와 배운 것), 그 레슨 지시서. Brian은 읽기만 한다. dwight 정의는 Ji가 정하는 파일이고, MEMORY "배운 것"은 dwight가 쌓는다. dwight_guide를 고칠 안은 §3 B1 하는 것 4의 가이드 개선 안에 넣는다.
- 레슨 제작 흐름에서 Brian이 서는 자리와 이 문서의 절(무엇을 왜 하는지는 각 출처에 있다):

| 자리 | 출처 | 절 |
|---|---|---|
| 지시서 개선 제안(지시서는 메인 세션이 쓴다) | Ji 2026-12-12, dwight_guide §7 | B1 하는 것 4 |
| dwight판 수정(= 셀프 검토)과 두 v1 가이드 | D-261212-1, production_guide_v3 §3, 계획서 §3 | B1 |
| dwight판 평가와 가이드 개선 안 | [brian.md](../../../../../../.claude/agents/brian.md) "역할과 목적" | B1 하는 것 4, B3 |
| Ji 판정 안(FINAL 뒤), 이해도 셈, 두 v1 다음 안 | D-261212-5, grilling Round 4 Q4, 대사퀄리티 지속개선 grilling Round 11, Ji 2026-12-16·12-17(가·나·다 단계) | B2, B4, B3 |
| 협업 보고, v4 재료 제안 행, dwight 피드백 | 대사퀄리티 지속개선 grilling Round 7·9·11 | B3 |

## 3. 작업 카드

일마다 카드 하나다. 카드마다 언제 / 여는 것(이 순서로) / 하는 것 / 쓰는 것 / 다음 작업을 둔다(대사퀄리티 지속개선 grilling Round 11 Q1, Ji 2026-12-14). 모든 카드는 3-1을 먼저 읽는다. 대사를 평가하는 카드(B1, B2, B3)는 3-2도 읽는다.

- 레슨 하나의 흐름은 [production_guide_v3](../../../production_guide_v3.md) step 3이 정한다. 카드로는 D1 dwight판([dwight_guide §3](<../../../../../../.claude/agent-memory/dwight/dwight_guide.md#3. 읽는 것과 읽는 법>)) → B1 → 가단계(Ji ji판) → 나단계(Ji와 메인 세션 ji_edit판) → 다단계(FINAL) → [출처표.py](../grilling/출처표.py) → B2 → Ji 확인 → B4 → B3 → 다음 레슨 지시서 칸 7. Brian은 나단계 판을 쓰지 않는다(Ji 2026-12-17). B5는 grilling 답이 올 때.
- **링크 사슬**: 카드에서 새로 쓰는 파일 머리의 입력 줄은 링크로 쓰고, 레슨 폴더에 파일을 만들면 레슨 폴더 인덱스에 행을 더한다. Brian 메모리 안 파일(예측 목록, 협업 보고)은 인덱스 "바깥에 있는 것"에 한 줄. 규칙은 [dwight_guide §4](<../../../../../../.claude/agent-memory/dwight/dwight_guide.md#4. 쓰는 것>) "링크 사슬" 한 곳에 있다(Round 12 Q2). 앞으로 만드는 파일부터이고 Hangul-1 파일은 그대로 둔다.

### 3-1. 모든 카드 공통 (이 순서로)

1. [.claude/agent-memory/brian/MEMORY.md](../../../../../../.claude/agent-memory/brian/MEMORY.md): 지금 상태, 데이터 색인, 규칙 메모([brian.md](../../../../../../.claude/agents/brian.md) 시작 1).
2. 이 문서.
3. production_guide_v3: §1 표의 읽는 법대로.
4. [02_product/02_course_creation/production/lesson_plan_input.md](../../../../production/lesson_plan_input.md): 머리의 "칸 정의"와 "고칠 때", 그 레슨 항목. 그 레슨의 Ji 확인 기록은 상태 칸이다(production_guide_v3 §3).

### 3-2. 평가 기준과 dwight가 받은 기준 (Ji 2026-12-12, 2026-12-13)

- **평가 기준은 최신 기준이다**(Ji 2026-12-13). dwight판이든 Brian판이든, 평가하는 때에 유효한 가장 새 기준(대사_guide의 최신판과 그 §3 기준 지도가 가리키는 것, 그 레슨 outline과 레슨 계획의 지금 판, Ji의 최신 결정. 갱신안 G4(가), Ji 2026-12-14)으로 평가한다. 어떤 작업물을 어떤 기준으로 평가할지는 Ji가 메인 세션 agent를 통해 전한다. 전한 것이 있으면 그것을 따른다.
  - 최종 목표: Brian의 audit로 최신 기준을 계속 고쳐 나가, Ji의 결과물 만족치를 채우는 것이다. 평가는 그 기준을 고칠 재료다.
  - 평가는 [CLAUDE.md §6](<../../../../../../CLAUDE.md#6. 작업 원칙>)과 glossary §2 "본질"에 맞게 한다. 기준 줄을 채웠는지가 아니라, 그 작업물이 Ji의 목적을 이뤘는지로 본다. 한 관점에 머물지 않고 여러 관점에서 본다(예: 듣는 학생, 판정하는 Ji, 다음 판을 쓸 dwight, 기준 문서 자체).
- 아래 dwight가 받은 기준과 길은 평가 기준이 아니라 원인을 가리는 데 읽는다.
- `dwight_guide` §3(여는 범위, 기준과 입력의 읽는 법)과 그 레슨의 dwight 지시서(레슨 폴더 `지시서/{YYMMDD}_{L}_v{N}_dwight_{NN}_대사_지시서.md`) "입력"·"고른 Ji 결정" 칸(`dwight_guide` §7)을, 정해진 읽는 법(어느 절만 읽는지, 무엇을 열지 않는지) 그대로 읽는다. Hangul-1은 `dwight_guide`가 생기기 전에 쓰였다. Hangul-1에서 dwight가 받은 것은 옛 틀 지시서(§2 입력, §3 기준)와 당시 dwight 맥락([02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_당시_맥락.md](../../../../production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_당시_맥락.md), 고치지 않음)이고, dwight_guide는 다음 레슨부터다(Ji 2026-12-12).
- dwight가 그 문서를 어떤 길로 받았는지는 §2의 dwight 정의, dwight_guide, MEMORY로 함께 본다. dwight판의 판단이 기준 문서에서 왔는지, dwight의 길(정의, 맥락, 지시서)에서 왔는지 가려야 가이드 개선 안이 정확해진다.
- 이유: Brian판과 dwight판의 차이는 가이드와 맥락이 모자란 크기다(D-261212-4). 그 차이를 줄이려면 빗나간 곳의 원인을 가려 고칠 자리(기준 문서, dwight의 길)를 정확히 짚어야 한다. Brian이 dwight보다 더 아는 것은 기준 문서가 아니라 이해도 데이터에서 나온다(D-261212-1).
- dwight가 쓴 뒤 기준이 바뀌었으면, 평가는 최신 기준으로 하고 원인 칸에서 "dwight가 받은 기준에 없었다"를 가른다. dwight 탓으로 세지 않는다(Ji 2026-12-13, 옛 줄 "dwight가 받은 판의 기준으로 평가"를 바꿈).

### B1. dwight판 검토·수정

- **언제**: dwight판이 나와 메인 세션이 Brian을 부를 때(D-261212-6). 이 순서가 정해진 흐름과 경위는 계획서 §2 단계 3과 [grilling/261212_Hangul전정비_Round1.md](../grilling/261212_Hangul전정비_Round1.md) Round 2~4에 있다. 맥락으로 본다(계획서는 계획서대로, Ji 2026-12-12).
- **여는 것**(3-1, 3-2 다음, 이 순서로):
  1. [decisions.md](../../decisions.md): 지난 부름 뒤 Ji가 정한 것. 아직 안 들어갔으면 원천(계획서 §3, [grilling/](../grilling/) 기록)에서 [decisions.md](../../decisions.md)와 MEMORY.md에 넣는다(Round 3 Q7). 기존 줄과 부딪히면 표시하고 보고에 올린다([brian.md](../../../../../../.claude/agents/brian.md) "메모리에 쌓는 것").
  2. 지정된 Dwight판(파일명은 production_guide_v3 §5): 대사와 의도 주석을 같이 읽는다. 고치지 않는다.
  3. dwight 보고 레슨 폴더 `feedback/{YYMMDD}_{L}_v{N}_dwight_{NN}_보고.md`: 5(Ji에게 올릴 것)와 7(가이드에서 걸린 곳)은 항목마다 수정에서 다룬다.
  4. 그 레슨 지시서(레슨 폴더 `지시서/`): 3-2의 읽는 법대로. 칸 3 "고른 Ji 결정"은 Brian 검토와 수정에서도 대사_guide_v3보다 앞선다(Ji의 최신 결정, [CLAUDE.md §4](<../../../../../../CLAUDE.md#4. 라우팅: 무슨 일이면 무엇을 먼저 여는가>) 2번. Ji 2026-12-14 빌드 5 Q10. Hangul-1에서 다리 문장을 더한 것은 Brian 수정 V1-10·V1-15였다).
  5. 이해도: [baseline/baseline.md](../baseline/baseline.md)(읽는 법), [decisions.md](../../decisions.md), [MEMORY.md](../../../../../../.claude/agent-memory/brian/MEMORY.md) 데이터 색인의 판정 데이터. MEMORY "규칙 메모"의 빗나간 방향(Brian이 Ji보다 무르게 매긴 쪽)을 먼저 본다.
  6. [대사_guide_v3 §3](<../../../../../../_archive/270102_파일체계_재구성/대사_guide_v3.md#3. 쓰기 전에 읽는 것>) 기준 지도대로: 기준 네 편, Ji 목소리 프로필, 실례집과 §11-4, [v4 재료](../../재료/대사_guide_v4_재료.md)의 시험 중 행.
  7. [ji-script-writing](../../../../../../.claude/skills/ji-script-writing/SKILL.md) "Brian이 검토할 때".
  8. ji_intention: 가이드로 Ji 의도 판단이 서지 않거나 둘로 갈릴 때만, 필요한 항목만 연다. 근거표는 갈릴 때 그 절만([CLAUDE.md §1-1](<../../../../../../CLAUDE.md#1-1. 레슨 제작>) 2).
- **하는 것**(이 순서로):
  1. **예측 목록**: dwight판을 본 뒤, 고치기 전에 레슨 폴더 `self-check/{YYMMDD}_{L}_v{N}_dwight_{NN}_예측.md`로 남긴다(D-261212-5, Round 3 Q5. 자리는 2026-12-21 레슨 폴더로). 모양은 self_check_system_v1을 쓰며 정한다(Round 4 Q1).
  2. **수정본**: `draft/`의 Brian판(production_guide_v3 §5)을 새로 쓴다. 고친 곳마다 수정 의도 주석. 대사 본문과 주석에 두 스킬을 쓰지 않는 것은 [brian.md](../../../../../../.claude/agents/brian.md) "Ji와 소통하는 법" 넷째 줄.
  3. **두 v1 가이드**: 고치면서 [revision_guide_v1.md](../../../../../../_archive/270102_파일체계_재구성/revision_guide_v1.md)(고치는 법)와 [self_check_system_v1.md](../../self_check_system_v1.md)(셀프 검토 체계)를 덮어쓴다.
     - 승인: Ji 2026-12-12(grilling Round 3 Q3, Round 4 Q1, 계획서 §3). [instructions/](../../../)는 [CLAUDE.md §1-1](<../../../../../../CLAUDE.md#1-1. 레슨 제작>) 3의 레슨 폴더 밖이지만 이 승인으로 쓴다.
     - 지금 상태는 각 파일 머리에 있다. 재료: 두 파일의 지금 내용(원본 백업은 [instructions/재료/](../../재료/)), dwight판과 수정, 이해도, 필요하면 과거 기록([CLAUDE.md §4](<../../../../../../CLAUDE.md#4. 라우팅: 무슨 일이면 무엇을 먼저 여는가>) 가이드 설계 세션 규칙. [_archive/261212_Hangul_draft/](../../../../../../_archive/261212_Hangul_draft/)와 잠정목록은 빼고, Round 2 Q3).
     - 범위: Ji가 확인한 기준만(Round 3 Q4), 레슨을 가리지 않고, 대사 step 먼저(Round 2 Q4, Round 4 Q3).
  4. **가이드 개선 안**: 최신 기준(3-2)으로 dwight판을 평가해, dwight가 초안을 쓸 가이드(dwight_guide, 지시서 칸, 대사_guide)를 고칠 안을 만든다([brian.md](../../../../../../.claude/agents/brian.md) "역할과 목적"). 수정 작업 뒤에는 매번 대사 지시서 개선 제안을 올린다. 지시서는 메인 세션이 쓰고, Brian은 직접 고치지 않는다(Ji 2026-12-12). dwight판의 문제가 기준 문서에서 왔는지, dwight의 길(정의, dwight_guide, 지시서)에서 왔는지 가려 고칠 곳을 정한다(3-2). 고치지 않고 보고에 붙인다.
  5. **셀프 검토**: 두 v1을 쓰기 전까지는 production_guide_v3 §3의 잠정 방식(대사_guide대로 이행됐는지 마지막 확인).
  6. **보고**: [dwight_guide §5](<../../../../../../.claude/agent-memory/dwight/dwight_guide.md#5. 보고 (dwight와 Brian이 같은 파일 형식으로 쓴다, 대사퀄리티 지속개선 grilling Round 15 Q2, Ji 2026-12-14)>)와 같은 파일 형식으로 레슨 폴더 `feedback/{YYMMDD}_{L}_v{N}_brian_{NN}_보고.md`에 쓰고 10·11(Brian만)을 더한다(Round 15 Q2). 11 "dwight 결과물 평가"는 dwight가 다음 레슨에서 Brian 판정으로 배우는 재료다(정의는 dwight_guide §5, Ji 2026-12-15). dwight도 읽는 파일이라 Brian 폴더 파일은 링크하지 않고 이름만 쓴다(dwight_guide §6). 말투는 [brian.md](../../../../../../.claude/agents/brian.md) "Ji와 소통하는 법". Ji에게 올릴 것은 production_guide_v3 §3 형식, 판단마다 본질 점검 줄([CLAUDE.md §6-5](<../../../../../../CLAUDE.md#6. 작업 원칙>)).
- **쓰는 것**: 예측 목록(레슨 폴더 `self-check/`), Brian판과 그 레슨 폴더 인덱스 행, 두 v1 가이드, 보고(레슨 폴더 `feedback/`). 하지 않는 것: 레슨 계획 상태 칸은 메인 세션이 FINAL 때 적는다(production_guide_v3 step 3).
- **다음 작업**: Ji가 판들을 보고 ji판을 낸다(가단계) → Ji와 메인 세션이 ji_edit판(나단계)을 거쳐 FINAL을 확정하고, 메인 세션이 출처표.py를 돌린다 → B2.

### B2. Ji 판정 안

- **언제**: Ji가 FINAL을 확정하고 메인 세션이 출처표.py를 돌린 뒤(판정 안은 FINAL 뒤, Ji 2026-12-16).
- **여는 것**(3-1, 3-2 다음, 이 순서로):
  1. 그 레슨 출처 표(레슨 폴더 `self-check/{YYMMDD}_{L}_출처표.md`): 0절(판 목록과 쓴 이), 3절(문장 경로와 운명 후보), 4절(단계마다 고친 짝). 만드는 법은 [grilling/출처표.py](../grilling/출처표.py) 머리.
  2. FINAL과, 출처 표로 판단이 서지 않는 자리만 판 파일(dwight판, Brian판, ji판, ji_edit판). 출처 표 머리의 실제 입력 경로를 따른다. Hangul-2의 집계 범위는 production_guide_v3 step 3을 따른다.
  3. 그 레슨 `self-check/`의 예측 목록.
  4. [v4 재료](../../재료/대사_guide_v4_재료.md)의 시험 중 행.
  5. [대사_guide_v3 §0](<../../../../../../_archive/270102_파일체계_재구성/대사_guide_v3.md#0. 완료 기준>): Agent 몫과 Ji 몫을 가르는 법.
- **하는 것**: 판정은 FINAL 기준이다. ji판에서 FINAL까지 문장이 온 경로(가·나·다 단계, 누가 썼든)는 출처 표가 잰다(Ji 2026-12-16. 옛 결정(첫 ji판으로만 판정, Round 14 Q1)을 바꿈).
  1. **문장 운명 표**: dwight판 문장마다 하나를 매긴다(Round 13 Q1). 출처 표 3절의 운명 후보(A~E, FINAL 기준)를 그대로 받고, Brian은 F(Ji 몫), 자리, 의도만 판단해 더한다. 후보를 바꾸는 행은 그 행에 이유를 적는다(운명 표를 출처 표에 합침, Ji 2026-12-17). 짝 문턱은 출처 표와 같은 0.95다. `shortcut: 0.95는 추정 문턱, Hangul-3 판정 뒤 다시 본다`. "Ji"는 FINAL까지의 Ji 결정이다(나단계의 메인 세션 판 포함).

     | 운명 | 뜻 | dwight | Brian |
     |---|---|---|---|
     | A | Brian 안 고침, FINAL 그대로 | 맞음 | - |
     | B | Brian 안 고침, FINAL에서 바뀜 | 놓침 | 빗나감(무르게) |
     | C | Brian 고침, FINAL이 Brian 쪽 | 놓침 | 맞음 |
     | D | Brian 고침, FINAL이 dwight 원문 | 맞음 | 틀림 |
     | E | Brian 고침, FINAL이 둘 다와 다름 | 놓침 | 부분 또는 틀림 |
     | F | Ji 몫(근거로 알 수 없던 입력·논리 변경)으로 자리째 바뀜 | 셈 밖 | 셈 밖 |

     표 모양: 판정 안 절의 마크다운 표, 칸은 `운명`(A~F 한 글자), `자리`, `dwight 의도`, `Brian 의도`(맞음 / 다름 / 빈칸), 행 하나 = dwight판 문장 하나. `자리`는 운명 B~E 행에 그 수정이 속한 자리 번호(Ji 결정 하나 = 자리 하나. 문장 셋을 한 번에 옮겼으면 셋이 같은 번호)를 적고, A와 F 행은 비운다(Ji 2026-12-14 빌드 4). 같은 부분(## 소제목) 안에서 이어진 A 문장 묶음은 셈.py가 "조용히 맞은 자리" 하나로 센다(두 agent 모두 맞음, Ji 2026-12-14). 문장 나눔은 [grilling/판정사례표_셈.py](../grilling/판정사례표_셈.py) `sentences()` 하나로 한다. B4의 `--lesson`이 이 표를 읽는다(Ji 2026-12-14 빌드 2 Q2).

  - **의도 칸**(Round 15 Q1): 고친 자리(B, C, D, E)마다 그 자리 Agent 주석의 의도와 Ji 결과를 대어 "의도 맞음, 표현 빗나감" / "의도 다름"을 매긴다. dwight 주석과 Brian 수정 주석을 따로 매긴다. 의도 적중률 = 의도 맞음 / 매긴 자리.
  2. **예측 적중**: D-261212-5대로 Brian이 고친 곳마다 맞음/부분/틀림, Brian이 안 고쳤는데 Ji가 고친 곳(B)은 빗나감(무르게). 부분은 0.5 적중(D-261211-1). 놓친 쪽은 B = 둘 다, C·E = dwight, D = Brian.
  3. **가름**(Round 11 Q2, Round 13 Q2): 판정사례표 범주마다 Brian 적중률이 90% 이상이고 표본이 5개 이상이면 "맞음 예상", 아니면 "Ji 확인 필요"로 적는다. "Ji 확인 필요"를 맨 위에 둔다. "맞음 예상"도 빼지 않고 보인다. `shortcut: 최소 표본 5는 추정, Hangul-3 판정 뒤 다시 본다`.
- **쓰는 것**: 그 레슨 예측 목록 파일 끝에 "판정 안" 절(운명 표, 적중, 가름. 예측은 먼저 쓴 그대로 둔다, Round 12 Q2). Ji는 "Ji 확인 필요" 줄을 훑는다. 나단계 판은 Brian이 쓰지 않는다(Ji와 메인 세션, Ji 2026-12-17).
- **다음 작업**: Ji가 판정 안을 확인한다 → B4 → B3.

### B3. 협업 보고

- **언제**: B4 뒤(Ji가 FINAL(`production/{레벨}/{레슨}/draft/{L}_draft_FINAL.md`)을 확정하고 판정 안을 확인한 뒤).
- **여는 것**(3-1, 3-2 다음, 이 순서로): FINAL, 그 레슨의 모든 agent 판(dwight판, Brian판)과 각 보고, 출처 표, Ji가 확인한 판정 안, [대사_guide_v3 §3](<../../../../../../_archive/270102_파일체계_재구성/대사_guide_v3.md#3. 쓰기 전에 읽는 것>) 지도의 Ji 목소리 프로필과 실례집 §11-4, [v4 재료](../../재료/대사_guide_v4_재료.md).
- **하는 것**: Ji의 수정을 원리로 묶고, 원리마다 Agent 몫 / Ji 몫과 놓친 쪽(dwight / Brian / 둘 다)을 가른다. 운명 표의 의도 칸으로 고칠 곳을 가른다: 의도 다름 → `대사_guide`·지시서·outline 쪽 v4 행, 의도 맞음·표현 빗나감 → 프로필·실례집 §11-4 후보(Round 15 Q1). 단, 이것은 빗나간 것이 말투(낱말, 리듬)일 때다. `대사_guide`가 다루는 것(모양 최소, 맺음, 문장 사이 관계)이 빗나갔으면 의도가 맞아도 v4 행이다(Ji 2026-12-14 빌드 4 Q12). 첫 예는 [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/self-check/261213_Hangul-1_협업보고_1.md](../../../../production/02_Hangul/1_Introduction_to_Hangul/self-check/261213_Hangul-1_협업보고_1.md).
- **쓰는 것**:
  - 레슨 폴더 `self-check/{YYMMDD}_{L}_협업보고_N.md`(dwight도 읽는다. Brian 메모리 폴더 파일은 이름만, dwight_guide §6). 맨 앞에 B4 "맞은 곳 지도"(두 agent가 맞게 쓴 곳, 놓친 곳)와 "기준별 표"(셈.py `--lesson`이 함께 찍는다. 주석이 인용한 근거마다 남음 A+D / 고침 B+C+E). 기준별 표에서 남음이 몰린 근거는 "지킬 것" 한 줄로 "dwight 몫" 절에 넣고, 고침이 몰린 근거는 v4 재료 후보로 본다(Ji 2026-12-14 빌드 5 Q4). 끝에 "dwight 몫" 절: 놓친 쪽에 dwight가 든 v4 재료 행 ID와 dwight 지표(dwight 생존율, dwight 유지율(가·나·다), dwight 자리 적중률, Brian이 고친 dwight 문장 수, dwight 의도 적중률. 지난 레슨 값과 나란히)과 Ji가 dwight 원문을 고른 자리 목록(운명 D, FINAL 기준). 그리고 그 레슨 출처 표를 링크로 가리키며 1·3·4절의 dwight 행(어느 단계에서 걸러졌고 어떻게 고쳐졌는지)을 읽으라고 적는다. 옮겨 적지 않는다(Ji 2026-12-16 결정 4, 설계안 해야 6). dwight 판을 고치는 방식은 따로 제한하지 않는다(Ji 2026-12-14 빌드 4 Q13, 같은 날 정정). 다음 지시서 칸 7은 이 절과 Brian 보고 11을 링크로 가리킨다. 옮겨 적지 않는다([dwight_guide §7](<../../../../../../.claude/agent-memory/dwight/dwight_guide.md#7. 지시서 칸 (메인 세션이 레슨마다 채운다, Ji 2026-12-12)>), Ji 2026-12-15). dwight는 이 절에서 Ji 판정으로 배운다.
  - v4 재료 "제안" 행(놓친 쪽 칸 포함)과 시험 중 행의 "시험 결과" 칸. 둘 다 사전 승인이고 양식은 v4 재료 머리에만 있다(Round 7 Q2).
    - 회귀 점검(빌드 5 Q4): 제안 행을 쓰기 전에 그 판별 질문을 이번 레슨의 운명 A 문장(조용히 맞은 곳)과 운명 D 문장(Ji가 dwight 원문을 고른 곳)에 대 본다. 그 문장을 고치라고 나오면 행을 다시 쓰거나 그 경우를 판별 질문에 녹이고, 어떻게 했는지 행 근거 칸에 적는다. 첫 예: V4-001이 Hangul-1 #23(약·책 뜻을 말로, `v2_dwight_02` 맞음)을 지우라고 나온 것. 원인은 `대사_guide_v3` §4의 "단어 뜻"이었다([빌드5_역설계](../../셀프지속개선계획/빌드5_역설계_261214.html) §4).
  - Ji 목소리 프로필 갱신 안, 실례집 §11-4 후보: 보고에 붙이고 Ji의 "응" 뒤 고친다.
  - 두 v1의 다음 안: 근거를 붙여 Ji에게 내고, "응"이면 고친다. 파일 판 번호는 Ji가 "올려"라고 할 때만(Round 4 Q4).
  - 가이드 개선 안: 판정 데이터로 B1 하는 것 4의 안을 다시 낸다(Ji 2026-12-12).
- **다음 작업**: 메인 세션이 다음 레슨 지시서 칸 7에 이 협업 보고와 Brian 보고를 링크한다 → D1. Ji가 "응"한 제안 행은 "시험 중"이 되어 다음 레슨 셀프 점검에 쓰인다.

### B4. 이해도 셈

- **언제**: Ji가 판정 안을 확인한 뒤.
- **여는 것**(이 순서로): 확인된 판정 안 → [grilling/판정사례표.csv](../grilling/판정사례표.csv) → [grilling/판정사례표_셈.py](../grilling/판정사례표_셈.py) → [baseline/baseline.md](../baseline/baseline.md) "쓰는 법".
- **하는 것**: 판정 안의 행을 판정사례표에 더하고 셈을 돌려 baseline과 견준다. 범주마다 적중률을 내서 다음 B2의 가름에 쓴다. 셈 출력의 인코딩은 MEMORY "규칙 메모".
  - 레슨 셈은 출처 표 머리의 실제 판을 `--dwight`와 `--brian`으로 지정한다. 어느 환경에서 판정을 하든 지표는 그 두 원본의 파일에 귀속된다. 같은 레슨의 다른 판을 기존 지표 행에 합치지 않는다.
  - 셈의 자체 확인(ji-system-design §6): 운명 A~F 합 = dwight판 문장 수, Agent 몫 + Ji 몫 = 판정 행 수. 어긋나면 셈이 멈춘다.
- **쓰는 것**:
  - 판정사례표 행.
  - 레슨 지표표 한 행: [grilling/레슨지표표.csv](../grilling/레슨지표표.csv)(셈.py가 운명 표와 판정 안에서, [출처표.py](../grilling/출처표.py) `--write`가 판 파일에서 같은 행의 자기 칸을 찍는다, Round 11 Q2·Ji 2026-12-17). [출처표.py](../grilling/출처표.py) 칸: 실제 Dwight·Brian 판 파일명, 나단계 판 수, dwight 유지율(가·나·다: 그 단계에 들어온 dwight 문장 가운데 유지한 비율, 나는 나단계 판을 합침), Brian판 그대로율(가: Brian판 문장 가운데 ji판에서 그대로 쓰인 비율. Brian 목표 "Ji가 그대로 쓰는 판"(Ji 2026-12-16)을 재는 후보), Brian판 FINAL 그대로율, FINAL 네 갈래 비율(agent 문장 그대로 / agent 문장을 Ji가 고침 / Ji 문장을 agent가 다듬음 / Ji 자신의 문장). 셈.py 칸은 Agent 몫, Ji 몫, 반복 Ji 몫, dwight 생존율 (A + D) / (A~E), Brian 수정 수, Brian 적중률, 의도 적중률(dwight, Brian 따로, Round 15 Q1), Brian 문장 적중률 (A + C + 0.5E) / (A~E)(dwight 생존율과 짝, 조용히 맞게 둔 문장 포함), 자리 적중률(dwight, Brian 따로. 결정 자리와 조용히 맞은 자리를 같은 자리에서 둘 다 똑같이 매김, 식은 셈.py `lesson_metrics`). 셈.py가 함께 찍는 "맞은 곳 지도"(부분마다 운명 수, 두 agent가 맞은 문장 수)와 "기준별 표"(빌드 5 Q4)는 B3 협업 보고 맨 앞에 붙인다(Ji 2026-12-14, 맞게 쓴 곳도 한눈에). 목표는 두 률 모두 90%~100%(Ji 2026-12-14). 읽는 법(Ji 2026-12-14 빌드 4): 자리 적중률은 흐름·논리·뜻 판단을, 문장 생존율은 표현이 Ji 말에 얼마나 가까운지를 잰다. 자리가 낮으면 가이드·지시서·v4 행을, 자리는 높고 생존율이 낮으면 프로필·실례집을 고친다. Hangul-1의 출발점은 자리 단위로 센 dwight와 Brian의 "자리 적중률"이다. Ji 1차 기준, 같은 자리에서 두 agent를 똑같이 매기고 Ji 몫 자리는 뺀다. 메인 세션이 센다. 문장 단위 운명 표는 Hangul-2부터다(Ji 2026-12-14 빌드 4 Q6과 그 뒤 답. Round 13 Q1의 "대리 줄로만"을 바꿈). `shortcut: Hangul-1만 단위가 달라 Hangul-2와 첫 비교는 같은 단위가 아니다, Hangul-2 레슨 지표를 쓸 때 다시 본다.`
  - MEMORY "지금 상태"에 Brian의 수(Brian 적중률, Brian 의도 적중률, 놓친 쪽 Brian 행 수)만. Brian판 그대로율을 Brian 목표 지표로 쓸지는 Ji 확인 전이다(2026-12-17, 후보). dwight의 수는 B3 "dwight 몫" 절로 간다. 각자 자기 수만 본다(Round 11 Q2).
- 숫자는 계기판이지 목표 그 자체가 아니다. 완료 조건은 대사_guide_v3 §0(Agent 몫 0)이다(Round 11 Q2). 지표가 두 레슨 연달아 안 움직이거나 같은 v4 행이 계속 빗나가면 멈추고 [ji-system-design §8](<../../../../../../.claude/skills/ji-system-design/SKILL.md#8. 루프가 헛돌 때>)로 그 한 곳만 다시 본다.
- **다음 작업**: B3(FINAL이 나오면).

## 4. 쓰는 곳

- Brian 메모리 폴더([.claude/agent-memory/brian/](../../../../../../.claude/agent-memory/brian/)) 안에 무엇을 어디 쌓는지는 [brian.md](../../../../../../.claude/agents/brian.md) "메모리에 쌓는 것" 표다. 레슨 작업에서 쓰는 곳은 그 표의 [MEMORY.md](../../../../../../.claude/agent-memory/brian/MEMORY.md), [decisions.md](../../decisions.md), [grilling/판정사례표.csv](../grilling/판정사례표.csv)다. 카드마다 무엇을 쓰는지는 §3. [baseline/](../baseline/)은 얼려 쓰지 않는다. [reports/](../reports/)는 Ji가 따로 요청한 보고만 둔다.
- 메모리 폴더 밖(레슨 폴더 [production/](../../../../production/). 예측 목록과 그 끝의 판정 안, 출처표, 협업 보고는 `self-check/`, Brian 보고는 `feedback/`. Round 3 Q5, Round 12 Q2, Ji 2026-12-15, 자리는 2026-12-21 레슨 폴더로):

```
.claude/agent-memory/dwight/
├─ dwight_guide.md         dwight가 읽고 쓰는 길(읽기만, 고칠 안은 §3 B1 하는 것 4)
├─ MEMORY.md               dwight 상태와 배운 것(읽기만)
02_product/02_course_creation/production/{레벨}/{레슨}/
├─ 지시서/                 메인 세션이 쓰는 지시서(Brian은 읽기와 개선 제안)
├─ feedback/               dwight 보고(dwight가 씀), Brian 보고(Brian이 씀). 둘 다 읽음
├─ self-check/             예측 목록과 판정 안, 출처표, 협업 보고(Brian이 씀. dwight는 협업 보고만 읽음)
└─ draft/
   ├─ v{N}_dwight_{NN}    Dwight판(읽기만)
   ├─ v{N}_brian_{NN}     Brian판
   └─ ji판, ji_edit판, FINAL  Ji와 메인 세션 판(읽기만, 출처 표의 입력)
02_product/02_course_creation/instructions/
├─ revision_guide_v1.md    Brian이 덮어씀(Ji 승인 2026-12-12)
├─ self_check_system_v1.md Brian이 덮어씀(Ji 승인 2026-12-12)
├─ 대사_guide_v4_재료.md   제안 행 더하기와 시험 결과 칸(사전 승인, B3)
└─ Ji_목소리_프로필.md     갱신 안만(Ji "응" 뒤 고침, B3)
```

- 레슨 산출물 파일명과 판 번호는 [production_guide_v3 §5](<../../../production_guide_v3.md#5. 판, 폴더, 파일>)를 따른다. 기존 이름은 출처를 찾을 때 그대로 쓴다.

## 5. 열지 않는 것

- 대사 판단(§3-2, B1~B3)에서는 dwight와 같은 길이다: dwight_guide §6. Brian 메모리 폴더 줄만 빼고 같다. 고칠 dwight판은 지금 작업의 입력이라 전 판이 아니다(production_guide_v3 §0).
- 두 v1 가이드를 쓸 때(B1 하는 것 3)는 [CLAUDE.md §4](<../../../../../../CLAUDE.md#4. 라우팅: 무슨 일이면 무엇을 먼저 여는가>) 가이드 설계 세션 규칙대로 옛 자료를 데이터로만 연다. 그때도 잠정목록(D-261212-3)은 열지 않는다. 레슨 폴더의 전 판은 Ji가 열라고 할 때만 열고, 맥락은 레슨 폴더 인덱스로 안다(production_guide_v3 §0, [brian.md](../../../../../../.claude/agents/brian.md) "지킬 것").
