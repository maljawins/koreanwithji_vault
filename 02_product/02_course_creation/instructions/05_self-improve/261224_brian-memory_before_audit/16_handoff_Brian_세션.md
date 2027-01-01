# 핸드오프: 대사 퀄리티 세션(2026-12-08~12-10) → Brian 세션

쓴 때: 2026-12-10, 대사 퀄리티 세션의 Agent(세션 id 00d76b6e). Ji 요청: "이번 세션은 많이 길었음. 핸드오프 프롬프트 아래 지시를 적용해서 작성해줘."
읽는 사람: 다음 세션의 Agent. 이 세션의 맥락은 하나도 빠지지 않고 넘어가야 한다(Ji 원문 §1 "아주 중요"). 이 문서는 요약이 아니라 **지도와 순서**다. 원문 데이터는 §5에 있는 곳에서 직접 읽는다.

> **최신화 (2026-12-14).** Ji 지시: "outdated한 내용이 없는지 먼저 검토하고 최신화시켜서 brian 폴더 내부로 이동한다."
> - 이 문서는 2026-12-10 대사 퀄리티 세션이 Brian 세션에 넘긴 핸드오프다. 지금은 **Brian 목적의 원천**(§1 Ji 지시 원문)과 2026-12-10까지의 맥락 지도로 둔다. 할 일 목록(§0, §8, 맨 끝 재개 지시)은 다 끝났다.
> - §1 Ji 원문은 한 글자도 고치지 않았다. 지금과 달라진 줄에는 "→ 바뀜/닫힘(2026-12-14 최신화)"을 달고 옛 문장은 지우지 않았다(`00_agenda` 결정 기록 규칙). 옮긴 파일 경로는 새 경로로 바꿨다(옛 경로는 [이름_장부.md](../../../../../_vault_setup/이름_장부.md)).
> - 지금 상태의 정본: Brian [MEMORY.md](../../../../../.claude/agent-memory/brian/MEMORY.md) "지금 상태", 레슨 작업 길 [brian_guide.md](../../../../../.claude/agent-memory/brian/brian_guide.md), 대사 기준 [대사_guide_v3.md §0](<../../../../../_archive/270102_파일체계_재구성/대사_guide_v3.md#0. 완료 기준>)·[§3](<../../../../../_archive/270102_파일체계_재구성/대사_guide_v3.md#3. 쓰기 전에 읽는 것>).

---

## 0. 다음 세션 Agent가 맨 먼저 할 일 (순서대로)

→ 닫힘(2026-12-14 최신화): 이 순서는 Brian 세션(2026-12-10~, Round 36~)에서 다 했다. 지금 Brian이 시작할 때 읽는 것은 [brian.md](../../../../../.claude/agents/brian.md) "시작할 때"와 [brian_guide.md](../../../../../.claude/agent-memory/brian/brian_guide.md)다.

1. 이 문서를 끝까지 읽는다. 특히 §1 Ji 지시 원문은 한 글자도 바꾸지 않은 원문이다.
2. [CLAUDE.md](../../../../../CLAUDE.md), [instructions/production_guide_v3.md](../../production_guide_v3.md), `instructions/대사_guide_v3_초안.md`, `instructions/outline_guide_v3_초안.md`를 전체 읽는다.
   - → 바뀜(2026-12-14 최신화): 대사 기준은 [대사_guide_v3.md](../../../../../_archive/270102_파일체계_재구성/대사_guide_v3.md)(2026-12-12 확정). 초안은 [_archive/261212_대사가이드_v3초안/](../../../../../_archive/261212_대사가이드_v3초안/)로 갔다.
3. 세션 폴더 `02_product/02_course_creation/대사_퀄리티_261208/`의 [00_agenda.md](../../../../../_archive/261214_세션기록정리/대사_퀄리티_261208/00_agenda.md), [13_대사_guide_v3_재료.md](../재료/13_대사_guide_v3_재료.md), [14_outline_guide_v3_재료.md](../재료/14_outline_guide_v3_재료.md), [15_실례집.md](../../../../../_archive/270102_파일체계_재구성/15_실례집.md)를 전부 읽는다. 결정은 13과 14에, 사례와 Ji 판정 원문은 15에, 진행은 agenda에 있다.
   - → 바뀜(2026-12-14 최신화): 13·14는 [instructions/재료/](../재료/), 15는 [15_실례집.md](../../../../../_archive/270102_파일체계_재구성/15_실례집.md), `00_agenda`는 [_archive/261214_세션기록정리/대사_퀄리티_261208/](../../../../../_archive/261214_세션기록정리/대사_퀄리티_261208/)로 옮겼다. 세션 폴더는 없어졌다.
4. [00_daily_worklog/261208_log/261208_log.md](../../../../../00_daily_worklog/261208_log/261208_log.md)의 "2026-12-08 11:13" 항목부터 [261210_log/261210_log.md](../../../../../00_daily_worklog/261210_log/261210_log.md)의 "2026-12-10 18:00" 항목까지 읽는다(옛 `conversation_log` 395~끝 행, 2026-12-13 하루 마감으로 옮겨짐). 이 세션의 모든 turn(Round 1~35, 그 뒤 핸드오프)이 시각 순으로 있다. 2026-12-07 이전 맥락은 [과정_기록.md](../과정_기록.md) #30~#65.
5. 기준 세 편(§4-2)을 통째로 읽는다.
   - → 바뀜(2026-12-14 최신화): 기준은 네 편이다. 넷째는 [Hangul-1_draft_FINAL.md](../../../production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_FINAL.md)(대사퀄리티 지속개선 grilling D3·D4). 목록의 정본은 대사_guide_v3 §3.
6. **Hangul-1 ji 사본은 열지 않는다.** Ji가 고치는 중이다(2026-12-10 Ji: "현재의 Hangul-1 ji_edit 사본은 아직 기록으로 수집하지마 (아직 수정이 안끝났음)", "ji_edit 사본 고치지마" [= [Hangul-1_draft_v8_ji_01.md](../../../production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v8_ji_01.md)]). Ji가 끝났다고 할 때 연다.
   - → 닫힘(2026-12-14 최신화): Ji가 ji판을 끝내 [Hangul-1_draft_FINAL.md](../../../production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_FINAL.md)이 나왔다(2026-12-13).
7. 첫 응답은 grilling Round로 시작한다(§8 후보). Round 번호는 이어서 Round 36부터 쓴다(Round 1~35는 이 세션).

---

## 1. Ji 지시 원문 (2026-12-10, 그대로 옮김)

> 이번 세션은 많이 길었음. 핸드오프 프롬프트 아래 지시를 적용해서 작성해줘
>  - 이해도 정의: Ji의 작업물 (특히 대사) 퀄리티 기준치에 대한 agent의 이해도
>
> 새로운 세션목적: 아래의 1차 목적 달성
>
> ▶ 아주 중요: 1차부터 3차까지 쌓인 grilling의 모든 대화 내용과 맥락이 유실되어서는 안 됨.
>
> "Ji와 agent의 대화 데이터 그리고 Ji와 agent 둘 다 모두의 판단기록과 대화 데이터, 그리고 그를 통해 쌓인 모든 맥락과 decision pattern으로 "이해도"를 관리하는 별도 agent를 만든다. - Brain 역할 → knows "what ji wants."
>  - Name him Brian. (brain이랑 비슷)
>   > 최종그림: outline agent, 대사 agent, conti agent를 셋을 하위에 두고 Brian이 지시, Ji에게 제출 전 작업물 1차 검토 및
>  - Brian이 이해도를 스스로 판단하고 지속관리 할 수 있는 "agent 이해도 판단체계"와 "이해도 관리 시스템" 설립
>   > 지금까지 쌓인 데이터 기록, 데이터, context를 전부 agent memory에 수집(여기서부터 3차까지 Brian 메모리로 지속 누적. 쭉 이어짐)
>   > 아래 1차 목적으로 이해도 적립 → 앞으로 쌓일 "agent 이해도 판단체계"설립 및 이해도 지속 관리.
>   > 1차 목적 세션부터는 grilling skill을 업데이트해서 각 라운드의 질문마다 agent의 질문의도와 배경까지 Ji한테 공유하게 하고 이를 통해 내 판단기록만이 아니라 agent의 판단까지도 동시에 기록한다. Brian에게 넘길 데이터를 정리 및 기록.
>  > 이 과정에서 쌓이는 판단체계를 설립하지까지의 내용도 Brian의 agent memory에 수집하여 메모리 누적관리. (대화 중에는 "이해도"라는 걸 어떻게 접근했는지 쌓이기 대문에 판단체계에 있어 crucial한 데이터임.)
> > "Process_Prompts.docx"의 내용 응용 + 모델자체의 reasoning capability로 다른 관점까지 고려
>
> 1. 1차 목적: 내 대사 퀄리티 기준치에 대한 이해도가 100%라고 agent 스스로 자신할 수 있을 때까지 grilling.
>  - 지금 우리는 대사 가이드와 아웃라인 v3 초안을 만들고 Hangul-1 대사작업을 통해서 나머지 네 이해도를 끌어 올리고 있었음. (ji판 중. 아직 안끝났음.)
>  - 중간에 한번 내가 네 이해도가 얼마나 쌓였는지 물었는데 질문을 네가 잘못 이해했고, 내가 다시 설명해주니 이해도 수치가 변했었어. 그래서 이해도 agent memory가 필수임.
>  - 네 context window에서 밀린 듯함. 그래서 말해주는데 이 세션에서 계속 round를 거듭하는 목적이 여기에 있었던 거야. 쌓인 worklog 및 conversation log 찾아서 이 내용을 정확히 파악해서 핸드오프에 맥락으로 명시해줘.
>  - 그래서 새로운 세션의 스스로 100%라고 자신한다는 게 grilling skill 문서에 명시된 "shared understanding"이야. - line 36: "Do not act on it until the user confirms you have reached a shared understanding."
>  - 다음 세션부터는 현재까지의 대화에서 단 하나의 맥락적 배경도 빠짐없이 다음 세션의 agent가 낱낱이 기억하게 해야해. 잊지말고 맥락 이어받을 수 있게 확실히 핸드오프 작성해줘
>
> 2. 2차 목적 (1차 목적과 병행) : 대사 퀄리티부터 잡는다.
>  - 이렇게 원하는 퀄리티가 나왔을 때가 즉 이해도가 100%까지 올라올 때까지 쌓인 기록을 앞으로 지속 관리할 "이해도"에도 반영하여 앞으로도 지속적으로 원하는 대사의 퀄리티가 나올 수 있게 한다.
>   ▶ Brian이 지시를 내릴 아웃라인 담당 agent, 대사 담당 agent를 별도로 만드는 것을 고려한다. (여기서 아웃라인, 대사 가이드 v3이 완성이 될 것.) outline작성스킬, 대사작성스킬을 별도로 만들어서 이 agent들에게 쥐어주는 것도 고려.
>   ▶ anthropic 공식 skill-creator로 완성된 체계를 "스킬화"시킨다. > 레슨 콘티제작에 서로 연결된 각 스텝의 가이드를 통해 스킬 트리를 만들어도 좋다.)
>
> 3. 3차 목적: 완성된 아웃라인, 대사 가이드에 맞춰 다른 가이드 문서 체계까지도 전부 갱신 및 재적립, 완성하는 것.
>  - 대사가 레슨의 중심인만큼, "대사"가 잘 나올 수 있는 것에 초집중한 관점으로 다시 접근해서 Brian이 쓸 도구들을 갱신 및 적립.
>  - 이 때 아직 논의되지 않은 revision, display, conti와 selfcheck 체계까지도 완성된다.
>  - 언제까지? "내가 "level - lesson (예: 1-10) 콘티 제작하자"라고 한 후 결과에 95%의 만족도 이상을 낼 수 있을 때까지

