# 핸드오프: production_guide_v3 후속 (outline_guide 정리 절, outline 단계 역할 구분, lessons 옛 자료)

작성: 2026-12-05. 앞 세션은 production_guide_v3 끝 "검토할 것" 9개를 grilling으로 처리했다(log 2026-12-05 15:48~18:28). 이 세션은 거기서 남은 것과, 그와 연결되어 논의된 것을 이어서 한다.
이 파일은 임시다(01_inbox). 세션이 끝나면 지울지 Ji에게 묻는다.

---

## 0. 시작 전에

- CLAUDE.md를 따른다. 이 세션은 레슨 제작이 아니라 가이드와 체계 설계다. 파일을 고치기 전에 Ji의 "응"을 받고(Hard Stop 1, §6-2), 고친 뒤에는 그 변경이 닿는 곳을 찾아 보고한다(Hard Stop 5).
- 질문은 grilling 스킬로 한다. round로 묶고, 질문마다 번호, 본질 점검 줄(CLAUDE.md §6-5), 추천 답을 붙인다. 이모지와 em dash는 쓰지 않는다. Ji는 문서를 따로 찾아보지 않는다. 질문마다 지금 쓰인 문장, 문제, 안을 담아 질문만 읽고 정할 수 있게 쓴다.
- 먼저 읽는다
  - [production_guide_v3.md](../../../02_product/02_course_creation/instructions/production_guide_v3.md) 전체. 특히 §0 목표, §3, §5, 끝 "검토할 것"(남은 4개와 처리 방식)
  - [outline_guide.md](../../261214_셀프지속개선_옛가이드/outline_guide.md) 전체
  - conversation_log의 2026-12-05 항목들(15:48~). Ji의 답 원문이 있다.
- 사실(파일 수, 경로)은 직접 세고 확인한다. 이 파일의 수치를 베끼지 않는다(CLAUDE.md §7).

## 1. 이 세션이 할 일

Ji가 정한 순서다(2026-12-05).

- **A. outline_guide "정리에서 옮겨 온 것" 결정 round.** 그 절의 [확정], [열림], [재료]를 본문과 대조해 넣거나 지운다. 그 절 머리에 "본문과 부딪히는 것이 있을 수 있어 아직 본문에 넣지 않았다"고 적혀 있다.
- **B. outline 단계의 Ji와 Agent 역할 구분.** A 뒤에 한다. A의 [열림] "outline 1차의 Ji 확인 형식(§7 Ji 보고가 그 형식인지)"이 B와 바로 겹치기 때문이다. 앞 세션의 안은 §4.
- **C. lessons 옛 자료 분석과 활용 방안.** Ji가 이 세션에서 함께 하기로 했다. A·B와 독립이라 순서는 시작할 때 Ji에게 한 줄로 확인한다(추천: B 뒤). 앞 세션의 안은 §5.

## 2. 이 일의 본질 (Ji 2026-12-05, 원문)

> Ji 검수에 Ji만 판단할 수 있는 것만 남기면서, Ji 몫의 결정을 Agent가 가로채지 않게 하는 것. 그러나 Agent가 스스로 충분히 판단할 수 있는 것들 또한 있을 것임. Agent의 이런 reasoning과 설계 능력을 leverage해서 작업의 자율성을 높여주되 내가 원하는 퀄리티가 나오게 하여 이 작업이 효율적으로 돌아가게 하는 것이 본질임.

이 문장은 production_guide_v3 §0 "목표"로 들어갔다. B와 C의 판단은 이 목표에 비춘다.

## 3. 앞 세션에서 정해져 파일에 들어간 것 (다시 묻지 않는다)

