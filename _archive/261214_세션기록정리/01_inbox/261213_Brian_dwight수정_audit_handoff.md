# Brian 호출 handoff: dwight v1·v2 수정, 대사 작성 체계 audit, html 보고서 둘

작성: 2026-12-13, 메인 세션. Ji 요청: "brian호출해서 2번까지 시켜놓기 전에 Brian을 부를 때 프롬프트에 꼭 넣을 것을 포함하여 핸드오프 프롬프트 써줘." 시킬 것(Ji 원문): "1. dwight 결과물 v1, v2 피드백 및 수정본 제출 2. 메인세션과 같이 설계하고 작업한 맥락 worklog 전부 access해서 dwight draft 수정 중 재료로 대사 작성 체계 audit (brian과 dwight workflow까지도 전부 audit)해서 agent 가이드 체계 수정안 제출 (brian 자기와 dwight가 가장 잘 할 수있게) - 여기까지 완료 후 dwight 결과물 수정 보고서 html로 및 audit 보고서 html로 받아놓는다."

호출 2 고침(2026-12-13 13:10, Ji 피드백): Brian이 자기 판을 고쳐 보고, 세 작업 방식(호출 1 Brian, dwight v1·v2, 호출 2 Brian)으로 audit하고, 두 v1 가이드 초안을 낸다. 이번 호출은 vault 안 모든 자료 열람 승인. Ji 원문은 호출 2 프롬프트에 있다.

이 handoff는 [261212_Hangul-1_v2_비교또는수정_handoff.md](261212_Hangul-1_v2_비교또는수정_handoff.md)(갈래 A 비교 / B 수정)를 대신한다. Ji가 B 쪽(Brian이 dwight 판을 고침)을 v1·v2 둘 다에 고르고 audit를 더했다(2026-12-13).

## 메인 세션이 할 일

1. **부르기 전 확인**
   - 아래 "입력" 경로가 다 있는지.
   - 산출물 자리 `draft/Hangul-1_draft_v1_dwight_brian수정.md`, `draft/Hangul-1_draft_v2_dwight_brian수정.md`가 아직 없는지. 있으면 부르지 않고 Ji에게 묻는다.
   - vault 맨 위(`c:\vault\koreanwithji_vault`)에 있는지(CLAUDE.md §10).
2. **호출 1**: `brian`을 부르고 "호출 1 프롬프트" 블록을 한 글자도 바꾸지 않고 넘긴다.
3. 호출 1 보고가 오면 토씨 하나 바꾸지 않고 Ji에게 전하고, 원문을 `.claude/agent-memory/brian/reports/{YYMMDD}_Hangul-1_dwight수정_보고.md`에 저장한다. html 보고서가 생겼는지 확인한다.
4. **호출 2**: Ji가 부르라고 할 때 부른다(Ji 2026-12-13 12:57 "다 되면 나한테 보고하고 brian 바로 부르지 않는다"). 부르기 전에 호출 2 산출물 자리(아래 프롬프트 "쓰는 곳")가 비어 있는지 확인한다. 할 일 2의 대상과 기준은 Ji가 정해 프롬프트에 넣었다(Ji 2026-12-13 14:28, 14:33, 15:16). 그 밖의 프롬프트 글자는 바꾸지 않는다. 호출 1과 같은 Brian을 이어 부르지 않고 새로 부르고 "호출 2 프롬프트" 블록을 그대로 넘긴다. 호출 1에서 읽은 것이 context를 채워 audit 읽기가 잘릴 수 있어서다.
5. 호출 2 보고도 그대로 전하고 `.claude/agent-memory/brian/reports/{YYMMDD}_대사체계_audit_보고.md`에 저장한다. 산출물 넷(Brian v2 판, audit html, 가이드 초안 둘)이 생겼는지와 쓰는 곳 밖이 바뀌지 않았는지 확인한다.
6. 산출물 경로를 Ji에게 알린다. 메인은 내용을 보태거나 고치지 않는다.