같은 turn 뒤 Ji 추가: "ji_edit 사본 고치지마. 나머지 진행해줘" / "현재의 Hangul-1 ji_edit 사본은 아직 기록으로 수집하지마 (아직 수정이 안끝났음) 나머지 진행해줘." [= [Hangul-1_draft_v8_ji_01.md](../../../production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v8_ji_01.md)]

**Agent가 읽은 뜻 (Ji 확인 전, 다음 세션 첫 Round에서 확인):**
- "1차부터 3차까지 쌓인 grilling"은 이 세션의 Round 1~35와, 앞으로 1~3차 목적 동안 쌓일 grilling 전부로 읽었다. 둘 다 잃지 않게 이 문서는 이 세션 것을 지도로 넘기고, 다음 세션부터는 Brian 메모리가 받는다.
- "최종그림" 줄은 "Ji에게 제출 전 작업물 1차 검토 및"에서 끊겼다. 뒤가 무엇인지 Ji에게 묻는다(§8 Q1).

---

## 2. 이해도: 정의, 라운드를 거듭한 이유, 수치 추이

### 2-1. 정의
- **지금 정의(Ji, 2026-12-10):** Ji의 작업물(특히 대사) 퀄리티 기준치에 대한 Agent의 이해도.
- **100%의 뜻(Ji, 2026-12-10):** grilling 스킬([.claude/skills/grilling/SKILL.md](../../../../../.claude/skills/grilling/SKILL.md) 36행)의 "shared understanding". Agent가 스스로 100%라고 자신할 수 있을 때까지 grilling하고, 그 전에는 그것으로 행동하지 않는다.
- **문서로 옮겨졌는지의 시험(Ji, Round 24, 13 §0):** 맥락 없는 새 Agent가 대사_guide v3와 실례집만 들고 레슨을 처음부터 썼을 때, Ji가 고칠 곳이 취향 수준의 표현뿐인 상태. 흐름, 논리, 뜻 오류, 지적받은 패턴이 하나라도 있으면 아니다. Ji 당부: "확실히 할 것: '너'가 나에 대해 이해한 것이 정확하게 문서를 통해 전달될 수 있도록 해야만 해."
  - → 바뀜(2026-12-14 최신화): 지금 기준은 대사_guide_v3 §0이다. 지금 단계는 Agent 몫 수정 0(Ji 몫만), 최종 목표는 Ji가 직접 쓴 대사와 구별되지 않는 판(Ji 2026-12-14). "맥락 없는 새 Agent" 정책은 dwight에 쓰지 않는다(Ji 2026-12-12, [dwight.md](../../../../../.claude/agents/dwight.md)).
