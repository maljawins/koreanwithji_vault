# Brian·dwight 세팅 계획: Hangul-1 대사부터 대사 가이드 v3까지

상태: 2026-12-12 작성(메인 세션). 같은 날 Ji 답으로 고침(잠정목록 번복, Ji가 dwight와 Brian을 직접 부름, 완료 조건 B, grilling Round 3의 revision_guide_v1 시점, Round 4 뒤 대조 검토, Brian·dwight 읽기 체계 개편과 brian_guide·dwight_guide). Ji가 붙여 넣은 계획(아래 "Ji 원문")과 같은 날 Ji 답(계획서 위치, 폴더 위치, dwight 메모리, 파일 이름, revision_guide 시점)으로 썼다. 진행 상태는 Brian MEMORY.md가 맡고, 이 문서는 흐름과 정한 것만 둔다.
**지금 흐름은 이 문서가 아니다(2026-12-14).** 레슨 한 바퀴(판정 안, 셈, 협업 보고, 지난 레슨 피드백 포함)는 [production_guide_v3](../../production_guide_v3.md) step 3이 정한다. 이 문서의 §1 도표와 §2 단계는 2026-12-12 흐름이고, 왜 그렇게 정해졌는지의 경위로만 읽는다(대사퀄리티 지속개선 grilling 빌드 전 점검 꼭 2).
대상: Ji, Brian, 메인 세션. dwight는 이 문서를 지시로 읽지 않는다(dwight의 지시는 dwight_guide와 Brian의 지시서다).
Brian이 읽고 쓰는 길: [.claude/agent-memory/brian/brian_guide.md](../../../../../.claude/agent-memory/brian/brian_guide.md). dwight가 읽고 쓰는 길: [.claude/agent-memory/dwight/dwight_guide.md](../../../../../.claude/agent-memory/dwight/dwight_guide.md)

---

## 0. 무엇을 위해 있나

- 레슨 대사를 Ji의 "입맛"에 맞게 뽑는 생산 라인을 세운다. Brian은 이해도로 Ji의 기준을 쥐고 대사를 편집, 검토, 수정하고, dwight가 Brian의 지시서대로 대사를 쓴다.
- Hangul-1에서 나온 dwight판과 Brian 수정본, 그리고 Ji의 판정이 대사 가이드 v3 확정과, revision_guide·self_check_system v1과 그 업그레이드의 근거가 된다.

## 1. 흐름

```mermaid
flowchart TD
    S0["0. 메인: 계획서, dwight 정의와 메모리 폴더, Brian용 index"] --> S2
    subgraph B1["1. Brian 준비 (2026-12-12 끝)"]
        S2["지금 이해도(A-1 1판)를 baseline으로"]
        S2 --> S3["selfcheck Ji 결정 기록: Brian 일은 대사 편집, 검토, 수정"]
        S3 --> S4["dwight 메모리에 맥락 넣기"]
        S4 --> S5["dwight 지시서 작성: 문서를 가리키는 지시서"]
    end
    S5 --> STOP{"멈춤: Ji가 지시서 보고, grilling으로 정비(2026-12-12)"}
    STOP --> D1["2. Ji: 메인 세션에서 dwight를 부르고 지시서를 줌"]
    D1 --> D2["dwight: Hangul-1 대사 작성, 대사마다 의도와 배경 주석"]
    D2 --> D3["3. Ji: 메인 세션에서 Brian을 불러 dwight판 수정을 맡김"]
    D3 --> D4["Brian: 예측 목록을 먼저 남기고 수정본 작성, 고친 곳마다 수정 의도 주석. 수정하면서 revision_guide_v1과 self_check_system_v1을 같이 씀"]
    D4 --> J{"4. Ji: 두 판을 보고 판정"}
    J -->|"만족"| OK1["대사 가이드 v3 초안을 개선해 v3 확정"]
    OK1 --> OK2["Brian: 판정 데이터로 revision_guide와 self_check_system을 다음 판으로"]
    J -->|"불만족"| NG1["메인과 Brian 결과물을 같이 읽고 피드백, 필요하면 grilling 또는 interview-me"]
    NG1 --> NG2["대사 가이드 개선"]
    NG2 --> NG3["Brian 2차 시도: 지시서 갱신"]
    NG3 --> D1
```

## 2. 단계

