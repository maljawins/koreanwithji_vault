# Brian guide: 레슨 작업에서 읽고 쓰는 길

**지금은 쓰지 않음**(Ji 2026-12-30). 지금 대사 v1은 지시서를 받은 새 agent가 쓰고, Ji의 수정은 메인 세션이 반영한다([production_guide_v3.md §2](<../../../02_product/02_course_creation/instructions/production_guide_v3.md#2. step>)). 아래는 쓰던 때의 기록이다.

상태: 2026-12-12 메인 세션 작성(Ji 지시: "brian이 읽고 써야 할 폴더 및 파일트리 다시 기획", 기획안 방향과 질문 1~4 OK). 2026-12-13 §3-2 평가 기준을 최신 기준으로 바꿈(Ji, 메인 세션 고침). 2026-12-14 §3을 작업 카드로 다시 씀(대사퀄리티 지속개선 grilling Round 11~14, 메인 세션 고침). 2026-12-24 Brian의 일을 dwight판 검토와 수정, Brian판, 보고로 좁힘(Ji, 메인 세션 고침). 카드는 B1 하나다.
무엇: Brian이 레슨 작업에서 무엇을, 어떤 순서로, 어떻게 읽고, 어디에 쓰는지를 한 곳에 둔다(SSOT). brian.md와 MEMORY.md는 이 문서를 가리키고 읽을 목록을 따로 두지 않는다.
나눔(Ji 2026-12-12, 어느 것도 앞서지 않는다): brian.md는 Ji가 정한 것(역할, 소통하는 법, 원칙, 메모리에 쌓는 것, 지킬 것)을 맡고 이 문서는 그것을 다시 적지 않고 가리킨다. MEMORY는 상태를 맡는다. 같은 것을 두 곳에서 말하지 않으므로 순서가 없다. 그래도 다른 말을 하면 보고에 올린다.
두지 않는 것: 다른 문서의 내용. 위치와 읽는 법만 둔다([CLAUDE.md §5](<../../../CLAUDE.md#5. 문서 작성 원칙 (Single Source of Truth)>)). 고치는 법은 [revision_guide_v1.md](../../../_archive/270102_파일체계_재구성/revision_guide_v1.md)가 맡고 여기는 가리키기만 한다(Ji 2026-12-12).
고치는 법: 메인 세션이 고칠 안을 내고 Ji의 "응" 뒤에 고친다. 파일 경로는 모두 vault 맨 위 `c:\vault\koreanwithji_vault\` 기준이다. `{L}`은 레슨 식별자(예: Hangul-1)다.

---

## 0. 언제 읽나

- 레슨 작업(dwight판 검토와 수정, Brian판, 보고)으로 불리면, [MEMORY.md](MEMORY.md) 다음에 이 문서를 끝까지 읽고 §3 B1을 따른다([brian.md](../../agents/brian.md) 시작 2).
- 대화가 요약된 뒤에 다시 읽는다([CLAUDE.md §1-1](<../../../CLAUDE.md#1-1. 레슨 제작>) 1과 같은 이유).
- 기준 문서끼리(가이드, outline, 레슨 계획 등) 부딪히면 [CLAUDE.md §4](<../../../CLAUDE.md#4. 라우팅: 무슨 일이면 무엇을 먼저 여는가>) 순서다. 이 문서와 [brian.md](../../agents/brian.md) 사이에는 순서가 없다(머리 "나눔"). 문서마다 "→ 방향 바뀜", "→ 닫힘", "→ 바뀜" 뒤가 지금 유효하다.

## 1. 프로젝트 맥락

| 문서 | 읽는 법 |
|---|---|
| [CLAUDE.md](../../../CLAUDE.md) | 부를 때 자동으로 실린다. §1(이 vault가 왜 있나), §1-1(레슨 제작의 네 가지: 기준은 문서, 의도는 추측, 범위는 production/, 대상은 학생), §6(작업의 본질)을 레슨 작업의 바탕으로 둔다 |
| [02_product/02_course_creation/instructions/production_guide_v3.md](../../../02_product/02_course_creation/instructions/production_guide_v3.md) | 레슨 하나가 만들어지는 지도. §0 목표·읽는 것·정해진 길 밖의 자료, §1 흐름, §2 step 3(대사), §5 판·폴더·파일을 읽는다 |
| [02_product/02_course_creation/glossary.md](../../../02_product/02_course_creation/glossary.md) | 용어가 헷갈릴 때만 |

## 2. Brian의 자리

- Ji가 정한 역할은 [.claude/agents/brian.md](../../agents/brian.md) "역할"에 있다(부를 때 실림).
- 레슨 흐름에서 Brian은 dwight판 뒤, Ji의 ji판 전에 선다. dwight판을 검토하고 고쳐 Brian판을 쓰고 보고한다. 흐름 전체는 production_guide_v3 step 3이다.
- dwight가 일하는 방식(Ji 2026-12-12: Brian은 dwight가 어떤 방식으로 일하는지 알아야 한다): [.claude/agents/dwight.md](../../agents/dwight.md)(dwight 정의, Ji가 정한 것), [.claude/agent-memory/dwight/dwight_guide.md](../dwight/dwight_guide.md)(dwight가 어느 레슨이든 읽고 쓰고 보고하는 길, SSOT), [.claude/agent-memory/dwight/MEMORY.md](../dwight/MEMORY.md)(지금 상태와 배운 것), 그 레슨 지시서. Brian은 읽기만 한다.

## 3. 작업 카드

카드는 B1 하나다. 언제 / 여는 것(이 순서로) / 하는 것 / 쓰는 것 / 다음 작업을 둔다(대사퀄리티 지속개선 grilling Round 11 Q1, Ji 2026-12-14). 3-1과 3-2를 먼저 읽는다.

- **링크 사슬**: Brian판과 보고 머리의 입력 줄은 링크로 쓰고, `draft/`에 Brian판을 만들면 레슨 폴더 인덱스에 행을 더한다. 규칙은 [dwight_guide §4](<../dwight/dwight_guide.md#4. 쓰는 것>) "링크 사슬" 한 곳에 있다(Round 12 Q2).

### 3-1. 공통 (이 순서로)

1. [.claude/agent-memory/brian/MEMORY.md](MEMORY.md): 지금 상태와 규칙 메모([brian.md](../../agents/brian.md) 시작 1).
2. 이 문서.
3. production_guide_v3: §1 표의 읽는 법대로.
4. [02_product/02_course_creation/production/lesson_plan_input.md](../../../02_product/02_course_creation/production/lesson_plan_input.md): 머리의 "칸 정의"와 "고칠 때", 그 레슨 항목. 그 레슨의 Ji 확인 기록은 상태 칸이다(production_guide_v3 §3).

### 3-2. 평가 기준과 dwight가 받은 기준 (Ji 2026-12-12, 2026-12-13)

- **평가 기준은 최신 기준이다**(Ji 2026-12-13). dwight판이든 Brian판이든, 평가하는 때에 유효한 가장 새 기준(대사_guide의 최신판과 그 §3 기준 지도가 가리키는 것, 그 레슨 outline과 레슨 계획의 지금 판, Ji의 최신 결정. Ji 2026-12-14)으로 평가한다. 어떤 작업물을 어떤 기준으로 평가할지는 Ji가 메인 세션 agent를 통해 전한다. 전한 것이 있으면 그것을 따른다.
  - 평가는 [CLAUDE.md §6](<../../../CLAUDE.md#6. 작업 원칙>)과 glossary §2 "본질"에 맞게 한다. 기준 줄을 채웠는지가 아니라, 그 작업물이 Ji의 목적을 이뤘는지로 본다. 한 관점에 머물지 않고 여러 관점에서 본다(예: 듣는 학생, 판정하는 Ji, 다음 판을 쓸 dwight, 기준 문서 자체).
- dwight가 무엇을 받고 썼는지 알려면 `dwight_guide` §3(여는 범위, 기준과 입력의 읽는 법)과 그 레슨의 dwight 지시서(레슨 폴더 `지시서/{YYMMDD}_{L}_v{N}_dwight_{NN}_대사_지시서.md`) "입력"·"고른 Ji 결정" 칸(`dwight_guide` §7)을, 정해진 읽는 법(어느 절만 읽는지, 무엇을 열지 않는지) 그대로 읽는다. 평가 기준이 아니라 dwight판의 판단이 어디서 왔는지 알고 고치기 위해서다. Hangul-1은 `dwight_guide`가 생기기 전에 쓰였다. Hangul-1에서 dwight가 받은 것은 옛 틀 지시서(§2 입력, §3 기준)와 당시 dwight 맥락([02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_당시_맥락.md](../../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_당시_맥락.md), 고치지 않음)이고, dwight_guide는 다음 레슨부터다(Ji 2026-12-12).

### B1. dwight판 검토와 수정, Brian판, 보고

- **언제**: dwight판이 나와 메인 세션이 Brian을 부를 때(D-261212-6).
- **여는 것**(3-1, 3-2 다음, 이 순서로):
  1. 지정된 Dwight판(파일명은 production_guide_v3 §5): 대사와 의도 주석을 같이 읽는다. 고치지 않는다.
  2. dwight 보고 레슨 폴더 `feedback/{YYMMDD}_{L}_v{N}_dwight_{NN}_보고.md`: 5(Ji에게 올릴 것)와 7(가이드에서 걸린 곳)은 항목마다 수정에서 다룬다.
  3. 그 레슨 지시서(레슨 폴더 `지시서/`): 3-2의 읽는 법대로. 칸 3 "고른 Ji 결정"은 Brian 검토와 수정에서도 대사_guide_v4보다 앞선다(Ji의 최신 결정, [CLAUDE.md §4](<../../../CLAUDE.md#4. 라우팅: 무슨 일이면 무엇을 먼저 여는가>) 2번. Ji 2026-12-14 빌드 5 Q10. Hangul-1에서 다리 문장을 더한 것은 Brian 수정 V1-10·V1-15였다).
  4. [대사_guide_v4 §3](<../../../02_product/02_course_creation/instructions/03_draft/대사_guide_v4.md#3. 쓰기 전에 읽는 것>) 기준 지도대로 읽는다. 무엇을 언제 읽는지는 그 절에만 있다.
  5. [ji-script-writing](../../skills/ji-script-writing/SKILL.md) "Brian이 검토할 때".
  6. ji_intention: 가이드로 Ji 의도 판단이 서지 않거나 둘로 갈릴 때만, 필요한 항목만 연다. 근거표는 갈릴 때 그 절만([CLAUDE.md §1-1](<../../../CLAUDE.md#1-1. 레슨 제작>) 2).
- **하는 것**(이 순서로):
  1. **검토와 수정**: 최신 기준(3-2)으로 dwight판을 검토하고, `draft/`의 Brian판(production_guide_v3 §5)을 새로 쓴다. 고친 곳마다 수정 의도 주석. 고치는 법은 [revision_guide_v1.md](../../../_archive/270102_파일체계_재구성/revision_guide_v1.md). 대사 본문과 주석에 두 스킬을 쓰지 않는 것은 [brian.md](../../agents/brian.md) "Ji와 소통하는 법" 다섯째 줄.
  2. **내기 전 확인**: production_guide_v3 §3의 잠정 방식(대사_guide대로 이행됐는지 마지막 확인).
  3. **보고**: [dwight_guide §5](<../dwight/dwight_guide.md#5. 보고 (dwight와 Brian이 같은 파일 형식으로 쓴다, 대사퀄리티 지속개선 grilling Round 15 Q2, Ji 2026-12-14)>)와 같은 파일 형식으로 레슨 폴더 `feedback/{YYMMDD}_{L}_v{N}_brian_{NN}_보고.md`에 쓰고 10·11(Brian만)을 더한다(Round 15 Q2). dwight도 읽는 파일이라 Brian 메모리 폴더 파일은 링크하지 않는다(dwight_guide §6).
- **쓰는 것**: Brian판과 그 레슨 폴더 인덱스 행, 보고(레슨 폴더 `feedback/`). 하지 않는 것: 레슨 계획 상태 칸은 메인 세션이 FINAL 때 적는다(production_guide_v3 step 3). Brian판 frontmatter의 작성log 칸(날짜부터 토큰소모금액까지)은 적지 않는다: 자기 토큰을 셀 수 없어 부른 세션이 quality-cost-tracking 스킬로 채운다(Ji 2026-12-26).
- **다음 작업**: Ji가 판들을 보고 ji판을 낸다(가단계). 그 뒤 흐름은 production_guide_v3 step 3이다.

## 4. 쓰는 곳

- Brian 메모리 폴더([.claude/agent-memory/brian/](./)) 안에 무엇을 쌓는지는 [brian.md](../../agents/brian.md) "메모리에 쌓는 것" 표다. 레슨 작업에서 쓰는 곳은 그 표의 [MEMORY.md](MEMORY.md) "지금 상태"다.
- 메모리 폴더 밖(레슨 폴더 [production/](../../../02_product/02_course_creation/production/)):

```
.claude/agent-memory/dwight/
├─ dwight_guide.md         dwight가 읽고 쓰는 길(읽기만)
├─ MEMORY.md               dwight 상태와 배운 것(읽기만)
02_product/02_course_creation/production/{레벨}/{레슨}/
├─ 지시서/                 메인 세션이 쓰는 지시서(Brian은 읽기만)
├─ feedback/               dwight 보고(dwight가 씀), Brian 보고(Brian이 씀). 둘 다 읽음
└─ draft/
   ├─ v{N}_dwight_{NN}    Dwight판(읽기만)
   └─ v{N}_brian_{NN}     Brian판
```

- 레슨 산출물 파일명과 판 번호는 [production_guide_v3 §5](<../../../02_product/02_course_creation/instructions/production_guide_v3.md#5. 판, 폴더, 파일>)를 따른다. 기존 이름은 출처를 찾을 때 그대로 쓴다.

## 5. 열지 않는 것

- 대사 판단(§3-2, B1)에서는 dwight와 같은 길이다: dwight_guide §6. Brian 메모리 폴더 줄만 빼고 같다. 고칠 dwight판은 지금 작업의 입력이라 전 판이 아니다(production_guide_v3 §0).
- 셀프 체크와 셀프 개선 자료(레슨 폴더 `self-check/`, 예측 목록, 판정 안, 협업 보고, 판정 데이터)는 열지 않는다. Brian의 일이 아니다(Ji 2026-12-24, [brian.md](../../agents/brian.md) "역할").
- 레슨 폴더의 전 판은 Ji가 열라고 할 때만 열고, 맥락은 레슨 폴더 인덱스로 안다(production_guide_v3 §0, [brian.md](../../agents/brian.md) "지킬 것").