배경(Brian에게는 넘기지 않는다):
- 두 dwight 판의 조건이 다르다. v1은 대사_guide_v3_초안과 옛 지시서로 썼고(2026-12-12 18:56), v2는 대사_guide_v3와 메인 세션이 쓴 지시서로 썼다(22:16, 한도로 한 번 끊겼다가 재개). v2는 범위 밖 셋을 읽었다(dwight v2 보고 §3).
- Brian은 이미 dwight 판을 보지 않고 Hangul-1을 처음부터 썼다(`draft/Hangul-1_draft_v1_brian.md`, v3 테스트 판).
- 12-05~12-12 log는 2026-12-13 하루 마감으로 [00_daily_worklog/261205_log/](../../../00_daily_worklog/261205_log/)~`261212_log/`로 옮겨졌다. 문서의 `log 날짜 시각` 표시는 전부 실제 항목으로 이어지게 맞췄다(2026-12-13 12:13).
- 열린 Ji 결정: Brian판 (a)(b)(c), dwight v2 §5(native Korean word와 외래어), Romanization 범위(outline §2 vs 레슨 계획 271행). (→ 2026-12-13 14:20 Ji 답: native 문구는 Q1 둔다, Romanization은 Q2 코스 전체에서 Hangul 섹션에서만. 레슨 계획 271행 반영 14:28.) Brian은 수정에서 이 자리를 만나면 가이드대로 다루고 Ji에게 올린다.

## 호출 1 프롬프트

```
Brian, Hangul-1 dwight 판 v1과 v2를 각각 평가하고 고쳐 줘. brian_guide §3-4 순서대로 한다.

## Ji 원문 (2026-12-13)
"1. dwight 결과물 v1, v2 피드백 및 수정본 제출"
"여기까지 완료 후 dwight 결과물 수정 보고서 html로 ... 받아놓는다."

## 입력 (레슨 폴더: 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/)
- dwight v1: draft/Hangul-1_draft_v1_dwight.md
  - 보고: .claude/agent-memory/dwight/reports/261212_Hangul-1_보고.md
  - 받은 지시서: 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/지시서/261212_Hangul-1_v2_dwight_02_대사_지시서.md
  - 그때 dwight가 받은 맥락 원문: .claude/agent-memory/dwight/reports/261212_Hangul-1_당시_맥락.md
  - 조건: 대사_guide_v3_초안 때 썼다. 평가 기준은 지금 대사_guide_v3다. 고칠 곳이 그때 기준이나 지시서에서 왔는지 같이 가린다(계획서 §3 "Brian은 Hangul-1을 지시서와 그 원문으로 판단한다").
- dwight v2: draft/Hangul-1_draft_v2_dwight.md
  - 보고: .claude/agent-memory/dwight/reports/261212_Hangul-1_v2_보고.md (머리의 메인 세션 메모는 보고가 아니다)
  - 받은 지시서: 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/지시서/261212_Hangul-1_v4_dwight_03_대사_지시서.md
  - 조건: 대사_guide_v3를 작성 기록 앞(107행)까지만 읽었다. display_guide 1~40행, Miss Vicky 34~44행, Amira Slide 43~61을 범위 밖으로 읽었다(보고 §3).
- 네 판 draft/Hangul-1_draft_v1_brian.md와 네 보고 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_v3_brian_01_보고.md: 데이터로 열어도 된다. 네 판에서 가져온 곳은 수정 주석에 "Brian v1에서"라고 적는다. Ji가 dwight 판과 네 판의 차이를 볼 수 있게 하려는 것이다.
- 나머지 기준과 입력은 brian_guide §3-1, §3-2, §3-4 2~4대로.

## 할 일
1. 메모리 갱신(§3-4 1). 2026-12-12~13에 Ji가 정한 것: 지시서는 메인 세션이 쓴다, Brian은 수정 뒤 매번 지시서 개선 제안을 올린다, dwight v2가 나왔다, 12-05~12-12 log가 worklog로 옮겨졌다.
2. 판마다(v1 먼저, 그다음 v2) 예측 목록을 고치기 전에 .claude/agent-memory/brian/revisions/Hangul-1/에 남긴다(§3-4 5, D-261212-5).
3. 판마다 피드백과 수정본.
   - 수정본: draft/Hangul-1_draft_v1_dwight_brian수정.md, draft/Hangul-1_draft_v2_dwight_brian수정.md. 고친 곳마다 수정 의도 주석. (이름이 brian_guide §3-4 6의 {L}_draft_vN_brian과 다른 것은 Hangul-1_draft_v1_brian.md가 이미 네 처음부터 쓴 판이라서다. 이름 규칙 개선은 호출 2에서 안으로 낸다.)
   - 피드백: 같은 기준(대사_guide_v3)으로 그 판이 어디서 잘했고 어디서 빗나갔는지, 원인이 기준 문서인지 dwight의 길(정의, dwight_guide, 지시서)인지(§3-4 8).
   - 두 dwight 보고의 §5(Ji에게 올릴 것)와 §7(가이드에서 걸린 곳)은 항목마다 수정에서 다룬다(§3-4 2).
4. §3-4 7 두 v1 가이드(revision_guide_v1, self_check_system_v1)는 brian_guide대로 고치면서 쓴다(Ji 2026-12-12 grilling Round 3 승인).
5. 지시서 개선 제안(§3-4 8): v1·v2 지시서를 견주어 다음 레슨 지시서에서 바꿀 것. 고치지 않고 보고에 붙인다.
6. html 보고서 하나: 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261213_Hangul-1_v5_v6_brian_보고.html
   - 읽는 사람은 Ji다. brian.md "Ji와 소통하는 법"을 따른다(결론 먼저, 한국어, 이모지·em dash 없음).
   - 담을 것: 결론, 판마다 의도가 이뤄진 곳, 고친 곳 표(자리, 전, 후, 이유, 기준 줄), 피드백(잘한 곳, 빗나간 곳과 원인), 예측 목록 위치, 두 dwight 보고 §5·§7을 어떻게 다뤘나, 두 v1 가이드에 무엇을 썼나, 지시서 개선 제안, Ji에게 올릴 판단(production_guide_v3 §3 형식).
   - 한 파일로 열리게(외부 파일 없이) 쓴다. 판정사례표_보고서.py가 덮어쓰는 이름(261211_이해도_A-1.html)과 겹치지 않게 위 이름을 쓴다.

## 열지 않는 것
- _archive/ 전부(_archive/261212_Hangul_draft/ 포함), outline_ji, 잠정목록(D-261212-3). 대사 판단은 brian_guide §5대로 dwight_guide §6과 같은 길이다.
- 00_daily_worklog/와 conversation_log는 이번 호출에서는 열지 않는다. 호출 2에서 연다.

## 쓰지 않는 것
- dwight 판, 네 v1 brian 판, outline, 레슨 계획, 대사_guide_v3, production_guide_v3, dwight 정의·dwight_guide·dwight 메모리, CLAUDE.md는 고치지 않는다. 레슨 계획 상태 칸에 Ji 확인을 적지 않는다.
- 쓰는 곳은 위 수정본 둘, revisions/Hangul-1/, 두 v1 가이드(§3-4 7), 네 메모리, html 보고서 하나뿐이다.

## 보고 (메인 세션이 토씨 그대로 Ji에게 전한다. brian.md "Ji와 소통하는 법" 모양)
brian_guide §3-4 10의 항목을 짧게, 그리고 html 경로. 판단마다 본질 점검 줄(CLAUDE.md §6-5).
```