- production_guide_v3
  - §0 목표.
  - 가이드 표에 display_guide·revision_guide 링크, self_check_system 행.
  - "레슨 내용의 기본 입력은 레슨 계획이다. 출처와 앞선 레슨의 확정 산출물은 그 step 가이드가 정한 때 연다."
  - step 1·2의 목적과 판별 질문을 outline_guide §5·§6 머리로 옮겼다(가이드가 생기면 옮긴다는 Ji 규칙, 2026-12-03).
  - §3 Ji 확인을 적는 모양은 레슨 계획 머리 "고칠 때"를 가리킨다.
  - §5 1-2 폴더 이름 통일, 트리에 `02_Hangul/`, 옛 문서의 archive 경로.
  - §6 "열었을 때 볼 절"(잠정).
- outline_guide
  - §5·§6 머리에 목적과 판별 질문.
  - **outline_ji 설계**(Ji 2026-12-05, 2026-12-03의 "outline_ji로 큰 틀을 잡는다"를 바꿈). outline_ji는 Ji가 전에 짠 outline이고 레슨 계획 머리의 "기록 근거"다. 그 흐름은 논리 줄의 첫 안이다. Agent는 다른 안을 짜서 비교한다. 다른 안이 더 나으면 조용히 바꾸지 않고, 1차를 더 나은 안으로 쓴 뒤 Ji 보고 맨 위에 outline_ji 줄과 나란히 놓는다. 꼭 넣을 것·피할 것은 Ji의 의도로 따르고 제안만 한다(§2 하는 법 1·3, §5 1)). input_guide 35행도 같이 고쳤다.
  - §9 첫 줄(outline_ji 큰 틀)은 정해졌으니 지웠다.
- 대사_guide_v2: [확정]에 대사 퀄리티 목표(1-1_draft_v7_FINAL 수준. 1-1은 대사만 완성, conti는 미완성), [열림]에 ji_intention 여는 때(Hangul-6 대사 작업과 병행해 이 가이드를 쓰며 정함).
- revision_guide: [열림]에 production_guide §4와 나눌 몫. 확정 지침이 아니라 작성 세션에서 수정 시나리오를 짚을 때 볼 고려사항이다(Ji 2026-12-05).
- 1-2 이름: raw(`_unmapped` 포함), lessons, production 폴더와 raw Ji draft 파일, 출처 index 엑셀 4개, 문서 경로를 모두 `2_Showing_Respect`로 통일했다. worklog, conversation_log, `_archive`, `01_inbox/_삭제할_문서`에는 옛 이름이 기록으로 남아 있다.
- 02_course_creation.md의 가이드 표는 production_guide_v3 §0을 가리키는 한 줄로 바꿨다.

## 4. B: 앞 세션의 안 (Ji 확인 전)

**Ji의 반응**: "지금 올리는 항목은 안 바꾸고 3가지 분류로 정리하자는 얘기인가?" 앞 세션 Agent의 답은 "거의 맞다. 3분류로 정리하고, 실제로 Ji에서 Agent로 넘어오는 항목이 둘, 학생 위치는 문구만 맞춘다"였다. Ji는 "outline_guide 기준(더 최신)으로 Ji에게 올리는 항목이 맞다"고 했다. A를 끝낸 뒤 A의 결과로 이 안을 다시 보고 Ji에게 묻는다.

**판별 질문(안)**: "이 판단에 Agent가 가진 것(가이드, 레슨 계획, 출처, 확인된 앞 레슨 산출물, 학생 자리에서 따라가 보기)으로 닿지 않는 것이 필요한가, 또는 Ji가 이미 정한 것을 바꾸는가?" 예면 Ji, 아니면 Agent.