| 단계 | 누가 | 하는 일 | 남는 것 |
|---|---|---|---|
| 0 | 메인 | 계획서, dwight 정의, dwight 메모리 폴더, Brian용 index(→ 바뀜 2026-12-12: brian_guide·dwight_guide) | 이 문서, [.claude/agents/dwight.md](../../../../../.claude/agents/dwight.md), [.claude/agent-memory/dwight/MEMORY.md](../../../../../.claude/agent-memory/dwight/MEMORY.md), [.claude/agent-memory/brian/brian_guide.md](../../../../../.claude/agent-memory/brian/brian_guide.md), [.claude/agent-memory/dwight/dwight_guide.md](../../../../../.claude/agent-memory/dwight/dwight_guide.md) |
| 1 | Brian | baseline, selfcheck 결정 기록, dwight 메모리에 맥락, 지시서 | Brian 메모리 안 파일, `baseline/`, 지시서 [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/지시서/](../../../production/02_Hangul/1_Introduction_to_Hangul/지시서/) |
| 멈춤 | Ji | 지시서를 본다. 여기서 dwight를 부를지 정한다 | |
| 2 | Ji → dwight | Ji가 메인 세션에서 dwight를 부르고, dwight가 지시서대로 대사를 쓴다 | [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v2_dwight_02.md](../../../production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v2_dwight_02.md) |
| 3 | Ji → Brian | Ji가 메인 세션에서 Brian을 불러 dwight판 수정을 맡긴다. Brian은 메모리 갱신(grilling 결과), 예측 목록, 수정본 순서로 하고, 수정하면서 revision_guide_v1과 self_check_system_v1을 같이 쓴다(Ji 2026-12-12 grilling Round 3) | [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v3_brian_01.md](../../../production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v3_brian_01.md), 예측과 판정은 [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/self-check/](../../../production/02_Hangul/1_Introduction_to_Hangul/self-check/), 두 가이드 v1은 [02_product/02_course_creation/instructions/04_revision/revision_guide_v1.md](../../04_revision/revision_guide_v1.md), [02_product/02_course_creation/instructions/05_self-improve/self_check_system_v1.md](../self_check_system_v1.md)(지금 재료 내용, Brian이 덮어씀) |
| 4 | Ji | 두 판을 보고 판정 | 만족: 대사 가이드 v3, revision_guide와 self_check_system 다음 판. 불만족: 피드백, 가이드 개선, Brian 2차 시도 |

## 3. Ji가 정한 것 (2026-12-12)