- 두 정의의 관계(Agent 해석, Ji 확인 전): 지금 정의는 **Agent(앞으로 Brian)의 이해**이고, Round 24 기준은 **그 이해가 문서로 하위 Agent에게 옮겨졌는지**다. 둘을 어떻게 같이 둘지는 §8 Q2.

### 2-2. 이 세션이 라운드를 거듭한 이유 (기록 근거)
- 세션 시작(log 2026-12-08 11:13): Hangul-6 draft v1~v4가 전부 실패했다. Ji의 큰 그림은 셋이었다. (1) 쌓인 기록으로 Ji가 원하는 대사를 Agent가 먼저 이해한다. (2) 같은 세션에서 대사를 쓴다. (3) Ji가 OK하면 그 방식을 역설계해 대사 지침을 새로 만든다.
- log 2026-12-08 15:05, Round 7: Hangul-6 draft v4를 보고 Ji가 판정했다. "draft 문제를 하나씩 푸는 접근 자체가 땜질". 그래서 Agent가 Ji가 원하는 글을 정말 이해했는지부터 점검하기로 했다("하지 말 것"이 아니라 "제대로 쓴 글").
- log 2026-12-08 15:14, Round 8→9: Ji가 subagent 논의를 멈췄다. **"Agent가 Ji가 아는 것을 정확히 알 때까지 Ji가 원하는 대사에 대해 grilling(100% 자신할 때까지)."** Ji: "영어는 Ji가 원어민이 아니라 Agent 도움이 필요한데 지금까지 갈피를 못 잡아 답답함." **라운드를 거듭한 목적이 이것이다.**
- Round 10(log 2026-12-08 16:20): "100% 이해 판정은 Agent가 하고 Ji에게 알릴 것(/goal 안 씀)."
- Round 23~24(log 2026-12-08 19:39, 19:46): 100%의 판정 기준을 "맥락 없는 새 Agent가 문서만으로 쓴 레슨"으로 정했다(위 2-1). 같은 자리에서 Ji가 정한 것: 이해가 이 세션 밖으로 옮겨져야 하고, 커리큘럼 순서로 Hangul-1부터 간다.
- 2026-12-09(log 2026-12-09 00:30, 00:40): Ji가 "지금 너의 이해도는 몇%인지?"를 물었다. Agent는 **"대사를 쓰는 실력"으로 잘못 읽고 70%**라고 답했다(결정과 흐름 약 90%, 영어 대사 목소리 약 60%). Ji가 다시 설명했다: **"네가 100% 이해했다고 자신할 수 있을 때까지 grilling 진행한다"에 비춰, Ji가 원하는 바를 얼마만큼 이해했는가.** Agent는 다시 **75%**로 답했다. 질문으로 닫을 수 있는 빈 곳 다섯 개(Round 35)와, 써 봐야만 보이는 부분(Ji 목소리로 문장을 맞추는 감)으로 나눴다. 이 사건 때문에 Ji는 "이해도 agent memory가 필수"라고 했다(§1).