| 항목 (outline_guide 자리) | 지금 | 안 |
|---|---|---|
| 확정 행이 §3-1 판별 질문에 걸림 (§3-1, §5 8) | Ji | Ji (Ji가 정한 것을 바꿈) |
| Ji가 확정한 것보다 더 나은 방향 (§1 Agent 설정) | Ji에게 제안 | Ji |
| 고치려면 Ji만 아는 것이 필요한 자리 (§8 끝) | Ji | Ji (CLAUDE.md §1-1 2의 넷) |
| 학생이 아직 안 배운 것이 필요해짐 (§3-2, §5 8) | 언제나 두 안을 Ji에게 | 필요 없는 예나 범위로 바꿔도 레슨 핵심을 잃지 않으면 Agent가 정하고 한 줄 알림. 잃으면(다른 레슨에서 미리 가르쳐야 하면) Ji. 예: Hangul-6 조사는 명사 예만 쓰는 안으로 Agent가 정했을 일 |
| 뺄 것의 행선지를 레슨 계획 행으로 넣을지 (§5 7) | 매번 Ji | 행선지는 outline 뺄 것 칸에만 쓴다. 갱신안은 "이 행이 없으면 그 레슨 outline Agent가 놓치는가?"가 예일 때만 |
| 레슨 사이 갱신안, 레슨 계획과 어긋난 곳 (§5 4, §7 보고 1) | Ji 응 | Ji 응 (CLAUDE.md §1-1 3이 고정). 한 묶음으로 응 한 번 |
| 학생 위치 (§1 역할) | "Ji가 정한다" | 문구만: 위치 판정은 Agent(§5 2) 방법), 레슨 사이 배치를 바꾸는 것만 Ji. 12-04 결정을 뒤집는 것이 아님을 Ji에게 밝힌다 |
| 고르지 않은 가장 강한 논리 줄 (§2, §7 보고 2) | 보고에 한 줄 | 그대로 |

- Ji 보고 세 칸: 1) Ji가 정할 것 2) 응만 받으면 되는 갱신안 묶음 3) Agent가 정했지만 Ji가 뒤집을 수 있는 것(한 줄씩).
- 쓰는 자리: 판별 질문은 production_guide_v3 §3에 한 줄(모든 step 공통). "넷" 문장은 둔다(CLAUDE.md §1-1 2가 "§3의 넷"을 가리킨다). 분류는 outline_guide §1 역할과 §7 Ji 보고.
- 끝나면 production_guide "검토할 것" 1을 지운다.

## 5. C: 앞 세션의 안과 Ji의 요청 (Ji 확인 전)

**Ji의 요청(원문에 가깝게)**: lessons는 제작 체계 업데이트 이전의 산출물이고 제작에 쓸 재료이기도 하다. production은 업데이트 이후의 산출물이다. 일부러 섞이지 않게 했다. lessons 중 일부는 Ji가 따로 열라고 하지 않아도 Agent가 열어 제작 재료로 써야 한다. outline_ji나 실제 draft·conti 말고도 agent_approach, 작성_prompt, edit_analysis, edit_log, listener, selfcheck 등 작업 파일이 많고, 이것들은 지금 새로 만드는 제작 시스템 설계에 쓸 수 있는 데이터다. 파일들의 성격을 구분하고(필요한지, 필요하면 어디에), 활용 방향을 잡고, 그 내용을 어디에 어떤 형식으로 남길지 제안할 것. Ji는 이 분석을 이 세션에서 하기로 했다.

**CLAUDE.md §4와의 충돌(앞 세션 분석)**
- §4: "참고용 자료는 Ji가 열라고 할 때만 연다. 지난 approach, handoff prompt, 이전 판의 edit_log·listener·selfcheck, worklog, conversation_log의 옛 항목이 여기 해당한다. Agent가 전에 어떻게 일했는지 보는 자료이지 지시가 아니다."
- outline_ji, ji_edit, golden sample 최신판은 이 목록에 없다. 충돌하지 않는다.
- approach, edit_log, listener, selfcheck는 목록에 있다. 설계 세션의 Agent가 스스로 열 수 없다. 충돌한다.
- 안: 목적으로 가른다. 레슨 제작 중에는 지금처럼 Ji가 열라고 할 때만 연다. 옛 방식이 지시로 새어 들어오는 것을 막는 것이 §4의 목적이다. 가이드나 체계를 설계하는 세션에서는 그 가이드의 맥락 [재료]가 가리키는 lessons 자료를 Ji의 말 없이 연다. 지시가 아니라 사례 데이터로 읽는다. CLAUDE.md §4에 한 문장을 더한다(Ji 응 필요).