- Brian은 `grilling/잠정목록/`에 대해 Ji가 판단한 기록도 데이터로 쓴다. → 번복(Ji 2026-12-12): 잠정목록은 이해도 셈에 넣지 않고, Brian 데이터에서 가리키지도 않는다. 같은 질문을 두 번 세지 않기 위해서다(Brian [decisions.md](../decisions.md) D-261212-3).
- Brian이 제안한 대로 지금 이해도(A-1 1판)를 baseline, 즉 출발점으로 쓴다.
- selfcheck system: Brian이 할 일은 대사 편집, 검토, 수정이다. 이해도로 Ji의 입맛에 맞춘다.
- dwight(rhymes with "write")는 Brian 전용 subagent다. 모델은 sonnet.
- Brian이 dwight 지시서를 직접 쓴다. 직접 서술은 최소로 하고 vault 문서를 가리킨다. dwight는 그 지시서로 레슨 작업 전반의 큰 그림과 자기 역할을 이해해야 한다. → 바뀜(Ji 2026-12-12): 지시서는 메인 세션이 쓴다(dwight_guide §7). Brian은 직접 고치지 않고, 수정 작업 뒤 매번 지시서 개선 제안을 올린다.
- Hangul-1 대사는 새로 쓴다. 지금까지 나온 Hangul-1 대사([_archive/261212_Hangul_draft/](../../../../../_archive/261212_Hangul_draft/))는 Brian도 dwight도 보지 않는다.
- dwight판과 Brian 수정본 둘 다 Ji가 볼 수 있게 낸다. 둘 다 대사에 주석으로 그렇게 쓴 의도와 배경을 단다(Brian은 고친 의도).
- Brian과 dwight 모두 CLAUDE.md의 작업원칙을 따른다.
- 계획서는 [01_inbox/](<../../../../../01_inbox/>), Brian 작업 폴더는 `.claude/agent-memory/brian/dwight/`, dwight 정의는 [.claude/agents/dwight.md](<../../../../../.claude/agents/dwight.md>)(Ji 답 1·2). → 바뀜(Ji 2026-12-12): subagent는 다른 subagent를 못 불러 dwight 폴더를 따로 둔다. index는 `.claude/agent-memory/dwight/dwight.md`, Brian이 dwight에게 주는 파일(지시서 등)은 레슨 폴더의 지시서/(예: [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/지시서/](<../../../production/02_Hangul/1_Introduction_to_Hangul/지시서/>)). → 바뀜(Ji 2026-12-12 저녁): index는 brian_guide로 합침(옛 파일 [_archive/261212_brian_guide개편/](<../../../../../_archive/261212_brian_guide개편/>)).
- dwight에게 메모리와 맥락을 줘서 제대로 쓰게 한다. "맥락 없는 새 Agent" 정책을 바꾼다(Ji 답 3). 그래서 dwight 메모리는 [.claude/agent-memory/dwight/](../../../../../.claude/agent-memory/dwight/)에 둔다([CLAUDE.md](../../../../../CLAUDE.md) Hard Stop 6의 agent 메모리 자리).
- 대사 파일 이름은 [Hangul-1_draft_v2_dwight_02.md](../../../production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v2_dwight_02.md), [Hangul-1_draft_v3_brian_01.md](../../../production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v3_brian_01.md). 옛 v1은 _archive로 초기화한 것으로 보고 번호를 1부터 다시 매긴다(Ji 답 4).
- revision_guide 초안은 만족 갈래에서, 대사 가이드 v3 확정과 같은 때 쓴다(Ji 답 5). → 바뀜(Ji 2026-12-12 grilling Round 3): revision_guide_v1은 Brian이 Dwight 1차 결과물을 실제로 고치면서 같이 쓴다. 재료는 Dwight 결과물, [02_product/02_course_creation/instructions/](../../)의 두 v1 파일(지금 재료 내용, Brian이 덮어씀. 원본 백업은 [instructions/재료/](../재료/)), Brian 이해도, 필요하면 과거 기록. Hangul-1 전용이 아니라 커리큘럼의 다른 모든 레슨 작업물에 쓸 수 있게 쓴다. [self_check_system_v1.md](../self_check_system_v1.md)도 같은 때 같이 만든다. 두 가이드는 Ji의 feedback과 작업 기록이 vault에 쌓이는 대로 정기적으로 계속 고쳐 올린다.
- grilling Round 1~4 결정(Ji_draft 문구, dwight 맥락, hook, 순서, 두 가이드의 나눔과 범위, 업그레이드 방식, 예측 목록 자리) 전문은 [261212_Hangul전정비_Round1.md](../261224_brian-memory_before_audit/grilling/261212_Hangul전정비_Round1.md)에 있다(2026-12-12).
- dwight와 Brian은 따로 일한다. Ji가 메인 세션에서 직접 dwight를 불러 Hangul-1을 쓰게 하고, Brian을 불러 dwight 대사 수정을 맡긴다(Ji 2026-12-12).
- dwight는 [_archive/](../../../../../_archive/) 자료를 보지 않는다(Ji 2026-12-12).
- Brian과 dwight의 읽기·쓰기 체계를 다시 짠다(Ji 2026-12-12 저녁). 끊긴 링크만 고치는 것은 땜질이라서다. 경위와 점검은 [_archive/261214_세션기록정리/01_inbox/brian_walkthru.md](../../../../../_archive/261214_세션기록정리/01_inbox/brian_walkthru.md)(개편 전), [brian_walkthru_v2.md](brian_walkthru_v2.md)(개편 뒤).
  - Brian이 레슨 작업에서 무엇을, 어떤 순서로, 어떻게 읽고 어디에 쓰는지는 [.claude/agent-memory/brian/brian_guide.md](../../../../../.claude/agent-memory/brian/brian_guide.md) 한 문서에 둔다(SSOT). 순서는 프로젝트 맥락 → Brian 역할 → 일마다 읽을 문서와 읽는 법 → 쓰는 곳. [brian.md](../../../../../.claude/agents/brian.md) 시작 2가 레슨 작업이면 이 문서를 끝까지 읽게 한다. Brian MEMORY는 상태와 데이터 색인만 둔다.
  - Brian은 레슨 제작 전반을 이해한다. production_guide_v3 전체, 레슨 계획, 대사_guide_v3_초안(→ 바뀜: 대사_guide_v3, Ji 2026-12-12) 등 dwight가 본 문서를 같이 읽는다.
  - 대사 기준은 dwight와 같은 문서로 판단한다. "같은 기준으로 dwight 결과물을 평가하고 지속적으로 dwight가 초안을 쓸 가이드를 개선해나갈 안을 Ji에게 메인 세션을 통해 보고한다."(Ji 원문)
  - Brian은 dwight가 어떤 방식으로 일하는지 알아야 한다. Brian은 dwight 정의, dwight_guide, dwight 메모리를 읽는다(읽기만).
  - dwight도 같은 방식으로 바꾼다. 어느 레슨이든 같은 맥락·읽는 법·쓰는 모양·보고 틀·열지 않는 것은 [.claude/agent-memory/dwight/dwight_guide.md](../../../../../.claude/agent-memory/dwight/dwight_guide.md)(SSOT)에 두고, dwight 정의 시작 2가 그것을 먼저 읽게 한다. 지시서에는 그 레슨의 입력과 그 레슨에만 걸리는 지시만 쓴다. dwight MEMORY "맥락" 절은 `dwight_guide`로 옮겼다. Hangul-1을 쓸 때 dwight가 받은 옛 맥락 원문은 [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_당시_맥락.md](../../../production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_당시_맥락.md)에 얼려 두고, Brian은 Hangul-1을 지시서와 그 원문으로 판단한다. dwight_guide는 다음 레슨부터다(Ji 2026-12-12).
  - Brian용 dwight index(`.claude/agent-memory/dwight/dwight.md`)는 정의 파일과 이름이 겹치고 내용이 brian_guide와 겹쳐 brian_guide로 합쳤다(옛 파일 [_archive/261212_brian_guide개편/](<../../../../../_archive/261212_brian_guide개편/>)).
  - dwight 보고 원문은 메인 세션이 `02_product/02_course_creation/production/{레벨}/{레슨}/feedback/`에 저장한다.
  - 무엇도 앞서지 않게 역할을 나눈다(Ji 2026-12-12 밤). 정의([brian.md](../../../../../.claude/agents/brian.md), [dwight.md](../../../../../.claude/agents/dwight.md))는 Ji가 정한 것, 두 guide는 어느 레슨이든 같은 읽는 법과 쓰는 모양, 지시서는 dwight_guide §7의 칸(할 일, 입력, 고른 Ji 결정, 산출물, 쓰기 전 질문 자리, 이 레슨에만 걸리는 주의)만, MEMORY는 상태와 색인을 맡는다. 같은 것을 두 곳에 쓰지 않아 순서가 없고, 지시서로 dwight_guide와 다르게 시킬 길도 없다. 바꿀 것은 Brian이 guide 개선 안으로 올린다. 위 줄의 "지시서에는 그 레슨의 입력과 그 레슨에만 걸리는 지시만" → 바뀜: 지시서 칸으로. 쓰기 전에 묻는 자리는 레슨마다 지시서 칸에서 정한다(Hangul-1 지시서의 "묻는 자리 없다"를 일반 규칙으로 옮기지 않음). 계획서는 계획서대로 두고, brian_guide §1과 dwight_guide §1이 맥락으로 가리킨다.
