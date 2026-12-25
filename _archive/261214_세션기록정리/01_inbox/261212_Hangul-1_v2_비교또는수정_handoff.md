# 다음 세션 handoff: Hangul-1 dwight v2를 Brian판과 비교할까, Brian이 고칠까

작성: 2026-12-12 23:5x, 메인 세션. Ji 요청: "dwight 결과물 나오면 dwight v2랑 brian v2를 비교 혹은 brian이 dwight v2를 직접 수정해보는 세션 핸드오프 써줘 (핸드오프 내에는 이 두 가지의 장단점을 비교분석해보라는 내용도 포함해줘)"

Ji가 말한 "brian v2"는 아직 없는 파일이다. 이 handoff에서는 Brian이 처음부터 쓴 판 [Hangul-1_draft_v3_brian_01.md](../../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v3_brian_01.md)로 읽었다. Brian이 dwight v2를 고친 판은 갈래 B에서 새로 생기고, 이름은 [Hangul-1_draft_v7_brian_04.md](../../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v7_brian_04.md)다(brian_guide §3-4 6의 `{L}_draft_vN_brian`).

## 0. 파일

레슨 폴더: [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/](../../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/)

| 무엇 | 경로 |
|---|---|
| dwight v2 (이번 대상) | `draft/Hangul-1_draft_v2_dwight.md` |
| dwight v2 보고 원문 | `.claude/agent-memory/dwight/reports/261212_Hangul-1_v2_보고.md` |
| dwight v2 지시서 | [261212_Hangul-1_v4_dwight_03_대사_지시서.md](../../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/지시서/261212_Hangul-1_v4_dwight_03_대사_지시서.md) |
| Brian판 (처음부터 씀, v3 테스트) | `draft/Hangul-1_draft_v1_brian.md` |
| Brian 보고 원문 | [261212_Hangul-1_v3_brian_01_보고.md](../../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_v3_brian_01_보고.md) |
| Brian판 호출 프롬프트 | [261212_Brian_Hangul-1_handoff.md](261212_Brian_Hangul-1_handoff.md) |
| Brian 일 순서 | [.claude/agent-memory/brian/brian_guide.md §3-4](<../../../.claude/agent-memory/brian/brian_guide.md#3. 작업 카드>) (dwight판 수정) |
| 흐름과 Ji가 정한 것 | [261212_brian_dwight_계획.md](../../../02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/261212_brian_dwight_계획.md) |

## 1. 메인 세션이 할 일

1. **확인**: 위 표의 파일이 다 있는지. `draft/Hangul-1_draft_v2_brian.md`가 아직 없는지(있으면 멈추고 Ji에게 묻는다).
2. **두 갈래의 장단점을 비교 분석해 Ji에게 올린다.** 아래 §2의 축으로 따지고, 추천 하나를 붙인다. 둘을 순서로 잇는 안(예: A 먼저, 그 뒤 B)이 더 낫다고 보면 그것도 갈래로 올린다. 형식은 CLAUDE.md §3 질문 행(번호, 의도, 추천)과 §6-5 본질 점검 줄.
   - 분석에 필요한 만큼 두 보고 원문을 읽는다. 두 대사 본문은 갈래 A를 메인이 맡을 때만 전부 읽는다.
3. **Ji가 고르면** 그 갈래를 한다. §3의 Ji 결정 자리(`[[...]]`)를 Ji 답으로 채우고, 그 밖의 프롬프트 글자는 바꾸지 않는다.
4. **Brian을 부를 때**: vault 맨 위(`c:\vault\koreanwithji_vault`)에서 부른다(CLAUDE.md §10). Brian 보고는 토씨 하나 바꾸지 않고 Ji에게 전하고, 원문을 `.claude/agent-memory/brian/reports/{YYMMDD}_Hangul-1_{갈래}_보고.md`에 저장한다. 메인 메모는 보고 위에 따로 붙인다.
5. **남은 Ji 결정은 그대로 둔다.** §4의 열린 것은 이번 갈래 결과와 같이 다시 올린다. 이 세션에서 Ji가 답하지 않았다.

## 2. 장단점을 따질 축 (분석은 다음 세션이 한다)

갈래 A = dwight v2와 Brian판(v1 brian)을 비교한다. 갈래 B = Brian이 dwight v2를 고친다(brian_guide §3-4).

먼저 이 비교가 무엇을 위해 있는지 한 문장으로 잡고 시작한다. 근거 문서: 대사_guide_v3 §0(완료 조건 B), 계획서 §0·§2·§3, 앞 handoff의 배경("이번 판은 대사_guide_v3를 재는 테스트다").

1. **무엇을 재나.**
   - A는 대사_guide_v3 자체를 잰다. 같은 가이드로 두 agent가 따로 썼을 때 같은 자리에서 걸리는지 본다. 앞 handoff가 정한 이번 테스트의 목적이다.
   - B는 계획서가 정한 생산 라인(dwight 초안 → Brian 수정)을 실제로 돌린다. 예측 목록(D-261212-5)으로 Brian 이해도를 셀 데이터, 수정 데이터, 지시서 개선 제안(Ji 2026-12-12 22:03)이 나온다. 완료 조건 B("Brian이 고친 판에서 Ji가 고칠 곳이 취향 수준뿐")를 재려면 이 판이 있어야 한다.
2. **B의 오염.** Brian은 이미 Hangul-1을 직접 썼다. 고칠 때 dwight 판을 자기 판 쪽으로 당길 수 있다. Brian이 v1 brian을 열어도 되는지는 Ji가 정한다(§3 B의 `[[B1]]`).
3. **A는 누가 비교하나.** Brian이 하면 자기 판을 평가하게 된다. 메인 세션이 하면 Ji 기준 이해도(Brian 데이터)가 빠진다. Ji가 직접 두 판을 읽는 길도 있다. 누가 할지 이름을 박아 올린다(§3 A의 `[[A1]]`).
4. **B의 부수 효과.** brian_guide §3-4 7은 수정하면서 `instructions/revision_guide_v1.md`와 `self_check_system_v1.md`를 덮어쓴다. 이번에 그것까지 할지 정한다(§3 B의 `[[B2]]`).
5. **Ji의 검토 부담.** A는 Ji가 비교 결과(와 필요하면 두 판)를 본다. B는 Ji가 dwight 판, Brian 수정본, 예측 목록을 본다. 어느 쪽이 Ji의 판정 한 번으로 더 많은 것을 정하게 하나.
6. **다음에 쓰이는 곳.** 결과가 대사_guide v4 재료, dwight_guide·지시서 개선, Brian 이해도 셈, 두 v1 가이드 중 어디로 가나.

### 분석에 넣을 사실 (판단 없이 사실만)

- **조건이 같지 않다.**
  - Brian은 대사_guide_v3를 작성 기록까지 전부 보았고, production_guide_v3 §5(142~173행)를 지시 범위 밖으로 열었다(Brian 보고).
  - dwight는 v3를 작성 기록 앞(107행)까지만 열었다. 대신 범위 밖으로 셋을 읽었다: display_guide 1~40행([열림]·[재료] 포함), Miss Vicky 34~44행(허용 26~33행), Amira grep에 같이 실린 Slide 43~61. 대사에는 쓰지 않았다고 한다(dwight 보고 §3).
  - 모델이 다르다: Brian은 opus, dwight는 sonnet(각 정의 파일 4행).
- **같은 자리에서 걸린 곳 하나**: native Korean word 정의. Brian 보고의 (b), dwight 보고 §5. outline v2의 "Sino-Korean word가 아닌 단어"를 둘 다 그대로 쓰지 않았다.
- **분량** (메인 세션이 같은 규칙으로 셈: HTML 주석, `(화면: ...)`, `#` 제목 줄 뺌, 2026-12-12): dwight v2 999단어, Brian v1 1,349단어. 두 보고의 자기 셈(981, 1,188)과 다르다. 셈 규칙이 달라서로 보인다(추정). 비교에는 같은 규칙의 셈을 쓴다.
- **두 파일 모두 em dash, en dash, curly quote 0** (메인 세션 확인, 2026-12-12).
- **dwight 호출이 한 번 끊겼다.** 사용량 한도로 마지막 점검 직전에 멈췄고, 메인이 이어서 하라고 보내 재개했다. draft 파일은 22:26 뒤 바뀌지 않았다. 보고 첫 줄 "끊기지 않았고"는 사실과 다르다(보고 파일 머리 메모).

## 3. 갈래별 프롬프트

### 갈래 A: 비교

`[[A1]]` 누가 비교하나: 메인 세션 / Brian / Ji 직접. 메인 세션이면 아래 블록 없이 메인이 같은 항목으로 비교표를 만들어 Ji에게 올린다. Brian이면 아래 블록을 넘긴다.

```
Brian, Hangul-1의 두 대사 판을 대사_guide_v3로 비교해 줘. 고치지 않는다.

## Ji 원문 (2026-12-12)
"dwight 결과물 나오면 dwight v2랑 brian v2를 비교 혹은 brian이 dwight v2를 직접 수정해보는 세션 핸드오프 써줘"
Ji가 이번에 고른 것: 비교 (갈래 A).

## 두 판
- dwight v2: 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v4_dwight_03.md
- Brian판: 같은 폴더 Hangul-1_draft_v3_brian_01.md (네가 dwight판을 보지 않고 처음부터 쓴 판)
- dwight 보고: .claude/agent-memory/dwight/reports/261212_Hangul-1_v2_보고.md
- 네 보고: 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261212_Hangul-1_v3_brian_01_보고.md

## 먼저 밝힐 것
- 네가 쓴 판을 네가 평가한다. 보고 첫머리에 이 점과, 그 치우침을 어떻게 막았는지 한 줄.
- 조건 차이: 너는 v3 작성 기록까지 보았고, dwight는 107행까지만 보았다. dwight는 display_guide 1~40행, Miss Vicky 34~44행, Amira Slide 43~61을 범위 밖으로 읽었다(dwight 보고 §3). 모델도 다르다(opus, sonnet).

## 할 일
1. 같은 자리에서 걸린 곳: 두 판이 같은 데서 가이드와 다르게 가거나 Ji 판단을 올린 곳. 자리마다 그 원인이 대사_guide_v3의 빈 곳인지, outline이나 레슨 계획인지.
2. 다르게 간 곳: outline 부분(3-1~3-8)마다 두 판이 어떻게 달랐고, 대사_guide_v3 §1의 목적(학생이 한 번 듣고 outline이 정한 이해를 그 흐름대로 얻음)에 어느 쪽이 더 맞는지와 근거(v3 줄).
3. 분량: 같은 규칙으로 직접 센 단어 수 둘과 셈 규칙.
4. 가이드 개선 안: 차이가 기준 문서(대사_guide_v3)에서 왔는지, dwight의 길(dwight 정의, dwight_guide, 지시서)에서 왔는지 가르고, 고칠 안을 붙인다(brian_guide §3-4 8). 지시서 개선 제안을 따로 한 덩어리로. 고치지 않는다.

## 열지 않는 것
- draft/Hangul-1_draft_v1_dwight.md, 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/지시서/261212_Hangul-1_v2_dwight_02_대사_지시서.md (v1용 옛 지시서)
- _archive/ 전부, outline_ji

## 쓰지 않는 것
- 두 대사 파일, 레슨 계획, 가이드, 두 v1 가이드를 고치지 않는다. 레슨 계획 상태 칸에 Ji 확인을 적지 않는다.

## 보고 (메인 세션이 토씨 그대로 Ji에게 전한다. brian.md "Ji와 소통하는 법" 모양)
위 할 일 1~4 순서. Ji에게 올릴 판단은 production_guide_v3 §3 형식, 판단마다 본질 점검 줄(CLAUDE.md §6-5).
```

### 갈래 B: Brian이 dwight v2를 고침

`[[B1]]` Brian이 자기 판 v1 brian을 열어도 되나: 열지 않음 / 엶.
`[[B2]]` brian_guide §3-4 7(두 v1 가이드 덮어쓰기)을 이번에 하나: 함 / 하지 않음.

```
Brian, brian_guide §3-4대로 Hangul-1 dwight v2를 고쳐 줘.

## Ji 원문 (2026-12-12)
"dwight 결과물 나오면 dwight v2랑 brian v2를 비교 혹은 brian이 dwight v2를 직접 수정해보는 세션 핸드오프 써줘"
Ji가 이번에 고른 것: Brian이 dwight v2를 고침 (갈래 B).

## 입력
- dwight판: 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_v4_dwight_03.md
- dwight 보고: .claude/agent-memory/dwight/reports/261212_Hangul-1_v2_보고.md (머리의 메인 세션 메모는 보고가 아니다)
- dwight가 받은 지시서: 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/지시서/261212_Hangul-1_v4_dwight_03_대사_지시서.md (지시서 개선 제안의 근거로 읽는다)
- 네 판 Hangul-1_draft_v3_brian_01.md: [[B1]]
- 나머지는 brian_guide §3-1, §3-2, §3-4 2~4대로.

## 이번 호출에서 정한 것
- brian_guide §3-4 7 (두 v1 가이드): [[B2]]
- 예측 목록은 dwight판을 본 뒤 고치기 전에 .claude/agent-memory/brian/revisions/Hangul-1/에 남긴다(§3-4 5, D-261212-5).
- 조건 차이를 알고 고친다: dwight는 대사_guide_v3를 작성 기록 앞(107행)까지만 보았고, display_guide 1~40행, Miss Vicky 34~44행, Amira Slide 43~61을 범위 밖으로 읽었다(dwight 보고 §3).

## 산출물
- draft/Hangul-1_draft_v2_brian.md (고친 곳마다 수정 의도 주석)
- revisions/Hangul-1/ 예측 목록

## 열지 않는 것
- draft/Hangul-1_draft_v1_dwight.md, 02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/지시서/261212_Hangul-1_v2_dwight_02_대사_지시서.md (v1용 옛 지시서)
- _archive/ 전부, outline_ji

## 보고 (메인 세션이 토씨 그대로 Ji에게 전한다)
brian_guide §3-4 10 모양. 지시서 개선 제안(§3-4 8)을 따로 한 덩어리로. 판단마다 본질 점검 줄(CLAUDE.md §6-5).
```

## 4. 열린 것 (Ji 답 전)

- Brian판의 Ji 판단 셋: (a) 화면 Romanization 철자, (b) native Korean word 정의, (c) 3-6 문장(Brian 보고 6번).
- dwight 보고 §5: native Korean word 정의와 외래어 처리. Brian (b)와 같은 자리다.
- Romanization 범위: outline §2·3-4는 "Hangul 섹션에서만", 코스 공통 표 271행은 Numbers 섹션도 쓴다고 적는다(dwight 보고 §7). 레슨 계획 공통 표와 outline 사이의 어긋남이라 Hard Stop 5대로 고칠 안을 붙여 올린다.