### 2-3. 수치 추이 (Agent 자기 판정)
- Round 7~22의 근거와 빈틈은 15 §9 표에 있다. 반만(R7) → 65~70%(R11 직전) → 70%(R12) → 75%(R13~15) → 78%(R16~18) → 80%(R19~21) → 83%(R22) → 새 % 없음(R23~29).
- 2026-12-09: 70%(질문을 잘못 읽음) → 75%(Ji 설명 뒤). Agent는 "Round 35가 닫히면 질문으로 닫을 수 있는 빈 곳은 0이 된다. 남는 것은 Hangul-1 초안에 Ji가 얼마나 고치느냐로 잰다"고 했다. Round 35는 다 닫혔다.
- 판정 적중 수(Agent 예측 대 Ji 판정)도 15 §9 끝에 있다. 이해도 판단체계의 첫 데이터로 쓸 수 있다.

---

## 3. 세션 흐름 (Round 1~35)

자세한 내용은 표의 log 항목에 있다(찾는 법은 [01_inbox/01_inbox.md](../../../../../01_inbox/01_inbox.md) "log 인용과 찾기"). 결정과 닫힘은 13, 14, agenda에 있다. 아래 표는 찾아가는 지도다.

| Round | 날짜 | 무슨 일 | log 항목(시각) |
|---|---|---|---|
| 1~2 | 12-08 오전 | 읽을 범위 정함. 세션 폴더, diff 9쌍, 분석 Agent 7개, 원문 직접 읽기 | 12-08 11:13~11:41 |
| 3~5 | 12-08 | 이해 요약과 시험 문단. Ji가 Hangul-6 1부·2부를 다시 씀. 해석은 Hangul-6 한정(Round 4) | 12-08 11:55~13:39 |
| 6~7 | 12-08 | Hangul-6 draft v4 전체 → 땜질 판정. 대사 문제의 본질은 Agent가 "피해 가며" 쓰는 것(agenda 2) | 12-08 14:36~15:05 |
| 8~9 | 12-08 | subagent 시험을 접음. 100%까지 grilling 시작. 네 편 직접 읽기, 패턴 가설 | 12-08 15:14~15:39 |
| 10~11 | 12-08 | 명령·질문·제안은 최소로(한 줄 요청). humanizer §4. 대사_guide_v2를 버리고 v3 재료로 | 12-08 16:20~16:54 |
| 12~17 | 12-08 | 1-2 문장들을 같이 고침. 실례 1·2(R15 Q1 "이렇게만 대사를 작성할 수 있게 해줘"). 2-2 점검(보류) | 12-08 17:30~18:31 |
| 18~22 | 12-08 | 2-1 점검과 수정. 누가 썼는지가 아니라 Ji 기준(R18). Agent가 2-1 Closure를 처음부터 씀(R22, Ji "아주 좋아"). wrap-up 빼기는 틀림 | 12-08 18:33~19:25 |
| 23~24 | 12-08 | 나머지 17%를 올리는 법. 완료 기준. Hangul-6 옛 산출물 폐기와 열람 제한. Hangul-1부터 | 12-08 19:27~19:46 |
| 25~27 | 12-08 | 실례집 15 작성. Hangul-1 순서. 세션 폴더 정리. 기준 세 편 확정(1-1, 1-2, 2-1) | 12-08 20:05~22:04 |
| 28~29 | 12-08 | 대사 Agent의 raw 열람. 최신 결정 미반영을 Ji가 짚음 → 닫힘 표시 규칙 | 12-08 22:15~22:50 |
| 30~33 | 12-08 | 두 v3 초안 작성(먼저 임시로 쓰고 Hangul-1 뒤 보완). 1-1 FINAL 이름. 표시 규칙(닫힘/방향 바뀜). 포인터를 초안으로 | 12-08 23:12~23:53 |
| 34 | 12-09 | 구성안 = outline(glossary). Hangul-1 outline v1 → v2(pure Korean). Ji 확인 | 12-09 00:10~00:30 |
| 35 | 12-09 | 이해도 질문 오독과 바로잡기. 맺음 Summary, 분량 목표 없음, Ji 문장에서 출발, 인사 없음, 3-1 말투 | 12-09 00:40~01:10 |
| 대사 v1 | 12-09 | Hangul-1 영어 대사 v1과 ji 사본 | 12-09 01:10~ |

- 이 세션과 같은 날 돌던 다른 세션(id 49057bec)도 있다. 과정_기록에 이 세션 결정을 적었다. log에서 `claude-turn:49057bec`로 찾는다.

---

## 4. 지금 상태 (2026-12-10)

→ 바뀜(2026-12-14 최신화): 아래는 2026-12-10 당시 상태다. 그 뒤 Hangul-1은 [Hangul-1_draft_FINAL.md](../../../production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_FINAL.md)(2026-12-13)과 Brian 협업 보고 1([02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/self-check/261213_Hangul-1_협업보고_1.md](../../../production/02_Hangul/1_Introduction_to_Hangul/self-check/261213_Hangul-1_협업보고_1.md))이 나왔고, 대사_guide_v3가 확정됐다. 지금 상태는 [MEMORY.md](../../../../../.claude/agent-memory/brian/MEMORY.md).