- 2차 목적 완료 조건 B를 바꾼다: 메모리와 맥락을 받은 dwight가 Brian 지시서(→ 바뀜 Ji 2026-12-12: 메인 세션이 쓴 지시서)대로 쓰고 Brian이 고친 판에서 Ji가 고칠 곳이 취향 수준뿐. 두 판의 차이가 레슨마다 줄어드는지도 본다(Ji 2026-12-12, 정본은 [대사_guide_v3_초안.md §0](<../../../../../_archive/261212_대사가이드_v3초안/대사_guide_v3_초안.md#0. 완료 기준>). → 바뀜: [대사_guide_v3.md §0](<../../03_draft/대사_guide_v3.md#0. 완료 기준>), Ji 2026-12-12).

## 4. 사실과 제약

- **Brian은 dwight를 직접 부르지 못한다.** 서브에이전트는 다른 서브에이전트를 부를 수 없다. 그래서 Ji가 메인 세션에서 dwight를 부르며 지시서를 주고, dwight판이 나오면 Brian을 불러 수정을 맡긴다(Ji 2026-12-12). 메인은 내용을 보태지 않는다.
- **모델**: dwight 정의는 `model: sonnet`이다. omniroute가 켜져 있으면 sonnet이 vault-sonnet으로 간다([omni_provider.md](../../../../../03_tech/omni_provider.md) 11장, log 2026-12-11).
- **새 agent 불러오기**: dwight는 정의를 만든 세션(2026-12-12)에서 바로 잡혔다.
- **hook과 [CLAUDE.md](../../../../../CLAUDE.md)**: Dwight와 Brian은 부를 때 SubagentStart hook이 [CLAUDE.md §6-5](<../../../../../CLAUDE.md#6. 작업 원칙>) 문구를 넣고, [CLAUDE.md](../../../../../CLAUDE.md) 본문은 자동으로 실린다(2026-12-12 시험 확인).
- **부르는 위치**: Brian과 dwight 모두 vault 맨 위에서 부른다. 하위 폴더에서 부르면 메모리 폴더가 엉뚱한 곳에 생긴다([CLAUDE.md §10](<../../../../../CLAUDE.md#10. Known Gotchas>)).
- **대사 입력의 outline**: Hangul-1 outline v2 파일 머리는 "Ji 확인 전"이지만 레슨 계획 Hangul-1 상태 칸은 "outline v2 Ji 확인 2026-12-09"다. Ji 확인의 기록은 상태 칸이다(production_guide_v3 §3).
- **길 밖 자료**: 대사 Agent에게 outline_ji와 [_archive/](../../../../../_archive/)는 정해진 길 밖이다(production_guide_v3 §0).

---

## Ji 원문 (2026-12-12, 메인 세션에 붙여 넣음. 고치지 않음)

```
agent 세팅 계획 (최종목적)

 1. brian은 brian\grilling\잠정목록에 잠정목록에 대해 판단한 기록도 데이터로 쓰도록 한다.
 2. 제안했던대로 baseline으로 현재 이해도를 출발점으로 쓴
 - selfcheck system에 대한 Ji 최종 결정: Brian이 할 일은 대사편집, 검토, 수정이다 → 이해도를 통해 Ji의 "입맛"에 맞춰서
 - brian 전용 subagent dwight (rhymes with "write") (모델은 sonnet, omniroute 환경에서 vault-sonnet)을 새로 만든다.
 - brian이 직접 dwight에게 줄 지시서 작성 + 읽어아 할 가이드 파일을 가리킨다. 이 지시서를 통해 dwight는 레슨 작업 전반에 있어서 큰 그림과 자기의 역할을 이해해야한다.
 - brian은 dwight에게 지시 시 직접 서술을 최소화하고 vault내 참조 문서들을 가리키는 지시서를 쓴다. (목적: 이 지시서대로 대사작업해)
 - brian이 직접 새로 Hangul-1대사를 dwight에게 작성지시 → dwight버전과 brian수정본 → 둘 다 Ji가 볼 수 있게 제출한다. > 이 중에 현재까지 나온 Hangul-1은 보지않는다. (내가 _archive로 옮겼음.)
 - 각 파일에 dwight와 brian 모두 자기가 대사에 주석으로 그렇게 쓴 의도 (brian은 수정한 의도) 와 배경을 설명한다. 
 - brian과 dwight 모두 CLAUDE.md의 작업원칙을 따르게 한다. 
 - 메인 세션으로 돌아와서 이 때 나온 Hangul-1버전이 Ji 만족스러우면
  → 이를 바탕으로 대사 가이드 v3 초안을 개선하여 v3를 확정한다. 
 - brian은 자기가 수정한 데이터를 토대로 reivision_guide 초안을 작성한다.

 - 맘에 들지 않으면
  → 메인세션과 brian의 결과물을 함께 읽어보고 피드백 (필요하다면 grilling 혹은 interview-me) → 대사 가이드 개선 → brian 2차 시도
```

Ji 답(같은 날): "1. 추천대로 2. 추천대로 3. 맥락 없는 새 Agent 정책 수정한다. dwight에게는 메모리와 맥락을 줘서 제대로 작성하게 한다. 4. 추천대로 5. 추천대로"