**종류(앞 세션이 파일 이름으로 훑은 것. 내용은 아직 안 봄)**

| 종류 | 파일 이름 | 성격 | 레슨 제작 중 | 가이드 설계 때 |
|---|---|---|---|---|
| 1. Ji 재료 | outline_ji, Ji_romanization | Ji가 직접 쓴 것. 기록 근거 | 레슨 계획이 가리키면 연다 | outline_guide |
| 2. Ji 손이 닿은 판 | ji_edit, ji_edit_수정제안, draft_FINAL, golden sample 최신판 | Ji 판단이 문장에 남은 것 | golden sample 출발점일 때 | 대사_guide_v2(퀄리티 예), revision_guide |
| 3. Agent 산출물 | draft, draft_claude, conti, conti_revised·revision·script_revised, outline_agent | 옛 판 | 안 연다 | 대사_guide_v2, display_guide |
| 4. 작업 과정 | `agent_approach`, approach, `revision_approach`, `agent_edit_approach`, `작성_prompt`, 작성 계획, `handoff_prompt` | 옛 작업 방식 | 안 연다(§4) | `production_guide` 설계. 결론 일부는 [과정_기록.md](../../../02_product/02_course_creation/instructions/05_self-improve/과정_기록.md)에 있다 |
| 5. 수정 기록 | `edit_log`, `ji_analysis`, `draft_feedback`, problems | Ji 수정과 그 분석 | 안 연다 | `revision_guide`. Ji 의도 쪽은 [ji_intention_근거표](../../../02_product/02_course_creation/instructions/05_self-improve/ji_intention_근거표.md)로 상당 부분 옮겨졌다 |
| 6. 점검 기록 | listener, selfcheck | 옛 셀프 점검 결과 | 안 연다 | self_check_system |

- mp4 14개, jpg 1개는 무엇인지 몰라 분류하지 않았다. Ji에게 묻는다.
- 남기는 곳(안): `02_product/lessons/lessons.md` 폴더 index 하나에 분류를 두고(CLAUDE.md §5 폴더 index 규칙), 쓰는 가이드의 맥락 [재료]에는 한 줄 포인터만 둔다(대사_guide_v2, display_guide, revision_guide, self_check_system). production_guide §5 "옛 산출물과 섞지 않는다" 뒤에 lessons.md 포인터를 단다. 각 가이드에 같은 설명을 복사하지 않는다(CLAUDE.md §5).
- 앞 세션 Agent는 "파일 하나하나의 쓸모 판단은 각 가이드를 쓰는 세션에 맡기자"고 제안했다. 그 뒤 Ji는 "옛 자료 분석을 이 세션에서 하겠다"고 했다. 그러니 어느 깊이까지 분석할지(종류 단위인지, 파일 단위인지)를 시작할 때 Ji에게 먼저 묻는다. 분석은 근거표와 과정_기록에 이미 옮겨진 것을 다시 하지 않는다.
- 끝나면 production_guide "검토할 것" 2를 지우고 §5에 포인터를 단다.

## 6. 이 세션 밖으로 넘긴 것 (이 세션에서 하지 않는다)

- 대사 step의 ji_intention 여는 때: 대사_guide_v2 작성 때(Hangul-6 대사 작업과 병행). production_guide "검토할 것" 3.
- production_guide §4와 revision_guide의 몫: revision_guide 작성 때. "검토할 것" 4.

## 7. 끝낼 때

- production_guide_v3 "검토할 것"에서 처리된 항목은 지우고, 남은 것은 어떻게 처리하기로 했는지 남긴다(Ji 방식 2026-12-05).
- Hard Stop 5 검색 결과와 고친 곳을 보고한다.
- conversation_log에 기록한다. 이 핸드오프 파일을 지울지 Ji에게 묻는다.