### 4-1. Hangul-1
- 레슨 계획: [production/lesson_plan_input.md](../../../production/lesson_plan_input.md) Hangul-1 항목. 상태 칸 309행 "outline v2 Ji 확인 2026-12-09". 299·345행은 Round 34 Q1로 고침(stress 예는 Hangul-3이 직접 든다).
- outline: [production/02_Hangul/1_Introduction_to_Hangul/outline/Hangul-1_outline_v2.md](../../../production/02_Hangul/1_Introduction_to_Hangul/outline/Hangul-1_outline_v2.md)(Ji 확인). v1은 Ji에게 보여 준 판이라 그대로 둠.
- 대사: `.../draft/Hangul-1_draft_v1.md`(Agent v1, 1,134단어, 약 7.6분)와 [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v8_ji_01.md](../../../production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v8_ji_01.md)(**Ji 수정 중. 열지 않는다, 고치지 않는다, 기록으로 모으지 않는다**).
- 확인할 것: `Hangul-1_draft_v1_dwight_01.md` 파일 수정 시각이 2026-12-09 22:21로, Agent가 마지막으로 쓴 때(12-09 01시 전후)보다 뒤다. Agent 판이 바뀌었는지 Ji에게 확인한다. ji판과 비교할 기준 판이 무엇인지가 걸린다.
- v1 보고 때 Agent가 적은 것(log 2026-12-09 01:10 이후 대화): Ji 문장을 고친 곳(Ji_draft 11, 13, 15, 23, 29, 35, 37·39행), Agent가 더한 것, **가이드에 답이 없어 Agent가 판단한 곳**(화면 메모 모양, 대사 안 Romanization 표기 yag/yak, Hangul-7 부르는 법, day·pie 모음 소리, ㄷ 혀 위치 생략, 소제목). 뒤의 "몰랐던 것 / 알았는데 못 지킨 것" 분류에 쓴다.
- Agent가 잘못 말한 사실: Round 35 Q4에서 "1-1, 1-2는 인사 없이 시작한다"고 했다. 1-1은 "Welcome to the first lesson of Level One, ..."으로 시작한다. Ji에게 보고했다.

### 4-2. 기준 세 편 (퀄리티 기준, Ji Round 27)