## 호출 2 프롬프트

```
Brian, 네 가지를 순서대로 해 줘. (1) 네가 처음부터 쓴 Hangul-1 판을 가진 것을 다 동원해 고쳐 본다. (2) Ji가 지정한 호출 1 작업물에 대해, 호출 1에서 네가 한 평가를 Ji가 지정한 기준으로 다시 점검한다. (3) 호출 1의 너, dwight v1·v2, 이번 호출의 네가 일한 방식을 견주어 최적의 대사 제작 체계를 audit하고 개선안을 낸다. (4) 그 audit로 네가 생각하는 최적의 revision_guide_v1과 self_check_system_v1 초안을 낸다. 체계 문서(가이드, 정의, CLAUDE.md, hook)는 고치지 않고 안과 초안만 낸다.

## Ji 원문 (2026-12-13)
처음 요청: "2. 메인세션과 같이 설계하고 작업한 맥락 worklog 전부 access해서 dwight draft 수정 중 재료로 대사 작성 체계 audit (brian과 dwight workflow까지도 전부 audit)해서 agent 가이드 체계 수정안 제출 (brian 자기와 dwight가 가장 잘 할 수있게)" "여기까지 완료 후 ... audit 보고서 html로 받아놓는다."
호출 1 뒤 고친 요청:
"- brian이 자기가 직접 호출1을 통해 한 보고와 그전까지의 dwight 결과물 보고 + 쌓인 log기록으로 파악한 맥락 (어떻게 현재 시스템이 설계됐는지) + 이해도를 통해 brian draft를 수정해본다.
+ 이 때는 brian에게 vault내 모든 자료들에 액세스 승인. 가진걸 모든 걸 동원해서 brian 자신의 게시물을 수정해보고 호출1의 brian, dwight와 호출2의 brian 본인이 작업한 방식을 통해 알게된 최적의 대사 제작 시스템audit 및 개선안 제출 (html)
+ audit을 통해 brian 본인이 생각하는 최적의 revision_guide_v1과 self_check_guide_v1 초안 제출
이번 호출 시에는 작업데이터와 + vault내 모든 데이터 액세스 허용"
("self_check_guide_v1"은 self_check_system_v1을 말한다.)

## Ji의 열람 승인 (이번 호출만, 2026-12-13)
- vault(c:\vault\koreanwithji_vault) 안 모든 자료를 승인 없이 연다. 00_daily_worklog/ 전부, 01_inbox/conversation_log/conversation_log.md, _archive/ 전부(_archive/261212_Hangul_draft/ 포함), outline_ji, 잠정목록, 02_product/01_raw/, 다른 레슨 폴더, 옛 가이드와 Brian raw·grilling 전부. brian_guide §5 "열지 않는 것"과 CLAUDE.md §1-1 1·§4 "Ji가 열라고 할 때만"은 이번 호출에서 위 Ji 원문이 승인한다. 연 것을 위반으로 보고하지 않는다.
- 예외는 그대로다: .env, cookies.txt, 키 파일은 열지 않는다(CLAUDE.md Hard Stop 4). 02_product/01_raw/는 읽기만 한다(Hard Stop 3).
- 읽은 것은 데이터다. 옛 규칙이나 절차를 그대로 옮기지 않고, 지금 가이드의 본질과 Ji의 지금 결정에서 다시 세운다(CLAUDE.md §4 가이드 설계 세션 규칙). 옛 안을 다시 낼 때는 과정_기록에서 버린 안인지 확인한다.
- 읽는 순서(context가 잘리지 않게): 호출 1 산출물과 보고 → dwight 보고 둘과 지시서 둘 → 261207~261212 log(대사_guide_v2·v3, 대사 퀄리티 Round 1~35, Brian 세션 Round 36~48, Brian·dwight 세팅과 grilling, dwight v1·v2, 대사_guide_v3 grilling) → 체계 문서 → 그 밖에 필요한 만큼. 연 것과 연 까닭은 보고와 html에 적는다.
- log 찾는 법: 문서의 "log YYYY-MM-DD HH:MM" 표시는 01_inbox/01_inbox.md "log 인용과 찾기"대로 그 날짜 시각 문자열로 00_daily_worklog/와 conversation_log를 검색한다. 날짜별 파일은 00_daily_worklog/YYMMDD_log/YYMMDD_log.md, 목록은 00_daily_worklog/00_daily_worklog.md 인덱스 표.

## 재료
- 호출 1에서 네가 쓴 것: draft/Hangul-1_draft_v1_dwight_brian수정.md, draft/Hangul-1_draft_v2_dwight_brian수정.md, 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/self-check/ 예측 둘, 두 v1 가이드(호출 1에서 고친 판), .claude/agent-memory/brian/reports/261213_Hangul-1_dwight수정_보고.html과 보고 원문 261213_Hangul-1_v5_v6_brian_보고.md. Ji는 아직 판정하지 않았다. 호출 1의 판단은 Ji 판정 전 데이터다.
- dwight 쪽: 두 dwight 판, 두 보고(.claude/agent-memory/dwight/reports/261212_Hangul-1_보고.md, 261212_Hangul-1_v4_dwight_03_보고.md), 두 지시서(for_dwight/), 당시 맥락 원문, dwight 정의·dwight_guide·dwight MEMORY.
- 네 판과 보고: draft/Hangul-1_draft_v1_brian.md, 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_v3_brian_01_보고.md.
- 체계 문서: CLAUDE.md, production_guide_v3, 대사_guide_v3(작성 기록 포함), revision_guide_v1, self_check_system_v1, ji_intention, ji_intention_근거표, .claude/agents/brian.md·dwight.md, brian_guide, 두 MEMORY, hook(.claude/hooks/와 .claude/settings.json, 읽기만), 02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/261212_brian_dwight_계획.md, 과정_기록.md.
(레슨 폴더: 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/)

## 할 일
1. **네 판 고쳐 보기.**
   - 메모리 갱신(brian_guide §3-4 1): 호출 1 결과, Ji가 호출 2를 고쳐 정한 것(이 프롬프트).
   - 고치기 전에 예측 목록을 .claude/agent-memory/brian/revisions/Hangul-1/261213_v1_brian_예측.md에 남긴다(D-261212-5).
   - 새 판: draft/Hangul-1_draft_v2_brian.md. Hangul-1_draft_v1_brian.md는 고치지 않는다. 고친 곳마다 수정 의도 주석. 주석 ID는 호출 1의 V1-, V2-와 겹치지 않게 정한다.
   - 쓰는 재료는 호출 1 보고, dwight 보고들, log로 파악한 맥락(지금 체계가 어떻게, 왜 이렇게 설계됐나), 네 이해도 전부. 고친 곳마다 무엇을 근거로 고쳤는지(기준 줄, log 날짜 시각, 호출 1 ID, dwight판의 어느 자리) 주석에 적는다. dwight판에서 가져온 곳은 "dwight v1에서"/"dwight v2에서"라고 적는다.
   - 호출 1 보고 Q1~Q5에 대한 Ji 답(2026-12-13, 원문): "Q1. 둔다 / Q2. Numbers에도 안 쓸거다. romanization이 쓰이는 곳은 전체 코스중에 Hangul section하나뿐이다. / Q3. 둔다 / Q4. 추천대로 / Q5. 이것 메인세션이 찾아서 보고하도록". 그 자리는 Ji 답대로 쓰고 주석에 "Q번호 Ji 답"이라고 적는다. Q2: 섹션 순서는 Hangul, Numbers, Level 1~12다(레슨 계획 271행). Q4는 Ji가 답을 고쳤다(2026-12-13 14:28, 원문): "2차 호출 때 1차 호출 때 brian의 수정작업물을 대상으로 자기의 평가를 재점검해서 이번 audit 때 어떻게 improve할 수 있는지 본질에 맞게 고민하고 다양한 관점에서 접근한다. 어떤 작업물을 평가하라는지는 Ji가 메인세션을 통해 전달해줄 것." 이어 Ji가 brian_guide §3-2를 "평가 기준은 최신 기준으로 한다"로 고치게 했다(2026-12-13 14:33, 메인 세션이 고침. 목표·본질·여러 관점과, 어떤 작업물을 어떤 기준으로 평가할지는 Ji가 메인 세션을 통해 전한다는 줄도 같이 들어감). 재점검은 아래 할 일 2에서 한다. Q2는 레슨 계획 271행에 반영됐다(Romanization은 코스 전체에서 Hangul 섹션에서만). Q5는 메인 세션이 이미 고쳤다(production_guide_v3 15·25·28·30·118·119·139·194행, ji_intention 97행. log 2026-12-13 14:20). 고친 곳은 audit 재료로 본다.
   - 이 판을 쓰는 동안 네가 어떻게 일했는지(무엇을 언제 읽었나, 어디서 막혔나, 무엇이 판단을 바꿨나)를 .claude/agent-memory/brian/revisions/Hangul-1/261213_v2_brian_작업기록.md에 기록한다. 할 일 1~4의 단계가 끝날 때마다 덧붙인다. context가 중간에 잘려도 그때까지 한 일이 (3)의 재료로 남게 하려는 것이다.
2. **호출 1 평가 재점검.**
   - 대상과 평가 기준(Ji 지정, 메인 세션이 전함): Ji 지정(2026-12-13 15:16): 대상은 v1·v2 수정본(draft/Hangul-1_draft_v1_dwight_brian수정.md, draft/Hangul-1_draft_v2_dwight_brian수정.md)의 고친 곳(V1-01~19, V2-01~12)과 두고 본 곳(N1~N15, M1~M18) 전부. 기준은 brian_guide §3-2의 최신 기준(대사_guide_v3, Hangul-1 outline과 레슨 계획의 지금 판, Ji 최신 결정: 호출 1 Q1~Q3 답과 Romanization은 Hangul 섹션에서만).
   - 호출 1에서 네가 그 작업물에 내린 평가(고친 곳, 두고 본 곳, 원인 갈래, 확신, 평가 기준)를 지금 아는 것 전부(log 맥락, 이번 판 쓰기 경험)로 다시 본다. 무엇이 맞았고 무엇이 빗나갔을 수 있는지, 왜 그렇게 평가했는지.
   - 그 평가 방식을 어떻게 improve할지 본질(Ji가 원하는 대사가 나오게 하는 것)에 맞게 고민한다. 한 관점에 머물지 않는다. 예: 학생이 듣는 자리, Ji가 판정하는 자리, dwight가 다음 판을 쓰는 자리, 평가 기준(그때 기준과 지금 기준), 셈과 예측 방식.
   - 호출 1 산출물은 고치지 않는다. 재점검 결과는 (3) audit와 (4) 가이드 초안의 재료다.
3. **audit와 개선안.**
   - 지금 체계 지도: 대사 한 편이 나오기까지 누가 무엇을 어떤 순서로 읽고 쓰나(메인 세션 지시서 → dwight → Brian 수정 → Ji 판정), 각 단계가 기대는 문서.
   - 세 작업 방식 견주기: 호출 1의 너(dwight판 수정), dwight v1·v2(지시서로 처음부터), 호출 2의 너(vault 전부를 열고 네 판 수정). 같은 레슨에서 무엇이 결과를 좋게 했고 무엇이 막았나. 결과 차이를 한 원인에 몰아 말할 수 없으면 그렇게 적는다.
   - 체계의 어디가 Brian과 dwight가 가장 잘 하는 것을 막는지. 볼 것: 기준 문서의 빈 곳과 겹침, 정의·guide·지시서·MEMORY의 역할 나눔, 읽는 범위와 열지 않는 것(이번 전부 열람이 무엇을 바꿨나 포함), 이름 규칙(수정본 파일 이름 포함), 셀프 검토와 보고 틀, hook, 메인 세션의 몫, Ji 확인 자리.
   - 수정안: 문제마다 근거(log 날짜 시각, 파일과 행), 고칠 파일과 자리, 고칠 문장 안, 기대 효과, 과정_기록에서 이미 해 보고 버린 안이 아닌지 확인. 사례마다 규칙을 늘리지 않고 공통 원인 하나와 판별 질문으로 쓴다(CLAUDE.md §6-1). 우선순위를 붙인다.
4. **두 가이드 초안.** audit에서 나온 네 최적안으로 쓴다. 지금 두 v1 가이드는 고치지 않고 새 파일로 낸다.
   - _archive/261221_harness정리/dot_claude/agent-memory/brian/reports/261213_revision_guide_v1_Brian초안.md
   - _archive/261221_harness정리/dot_claude/agent-memory/brian/reports/261213_self_check_system_v1_Brian초안.md
   - 각 초안 머리에 지금 v1과 무엇이 다른지, 그 까닭(audit 항목 번호)을 적는다. Ji가 정한 것([확정])은 빼지 않는다. 바꾸자는 것이 있으면 바꾸지 말고 "Ji가 정할 것"으로 올린다.
5. **html 보고서 하나**: _archive/261221_harness정리/dot_claude/agent-memory/brian/reports/261213_대사체계_audit_보고.html
   - 읽는 사람은 Ji다. brian.md "Ji와 소통하는 법"(결론 먼저, 한국어, 이모지·em dash 없음). 한 파일로 열리게(외부 파일 없이).
   - 담을 것: 결론과 가장 먼저 고칠 셋, 네 v2 판에서 고친 곳 표(자리, 전, 후, 이유, 근거), 호출 1 평가 재점검(대상, 다시 본 평가, 맞음과 빗나갔을 수 있는 곳, 평가 방식 개선안), 세 작업 방식 견주기, 지금 체계 지도, 문제와 근거, 수정안 표(우선순위, 파일, 자리, 안, 근거, 과정_기록 확인), 두 가이드 초안 요약과 지금 v1과의 차이, 연 것(날짜 범위와 파일), Ji가 정할 것(production_guide_v3 §3 형식, 번호·의도·추천).

## 쓰는 곳 (이것뿐이다)
- draft/Hangul-1_draft_v2_brian.md, revisions/Hangul-1/261213_v1_brian_예측.md, revisions/Hangul-1/261213_v2_brian_작업기록.md, 가이드 초안 둘, html 보고서 하나, 네 메모리.
- 쓰지 않는 것: 지금 두 v1 가이드, 가이드·정의·dwight 파일, CLAUDE.md, hook, settings, 다른 레슨 산출물, 호출 1 산출물, Hangul-1_draft_v3_brian_01.md, 레슨 계획(상태 칸 포함), 02_product/01_raw/.

## 보고 (메인 세션이 토씨 그대로 Ji에게 전한다. brian.md "Ji와 소통하는 법" 모양)
결론, 네 v2 판에서 크게 바뀐 것, 호출 1 평가 재점검의 핵심, 가장 먼저 고칠 셋, 두 가이드 초안의 핵심 차이, 연 것(날짜 범위와 파일), Ji가 정할 것, 산출물 경로. 판단마다 본질 점검 줄(CLAUDE.md §6-5).
```