→ 바뀜(2026-12-14 최신화): 기준 네 편. 넷째는 [Hangul-1_draft_FINAL.md](../../../production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_FINAL.md).
- 1-1: [02_product/02_course_creation/production/Level_1/1_How_Korean_works/draft/1-1_draft_FINAL.md](../../../production/Level_1/1_How_Korean_works/draft/1-1_draft_FINAL.md)
- 1-2: [02_product/02_course_creation/production/Level_1/2_Showing_Respect/draft/1-2_draft_v9_ji_03.md](../../../production/Level_1/2_Showing_Respect/draft/1-2_draft_v9_ji_03.md)
- 2-1: [02_product/02_course_creation/production/Level_2/1_은는_이가/draft/2-1_draft_ji_01.md](../../../production/Level_2/1_은는_이가/draft/2-1_draft_ji_01.md)(대사만)
- examples 2-2와 Olleh rebelz는 기준이 아니다(과정_기록 #65).

### 4-3. 지금 쓰는 가이드 (임시)

→ 바뀜(2026-12-14 최신화): 대사_guide_v3_초안은 [대사_guide_v3.md](../../../../../_archive/270102_파일체계_재구성/대사_guide_v3.md)로 확정됐다(2026-12-12). outline_guide_v3_초안은 아직 초안이다.
- `instructions/대사_guide_v3_초안.md`: 맨 끝 작성 기록에 줄마다 출처, "v3 확정 때 반영할 것"(Round 35), "Hangul-1 뒤 볼 것".
- `instructions/outline_guide_v3_초안.md`: 작성 기록이 같은 모양.
- production_guide_v3는 Round 33 Q2 (a)로 닫힘 줄만 달았다. 전면 개정은 v3 때.

### 4-4. 열린 항목
- 앞 레슨 내용을 지금 레슨에 적용하는 법: input_guide → outline → 대사 일률 재검토(Ji Round 33 Q3, 13 §5, 14 §5).
- 레슨 계획이 피해 가기를 부르는지(agenda 3, 14 §5).
- 실례를 베끼지 않게 하는 법(13 §5).
- 맥락 과다가 피해 가기를 부른다는 Ji 가설(agenda 6). Hangul-1 결과로 본다.
- 대사_guide_v3_초안의 "Hangul-1 뒤 볼 것" 네 줄과 "v3 확정 때 반영할 것" 네 줄.
- Hangul-2를 맥락 없는 subagent로 쓸지(Round 26 Q1): Hangul-1 결과를 보고 정한다.
- ji_intention 원칙 위치 포인터와 production_guide 전면 개정: v3 때.
- 갱신안 2개는 Ji 답이 없다(12-09 대사 착수 전): 레슨 계획 Hangul-1 "다루는 것"에 pure Korean 행, "자료 지정"에 Chrome 비유 Ji_draft 모양 행.

---

## 5. 데이터가 있는 곳 (Brian 메모리로 모을 원천)

| 무엇 | 어디 | 메모 |
|---|---|---|
| 대화 원문 전체 (Ji 메시지와 Agent 질문, 요약 전 포함) | `C:/Users/Jigyo/.claude/projects/c--vault-koreanwithji-vault/00d76b6e-130e-432b-9d7d-42257b385c45.jsonl`(약 17MB) | 이 세션. 대화가 두 번 이상 요약됐으니 요약본이 아니라 여기서 원문을 뽑는다. Round 29 때 이렇게 Ji 원문 결정 목록을 만든 적이 있다(log 652행) |
| 같은 날 다른 세션 | 같은 폴더 `49057bec-a6ac-45f3-9d1e-26817b14dae8.jsonl` | 과정_기록 작업, 12-07 세션 |
| turn 기록 | [00_daily_worklog/](../../../../../00_daily_worklog/) 261208~261210 log("2026-12-08 11:13" 항목부터) | 모든 turn의 요청, 이해, 이행 |
| 지난 날 기록 | [00_daily_worklog/](../../../../../00_daily_worklog/), [과정_기록.md](../과정_기록.md) #1~#65 | 12-05~12-12 worklog는 2026-12-13에 마감됨 |
| 대사 결정 | [02_product/02_course_creation/instructions/05_self-improve/재료/13_대사_guide_v3_재료.md](../재료/13_대사_guide_v3_재료.md) | 닫힘/방향 바뀜 흔적 포함 |
| outline 결정 | [02_product/02_course_creation/instructions/05_self-improve/재료/14_outline_guide_v3_재료.md](../재료/14_outline_guide_v3_재료.md) | §6 Hangul-6 outline 문제 분석 |
| 사례와 Ji 판정 원문, 이해도 추이, 적중 수 | [15_실례집.md](../../../../../_archive/270102_파일체계_재구성/15_실례집.md) | Agent 판단과 Ji 판정이 짝으로 있음. 이해도 판단체계의 핵심 데이터 |
| 진행과 결정 기록 규칙 | [_archive/261214_세션기록정리/대사_퀄리티_261208/00_agenda.md](../../../../../_archive/261214_세션기록정리/대사_퀄리티_261208/00_agenda.md) | 맨 위 결정 기록 규칙 |
| 이해를 쌓은 과정 | [instructions/재료/이해과정_노트/](../재료/이해과정_노트/)(00, 01~06, 08, 12, diff 9개) | Round 1~10. 그때의 해석이라 지금 기준이 아님 |
| Ji 의도 근거 | [02_product/02_course_creation/instructions/05_self-improve/ji_intention.md](../ji_intention.md), [ji_intention_근거표.md](../ji_intention_근거표.md) | 여는 때는 [CLAUDE.md §1-1](<../../../../../CLAUDE.md#1-1. 레슨 제작>) |
| 실패 사례(열람 제한) | [_archive/261208_Hangul-6_초기화/](../../../../../_archive/261208_Hangul-6_초기화/) | 실패 분석 용도로만, 사유를 밝히고 Ji 승인 |
| Process_Prompts | [02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/자료/Process_Prompts.docx](../셀프지속개선계획/자료/Process_Prompts.docx) | Ji가 응용하라고 함(§6-2). 문서 스스로 "지시가 아니라 참고"라고 밝힘 |

→ 바뀜(2026-12-14 최신화): 위 표의 13·14·15·00_agenda·이해과정_노트·Process_Prompts 경로를 옮긴 자리로 바꿨다.

---

## 6. Brian 설계에 들어갈 재료 (Agent 제안, 모두 Ji 확인 전)

### 6-1. 지금 규칙과 부딪히는 곳 (다음 세션에서 Ji가 정할 것)
- **[CLAUDE.md](../../../../../CLAUDE.md) Hard Stop 6:** "업무 기억은 [00_daily_worklog/](../../../../../00_daily_worklog/)와 conversation_log에서만 관리한다. workspace 밖 자동 메모리는 생성·누적·사용하지 않는다." Brian의 agent memory는 이 규칙을 바꾸거나 예외로 두어야 한다. 메모리를 vault 안 어디에 둘지(예: [.claude/agents/brian.md](../../../../../.claude/agents/brian.md) + vault 안 메모리 폴더)를 Ji가 정한다. [CLAUDE.md §11](<../../../../../CLAUDE.md#11. 이 파일의 관리>)에 따라 [CLAUDE.md](../../../../../CLAUDE.md) 변경은 Ji 승인이 필요하다.
  - → 닫힘(2026-12-14 최신화): [CLAUDE.md](../../../../../CLAUDE.md) Hard Stop 6에 예외를 두었다(Ji 2026-12-10). Brian 메모리는 이 폴더(.claude/agent-memory/brian/)다.
- **Claude Code 서브에이전트의 메모리 기능:** [.claude/agents/](../../../../../.claude/agents/)에 정의 파일을 두고 frontmatter로 지속 메모리를 줄 수 있는지, 그 저장 위치가 어디인지 **확인 안 함.** claude-code-guide Agent로 공식 문서를 확인한 뒤 설계한다. 지금 vault의 [.claude/agents/](../../../../../.claude/agents/)는 비어 있다.
  - → 닫힘(2026-12-14 최신화): 확인했고 공식 memory 기능과 정의 파일 매뉴얼을 둘 다 쓴다(Round 36 Q5).
- **[CLAUDE.md §1-1](<../../../../../CLAUDE.md#1-1. 레슨 제작>), [§4](<../../../../../CLAUDE.md#4. 라우팅: 무슨 일이면 무엇을 먼저 여는가>) 문서 우선순위:** Brian이 하위 Agent에게 지시하고 1차 검토를 하면 production_guide_v3 §3의 Ji 확인 자리와 셀프 검토 줄이 바뀐다.
- **grilling 스킬 업데이트**(Ji 지시): 질문마다 "질문 의도와 배경"을 Ji에게 보이고, Ji의 답과 Agent의 판단을 같이 기록한다. 스킬 파일은 [.claude/skills/grilling/SKILL.md](../../../../../.claude/skills/grilling/SKILL.md). [CLAUDE.md §3](<../../../../../CLAUDE.md#3. Ji와 대화하는 방식>) 질문 행과 hook([.claude/hooks/essence_check.py](../../../../../.claude/hooks/essence_check.py))의 본질 점검 줄과 겹치지 않게 맞춘다.
  - → 닫힘(2026-12-14 최신화): grilling 스킬에 질문마다 의도·배경 칸과 질문별 기록이 들어갔다(Round 36 Q6). 기록은 이 폴더의 grilling/.

### 6-2. Process_Prompts.docx를 응용하는 안 (Agent가 읽고 짝지은 것)
- 문서 구조: Project Hierarchy(문서 우선순위), Audience Avatar, Style Guide(작성자 목소리), 대본마다 Collaboration Report(Agent 초안과 사람 최종본의 모든 차이와 그 원리), Style Guide Update(Tier 1, 부딪히면 표시하고 묻는다), Training Doc Example Library(Tier 2, 가장 좋은 예 하나씩).
- 짝: Hierarchy는 [CLAUDE.md §4](<../../../../../CLAUDE.md#4. 라우팅: 무슨 일이면 무엇을 먼저 여는가>) 우선순위, Avatar는 brand ICP와 레슨 계획 코스 공통 표(학생), Style Guide는 대사_guide v3, Example Library는 실례집, Collaboration Report는 Ji의 ji판 뒤 Brian이 내는 수정 분석이다.
- Collaboration Report에 이 세션에서 쓴 분류를 붙인다: 실패/취향(15 §0), 몰랐던 것/알았는데 못 지킨 것(13 §0).
  - → 바뀜(2026-12-14 최신화): 분류는 Agent 몫 / Ji 몫이다(`대사_guide_v3` §0, Ji 2026-12-14). Collaboration Report는 Brian 협업 보고로 했다([02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/self-check/261213_Hangul-1_협업보고_1.md](../../../production/02_Hangul/1_Introduction_to_Hangul/self-check/261213_Hangul-1_협업보고_1.md)).
- 부딪히는 점: 그 문서의 S1 CALIBRATION RULE(사람이 첫 구간을 다시 쓰면 나머지를 그에 맞춰 다시 씀)은 Ji의 "레슨 전체를 한 번에 쓴다"(Round 11, 대사_guide_v3_초안 §4)와 다르다. 쓸지는 Ji가 정한다.
  - → 바뀜(2026-12-14 최신화): S1 calibration은 Hangul-2에서 한 번 시험한다(Ji 승인, 대사퀄리티 지속개선 grilling).
- Style Guide Update의 "새 learning이 기존과 부딪히면 표시하고 묻는다"는 이 세션의 닫힘/방향 바뀜 규칙(agenda 맨 위)과 같은 일을 한다.

### 6-3. 다른 관점 (Agent 추론)
- **이해도를 재는 법:** 자기 % 선언은 근거가 흔들린다. 2026-12-09에 질문을 다르게 읽자 70%가 75%로 바뀌었다. 재는 안을 낸다. Ji가 보기 전에 Brian이 Ji의 판정을 예측하고(남길지 고칠지, 실패인지 취향인지), Ji의 실제 판정과 맞춰 본 적중률을 범주별로 쌓는다. 15 §9의 적중 수가 그 첫 데이터다. 100%(shared understanding)는 "최근 N개 예측이 범주마다 다 맞았고, 질문으로 닫을 빈 곳이 없다"처럼 Ji와 정한다.
  - → 바뀜(2026-12-14 최신화): 예측 적중률로 잰다(잠정, Round 36 Q4). Ji 판정은 ji판 한 번과 Brian 판정 안으로 한다(audit P1, 대사퀄리티 지속개선 grilling).
- **질문을 다시 쓰기:** Ji 질문을 오독한 사건은 다시 생길 수 있다. Brian은 답하기 전에 Ji 질문의 뜻을 한 줄로 다시 쓰고, 그 해석도 메모리에 남긴다.
- **메모리가 부푸는 것:** 원문을 다 모으면 Brian이 다 읽지 못한다. 원문 보관, 결정 목록, 판단 패턴의 세 층과 색인이 필요하다. 옛 결정은 지우지 않고 닫힘으로 남긴다(Ji 규칙).
- **베끼기 위험:** 하위 Agent에게 실례를 줄 때 문장이 아니라 판단을 넘기는 법은 13 §5에서 열려 있다.

---

## 7. 이 세션에서 Agent가 한 실수 (반복하지 않는다)

- 최신 결정을 재료 파일에 반영하지 않았다. 두 번 나왔다(15 §7-2). 해결: Ji 원문으로 결정 목록을 만들고 줄마다 대 본다. 시간에 묶인 말(아직, 중, 잠정)이 지금도 참인지 본다. 옛 결정은 지우지 않고 "→ 닫힘(Round N)"이나 "→ 방향 바뀜(Round N). 아직 열린 것: ..."을 단다.
- 누가 썼는지 확인 없이 단정했다(15 §7-1).
- Ji 질문을 잘못 읽었다(이해도 %, 2026-12-09).
- 사실을 확인 없이 말했다(1-1 첫머리 인사, Round 35 Q4).
- 한 개념에 두 이름을 써서 Ji가 헷갈렸다(구성안/outline). 지금은 둘 다 쓰고 glossary에 적었다(2026-12-08).
- 문장 하나만 보고, 또는 말의 모양(let's, 비유)만 보고 판정했다(15 §3, §4 끝).
- Hangul-6 v4 때 "지난 지적 피하기"를 머리에 걸고 썼다. 이것이 대사 문제의 본질이었다(agenda 2, 15 §6-3).

---

## 8. 다음 세션 첫 Round 후보 (grilling, 질문 의도와 배경을 같이 보인다)

→ 닫힘(2026-12-14 최신화): Round 36~38로 대체됐다.

1. "최종그림" 줄이 "Ji에게 제출 전 작업물 1차 검토 및"에서 끊겼다. 뒤에 무엇이 오나?
2. 이해도의 두 기준(Agent의 shared understanding, 맥락 없는 Agent가 문서로 쓴 레슨)을 어떻게 같이 두나? 추천: 앞은 Brian의 이해도이고, 뒤는 하위 Agent로 옮겨졌는지의 시험이다.
3. Brian 메모리를 어디 두고, Hard Stop 6을 어떻게 바꾸나? 사실 확인(서브에이전트 메모리 기능)을 먼저 한다.
4. grilling 스킬 업데이트의 모양: 질문마다 "의도와 배경" 칸, Ji 답과 Agent 판단을 쌓는 곳.
5. 원문 데이터(jsonl)를 vault 안으로 어떤 모양으로 옮기나(원문 보관, 결정 목록, 판단 패턴).
6. Hangul-1 ji판이 끝난 뒤의 순서: Collaboration Report 모양의 수정 분석 → 분류 → 가이드 v3와 실례집.

본질 점검(이 문서): 문제 = 다음 세션 Agent가 이 세션의 맥락과 Ji의 결정을 하나도 잃지 않고 1차 목적(Ji 기준에 대한 shared understanding)을 이어 가는 것. 핵심 전제 = 원문은 vault 파일과 jsonl에 다 있으니 핸드오프는 지도, 순서, 해석의 근거를 주면 된다. 출처 = Agent 판단. 따진 결과 = 그대로. 다만 요약만 넘기면 잃는 것이 생기므로 Ji 지시는 원문으로 옮겼고, 원천의 위치를 전부 적었다.


→ 닫힘(2026-12-14 최신화): 아래 재개 지시는 실행됐다. 지금 Brian의 다음 일은 [MEMORY.md](../../../../../.claude/agent-memory/brian/MEMORY.md) "지금 상태".

Brian 세션 grilling을 Round 39부터 재개한다.

1. 읽을 것(순서대로)
   - [16_handoff_Brian_세션.md](16_handoff_Brian_세션.md) 전체와 그 §0 순서.
     단, 아래는 이미 닫혔다:
     - §4-1 draft v1 기준 판 확인: 지금 Hangul-1_draft_v1.md가 Agent의 마지막 판이고 ji판 비교 기준이다.
     - §6-1 서브에이전트 메모리 사실 확인.
     - §8 첫 Round 후보: Round 36~38로 대체됐다.
   - 00_daily_worklog/261210_log/261210_log.md의 "2026-12-10 18:12 (Claude)" 항목부터 끝까지.
     Round 36~38의 질문별 의도, Agent 추천, Ji 답, 결과가 있다.
   - [.claude/skills/grilling/SKILL.md](../../../../../.claude/skills/grilling/SKILL.md)(Round 36 Q6로 바뀐 형식: 질문마다 의도·배경, 질문별 기록).

2. 정해진 것(자세한 내용은 log)
   - Brian의 역할: 하위 agent(outline, 대사, conti) 지시, 1차 검토, 이해도 지속 관리.
     Brian이 1차 검토에서 직접 고친 기록과 Ji가 제출물에서 고친 것을 둘 다 메모리에 쌓는다(R36 Q1).
   - 메모리 원천: 이 세션과 앞으로의 grilling은 원문으로, 12-04·12-05 grilling은 결정과 Ji 원문으로(R36 Q2).
   - 이해도 A(Brian의 shared understanding)는 두 부분이다.
     A-1: 기존 데이터로 출발점을 잡는다.
     A-2: B(맥락 없는 Agent가 문서로 쓴 레슨)를 이루며 쌓이는 데이터로, A-1의 체계에 따라 끌어올린다.
     그래서 1차와 2차 목적은 병행이다(R36 Q3).
   - 이해도는 예측 적중률로 잰다(잠정, Hangul-1 때 다른 관점으로도 다시 접근)(R36 Q4).
   - 순서: A-1 출발점 → ji판 전 v1 예측 → diff → 수정 분석 → 두 축 분류 → Ji 확인 → 가이드·실례집 반영 → Hangul-2 결정(잠정)(R36 Q7).
   - A-1 만드는 법: 입력, 범주 8개, 범주마다 원리·적중·빈 곳·판정, Ji 확인(R37 Q2).
   - Brian 메모리는 (a) Claude Code 공식 memory 기능과 (b) 정의 파일 매뉴얼을 둘 다 쓴다(R36 Q5).
   - auto memory는 Ji가 Desktop 앱 UI에서 켰다.

3. 열린 것
   - 사실 확인 먼저: auto memory가 실제로 켜졌는지.
     2026-12-10 20:13에 Ji 승인으로 vault .claude/settings.json에 "autoMemoryEnabled": true를 넣었다
     (사용자 설정 ~/.claude/settings.json 20행은 false 그대로, Desktop 앱 UI의 Memory는 Claude Code와 다른 기능으로 추정).
     프로젝트 설정에서 먹지 않으면 사용자 설정을 바꾸는 안을 Ji에게 올린다.
   - Round 38 Q1: Brian 메모리를 .claude/agent-memory/brian/ 한 곳에 둔다
     ([MEMORY.md](../../../../../.claude/agent-memory/brian/MEMORY.md) = 지도와 지금 상태, 하위 파일 = 원문·결정·판단 패턴·수정 기록·출발점, 매뉴얼은 [.claude/agents/brian.md](../../../../../.claude/agents/brian.md)). 답 없음.
   - Round 38 Q3: 메인 auto memory는 "오늘 마감" 때 목록을 보이고 옮김/지움/둠을 Ji가 정한다. 답 없음.
   - 그 뒤: Hard Stop 6 문구([CLAUDE.md](../../../../../CLAUDE.md), Ji 승인 필요), 원문 데이터를 옮기는 모양(원문, 결정 목록, 판단 패턴),
     Brian 정의 파일, A-1 출발점 작성.

4. 지킬 것
   - Hangul-1 ji 사본은 Ji가 끝났다고 할 때까지 열지도, 고치지도, 기록으로 모으지도 않는다.
   - grilling 질문별 기록은 Brian 메모리가 생기기 전까지 conversation_log에 남긴다.

첫 응답은 사실 확인 결과와 Round 39(R38 Q1·Q3 다시 묻기와, 그 사이 새로 열린 질문)로 시작한다.
