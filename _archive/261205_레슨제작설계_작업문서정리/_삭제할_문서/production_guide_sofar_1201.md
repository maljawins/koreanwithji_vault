# production_guide v3 설계 인터뷰 기록 (2026-12-01 세션, 3라운드 질문까지)

상태: 설계 진행 중. 3라운드 질문(Q15~Q19)에 Ji가 아직 답하지 않았다. 파일 작성(`production_guide` 본문)은 설계가 끝나고 Ji가 "공유된 이해에 도달했다"고 확인한 뒤에 한다.
대상: 내일 이 인터뷰를 이어 갈 Ji와 Agent.
출발 지시: [production_guide_v3_작업_prompt.md](production_guide_v3_작업_prompt.md). 진행 방식(grilling, 사실 확인은 Agent가, 파일은 설계 확정 뒤)과 끝나는 조건은 그 파일 §6, §7에 있다.
이 세션의 conversation_log 항목: 2026-12-01 23:35, 23:55, 2026-12-02 00:10, 그리고 이 문서를 만든 항목.

---

## 0. 이어서 할 때 먼저 할 일

1. CLAUDE.md, [production_guide_v3_작업_prompt.md](production_guide_v3_작업_prompt.md), 이 문서를 읽는다.
2. 이 문서 §5의 3라운드 질문(Q15~Q19)을 Ji에게 다시 보이고 답을 받는다. 질문 원문은 §5에 그대로 있다.
3. 답에 따라 4라운드를 연다(§6).
4. 질문 형식: grilling 스킬. 이모지는 쓰지 않는다(CLAUDE.md §3). 번호와 추천 답을 붙이고, "응"이면 추천 답으로 확정한다.
5. 이 세션에서는 production_guide 말고 다른 문서를 고치지 않는다(작업 prompt §1). CLAUDE.md 갱신 거리는 §7에 모아 두고 끝에 보고만 한다.

---

## 1. 이 세션에서 읽은 자료

- [_archive/261201_대사_프로세스_update/instructions/production_guide_v2.md](../../261201_대사_프로세스_update/instructions/production_guide_v2.md) (옛 판 전체)
- [_archive/261201_대사_프로세스_update/instructions/대사_guide_v1.md](../../261201_대사_프로세스_update/instructions/대사_guide_v1.md)
- [대사_guide_v2.md](../../261214_셀프지속개선_옛가이드/대사_guide_v2.md) (백업 절, 메모 둘)
- [ji_intention.md](../../../02_product/02_course_creation/instructions/05_self-improve/ji_intention.md)
- [ji_intention_근거표.md](../../../02_product/02_course_creation/instructions/05_self-improve/ji_intention_근거표.md) (작업 prompt §5에서 Ji가 열어도 된다고 지시함)
- [.claude/skills/grilling/SKILL.md](../../../.claude/skills/grilling/SKILL.md)

---

## 2. Agent가 확인한 사실 (Ji에게 묻지 않고 직접 확인한 것)

- 근거표에 confirm, 집필 기준 요약, lesson_topic 관련 사건은 0건이다.
- `02_product/lessons` 아래 `*_confirm.md` 파일은 0개다. 옛 Step 1~3(주제 시트, confirm, 인터뷰)은 실제로 돈 적이 없다.
- 1-2 판 폴더는 `after_대사_guide/` 아래 v1~v10, 10개 폴더에 파일 39개다. listener는 v3~v7에, selfcheck는 v6~v9에 있다. 파일 종류는 draft, 작성_prompt, approach, edit_log, listener, selfcheck, ji_edit, 작성 계획, handoff_prompt, ji_edit_수정제안이다. v10 폴더에는 v9tov10_edit_log 하나뿐이다.
- 1-2_v1_agent_approach.md는 511행 넘게 인용된다(500줄 이상).
- 옛 판들이 화면 지시를 대사 뒤로 둔 이유: "대사 전체를 먼저 이어서 쓴다. 화면 지시는 나중에. 구간별로 조각 집필하면 문단 사이 연결이 끊기기 때문이다"([1-4_approach.md](../../261205_lessons정리/Level_1/4_Short_response/before_대사_guide_v1/11-14/1-4_approach.md) 88행. 같은 취지가 [_archive/261120_instruction_old/instruction_v1.md](../../261120_instruction_old/instruction_v1.md) 121행, `instruction_v2.md` 139행, [_archive/261126_production_guide_v1/production_guide.md](../../261126_production_guide_v1/production_guide.md) 66행에 있다). production_guide_v2에서 "BEAT는 대사 확정 뒤"가 v1과 다른 점으로 정해졌다(conversation_log 1572행 근처, 2026-11-26).
- 1-1 v7 FINAL([1-1_draft_FINAL.md](../../../02_product/02_course_creation/production/Level_1/1_How_Korean_works/draft/1-1_draft_FINAL.md), 299줄)에는 BEAT가 없다("화면 지시" 문자열 1회, 머리말).
- 근거표에서 화면이 할 일을 대사로 말한 사건은 4건이다: 논리-6-02(소주제 제목이 화면에 뜨는데 "Let's move on to word order."), 논리-6-03(모션 그래픽이 보여 주는데 "Now look at this one."), 논리-6-08("Here are all seven."은 화면이 대신함), 논리-6-17(그래프 설명 대사). 넷 다 "알 수 있었나: 부분(화면 계획은 Ji가 알고 있었음)"이다.
- Curriculum Map V8의 lesson_topic_agent 시트: 레슨 140행, 140행 전부 F열(정리된 레슨 주제)이 채워져 있다. L열 상태는 초안 123, GOLDEN SAMPLE 4, 빈칸 12, 기타 1. 레벨별 행 수: 1이 20, 2가 10, 3이 13, 4가 14, 5가 13, 6이 11, 7이 11, 8이 19, 9가 12, Hangul 7, Numbers 7, Intro 2, VSL 1. ([draft_tools.py](../../../02_product/02_course_creation/instructions/01_input/draft_tools.py)의 `_sheet_rows`로 읽음. openpyxl은 없다.)
- outline_ji가 있는 레슨: Level 1은 1-3, 1-5, 1-6, 1-7, 1-8, 1-9, 1-10, 1-11. Hangul 1, 2, 3, 4, 5, 7. Numbers 1, 2, 3, 4.

---

## 3. 옛 production_guide_v2 진단 (Agent가 Ji에게 보인 것)

**의도**: 작업 prompt §6-2 지시. 옛 판 step마다 무엇이 Ji의 목적 대신 대리물이 되었는지 근거표 사건으로 짚어, 새 판이 같은 구조를 되풀이하지 않게 한다.

**공통 원인**: 옛 판은 step을 "무엇을 만드는가(파일)"로 정의했다. 그래서 파일을 채우면 step이 끝난 것이 됐고, 그 step이 Ji의 목적에 무엇을 해야 하는지 확인하는 질문이 없었다.

| Step | 대리물 | 근거 |
|---|---|---|
| 1~3 주제 시트, confirm, 인터뷰 | 실제로 돈 적 없음(confirm 0개, 근거표 사건 0건). 설계상 confirm이 "레슨 핵심 한 줄은?"을 Ji에게 묻게 되어 있는데, 12-01 Ji는 이건 Agent가 파악할 수 있다고 했다. 논리 설계는 요약 5줄 중 "흐름 뼈대" 한 줄뿐 | 방식-1 |
| 4 1차 초안 | Ji 메모와 문장을 옮겨 넣기. 논리가 대사를 쓰는 중에 정해졌다. "새 세션이 쓴다"는 막지 못했다 | 논리-3-04, 대사-1-03, 대사-1-05 |
| 5 청자 | 청자 통과, 지적 목록 | 방식-2-04 |
| 6 다음 판 | 지적 하나씩 처리. 6-3은 실패 사례 다섯 나열(땜질 기록). 6-4·6-5는 humanizer 호출 기록, selfcheck 파일, diff 0개 | 논리-2-28, 대사-1-03 |
| 7 Ji 검수 | "이유 빈칸은 하나씩 묻는다, 추측 금지"로 빈칸 43개가 Ji 몫. Ji 문장 다루는 기준 없음 | 방식-1-03, 방식-3-01, 대사-2-20 |
| 8 화면 지시 | 사건 없음. 형식만 옮기면 됨 | |
| 9 | 미정인 채로 끝남 | |

**질문 없이 새 판에서 그냥 따르기로 한 것** (작업 prompt §3-1에서 찾아 둔 것):
- 옛 §2의 "다르면 xlsx가 정답"은 CLAUDE.md §10대로 "실제 파일 우선"으로 바꾼다.
- 옛 Step 4가 approach를 큰 틀 출처로 쓰던 것은 뺀다(approach는 참고용, CLAUDE.md §4).
- examples 폴더와 selfcheck hook 두 개(draft_selfcheck.py, dialogue_selfcheck.py) 참조는 지운다(archive로 옮겨짐).

---

## 4. 1·2라운드: 질문, 의도, Ji 답, 결과

### 1라운드 (Q1~Q7)

**Q1. 문서 범위**
- 의도: 세 문서 역할 구분(작업 prompt §3-1: CLAUDE.md는 공통 규칙과 라우팅, 대사_guide는 대사 기준, production_guide는 절차)은 이미 정해졌다. 열린 것은 옛 판의 §2 자료 읽는 법, §3 콘티 형식, §4 여러 레슨 순서를 production_guide에 남길지뿐이었다.
- 질문: 옛 §2 자료 읽는 법, §3 콘티 형식, §4 여러 레슨 순서를 production_guide에 남길까?
- 추천: 셋 다 남긴다(절차가 쓰는 입력과 산출물 형식). 다만 §2 안의 대사 판단 문장(예: outline_ji 행의 "번역하지 않는다")은 대사_guide_v2로 보낸다.
- Ji 답(원문):
  > Q1. 자료 읽는 법에서 03_Amira 에서 "Ji 설명 방식의 근거."는 가져오지마.
  >  - 사유: 옛날에 1대1 강의했을 때 썼던 자료이기 때문에 outdated한 것도 많아. 내 설명 방식의 "근거" 라고 표현을 하면 이걸 base로 해서 작업이 될 수 있음.
  >  - 어떻게 써야할 지는 네가 제시를 해줘
  >
  >  여러 레슨을 이어서 만들 때의 "그래서 앞 레슨 대사가 아직 없을 수 있다. 그때는 Step 5-1대로 outline을 넘긴다."
  >  - outline작업 자체를 업데이트할 예정이기 때문에 그대로 가져오면 안 됨.
- 결과: 남기는 방향. Amira 행과 golden sample 줄은 2라운드 Q8, Q9로 이어졌다. §3 콘티 형식은 Q14에서 다시 열렸다.

**Q2. step 뼈대**
- 의도: 작업 prompt 방향 1(outline 1차, 2차, 영어 대사 분리)을 실제 step 순서로 놓고, 실제로 돈 적 없는 옛 Step 1~3을 어디로 보낼지 정한다.
- 질문: 0 입력 확인 → 1 outline 1차 → 2 outline 2차 → 3 영어 대사 → 4 Ji 검수 → 5 화면 지시. 옛 Step 1~3은 outline 1차에 합친다. Agent가 lesson_topic_agent 행과 자료로 큰 틀을 추측해 쓰고 Ji만 정할 것만 붙여 묻는다. confirm 문서는 따로 두지 않는다.
- 추천: 이대로.
- Ji 답(원문):
  > Q2. 응. 대신 outline 1차부터는 산출물을 Agent가 셀프로 검토하는 스텝을 넣을거야.
  >  - production_guide는 총 1개 강의가 어떻게 만들어지는지를 나타내는 용도임. 각 스텝의 상세한 지시는 해당 문서로 가이드를 만들 예정이야.
  >  - 대사 작성 가이드가 따로 있듯이 outline_guide.md를 따로 만들어서 그 안에서 1차와 2차 outline 기획 원칙을 다룰 예정.
- 결과: 확정. production_guide는 강의 하나가 만들어지는 전체 지도다. step 상세는 각 가이드가 맡는다. outline 1차부터 산출물마다 Agent 셀프 검토 step이 붙는다.

**Q3. outline 산출물과 넘어가는 조건**
- 의도: outline 1차, 2차가 각각 무엇을 내고 Ji가 언제 확정하는지 정한다. 2차를 문장으로 쓰면 대사 step에서 줄마다 번역하는 실패(대사-1)가 다시 생긴다는 점을 짚는다.
- 질문: 1차는 레슨 핵심 한 줄, 넣을 것과 뺄 것(뺀 것은 어느 레슨으로), 부분 순서와 각 부분이 맡는 일 한 줄. 2차는 부분 안 문단마다 네 칸(학생이 이미 아는 것, 여기서 이해할 것, 왜 지금, 다음으로 넘기는 것)과 핵심 예문, 문장으로 쓰지 않음. 둘 다 한국어, 둘 다 Ji 확정 뒤 다음 step.
- 추천: 이대로.
- Ji 답(원문):
  > Q3. 이 부분은 outline_guide.md에서 만들거야. 네가 Q3에서 제안한 건 전부 아직은 미정이야. 1차와 2차에서 필요한 체크리스트가 무엇인지는 별도 세션에서 진행 예정
- 결과: 미정. outline 산출물 형식과 체크리스트는 outline_guide 세션 몫이다. Ji 확인 자리(넘어가는 조건)는 지도 차원에서 Q11로 다시 물었다.

**Q4. Ji가 둔 문장과 직접 고친 문장**
- 의도: 작업 prompt 방향 2와 대사_guide_v2 메모의 문제 1~3을 푼다. 먼저 충돌을 드러낸다. CLAUDE.md §4는 "ji_edit 사본과 그 안의 Ji 메모"를 대사_guide_v2보다 위에 두는데, Ji는 자기 영어도 검토받기를 원한다. 풀이 제안: Ji의 결정은 내용과 논리이고, 영어 표현은 잠정이다.
- 질문(제안 내용):
  - 직접 수정은 먼저 판별 질문으로 논리와 대사를 가른다.
  - 논리 수정: Ji의 논리가 결정이다. outline 2차에 반영하고, 그 논리 때문에 깨지는 다른 자리는 Agent가 고친다(확장 반영, 11-27~28). Ji 논리 자체의 허점은 고치지 않고 짚어 묻는다.
  - 대사 수정: core message는 지키고, 더 나은 원어민 영어가 있으면 고친 뒤 무엇을 왜 바꿨는지 알린다(12-01 Ji 답변). 질문 문장, "A, B", "FIRST reason"도 여기다.
  - Ji가 본 판에서 손대지 않은 문장: 그대로 둔다. 대사_guide로 분명히 걸리는 곳만 고치고, 보고 맨 위에 따로 묶어 Ji가 한눈에 되돌릴 수 있게 한다. 11-23 두 번째 결정("걸리면 Ji에게 확인")을 11-27 결정(본질로 다룬다)과 방식-1에 맞춰 갱신하는 것이다.
  - CLAUDE.md §4의 ji_edit 표현 갱신이 필요하다(끝 보고 목록).
- 추천: 이대로.
- Ji 답(원문):
  > Q4. 좋아. 그치만 위에서 말했듯 지금은 production_guide, 즉 전체 제작을 다루는 가이드 문서를 작성하고 있어
  > - revision_guide를 따로 만들어서 outline_guide, 대사_guide와 함께 이렇게 3종 가이드로 관리할 지 고민 중.
  > 아래와 같이 develop하면 될 듯.
  >  > 1) revision_guide에서 수정된 내용의 판별 기준과 수정 작업의 정확한 절차 및 원칙을 알려줌
  >  > 2) 논리 영역이면 outline_guide를 따르게 함
  >  > 3) 영어 대사 영역이면 대사 가이드를 따르게 함.
- 결과: 내용 방향은 좋다. 다만 production_guide가 아니라 revision_guide에서 다룬다(Q12에서 만들기로 확정). 위 제안 내용은 revision_guide 세션의 재료다.

**Q5. 묻는 것과 Agent가 추측하는 것의 경계**
- 의도: 11-27 결정, 12-01 Ji 답변, CLAUDE.md §1-1·§1-2로 원칙은 이미 정해졌다. 구체적인 "Ji만 정할 것" 목록을 확인하고, 옛 Step 7이 만든 edit_log "Ji 의도 칸"을 없앤다.
- 질문: Ji에게 묻는 것은 넷뿐이다. 한국어의 실제 쓰임, Ji의 경험·원어민 감각·반박할 통념, Ji의 개념이나 용어 체계 결정(논리-4-01), ji_intention과 근거표로도 추측이 둘로 갈리고 결과가 달라지는 것. 나머지는 Agent가 추측한다. edit_log의 "Ji 의도 칸"은 없앤다. 질문은 step 끝에 한 번에 묶는다.
- 추천: 이대로.
- Ji 답(원문): "Q5. 응"
- 결과: 확정.

**Q6. 독립 점검 자리**
- 의도: 작업 prompt 방향 4. 쓴 Agent에 기대지 않는 장치가 필요한 자리를 표시만 한다.
- 질문: outline 2차를 Ji에게 내기 전, 영어 대사를 Ji에게 내기 전, 두 자리를 표시한다. 청자 입력과 장치 설계는 다음 작업.
- 추천: 두 자리 다 표시.
- Ji 답(원문):
  > Q6. 셀프 점검 체계와 그 세부 사항 (청자 입력과 장치 설계 포함)을 어떻게 도입할 지 아직 결정 안했어.
- 결과: 미정. Q2 답에 따라 지도에는 outline 1차, 2차, 영어 대사 뒤에 "셀프 검토(체계 미정)" 자리만 둔다.

**Q7. Step 9**
- 의도: 옛 Step 9(수정에서 배우기)를 ji_intention과 근거표 갱신으로 대신할지 정한다.
- 질문: Step 9는 없앤다. Ji 검수를 반영한 판을 마감할 때 Agent가 ji_intention.md §4대로 근거표 행 추가를 제안하고 Ji가 "응"하면 넣는다. production_guide는 그 자리만 가리킨다.
- 추천: 이대로.
- Ji 답(원문):
  > Q7. Step 9는 위에서 말한 revision_guide.md를 따로 만들어야 할 지
- 결과: revision_guide를 만들지에 달렸다. Q12에서 만들기로 하면서, 옛 Step 9는 revision_guide 끝(근거표 갱신 제안)으로 들어가기로 했다.

### 2라운드 (Q8~Q14)

**Q8. Amira 쓰는 법**
- 의도: Q1 Ji 답. Amira를 "Ji 설명 방식의 근거"로 쓰면 outdated 자료가 작업의 base가 된다. 쓰는 법을 Agent가 제시한다.
- 질문: 자료 표의 `03_Amira` 행을 이렇게 바꾼다.
  > Ji가 예전 1대1 수업에서 쓴 기록이다. 지금 기준이 아니고 outdated한 내용이 많다. 학생이 실제로 헷갈려 한 지점, 쓸 만한 예시와 비유를 찾는 재료로만 쓴다. 설명 방식과 레슨 흐름은 여기서 가져오지 않는다. 다른 자료나 Ji의 결정과 다르면 그쪽을 따른다. Day 20 Script는 AI 생성이라 쓰지 않는다.
- 추천: 이대로("학생이 실제로 헷갈려 한 지점"은 논리-4 재료).
- Ji 답: "Q8 응"
- 결과: 확정. 위 문구 그대로.

**Q9. golden sample 줄**
- 의도: Q1 Ji 답. outline 작업이 바뀌므로 옛 "Step 5-1대로 outline을 넘긴다"를 가져오지 않는다.
- 질문: 옛 문장을 지우고 이 한 줄로 바꾼다.
  > GOLDEN SAMPLE은 다른 레슨보다 먼저 만든다. 앞 레슨이 아직 확정되지 않았을 때 학생 위치를 무엇으로 잡을지는 outline_guide에서 정한다(미정).
- 추천: 이대로.
- Ji 답: "Q9 응"
- 결과: 확정. 위 문구 그대로.

**Q10. 지도에서 step 하나의 짜임**
- 의도: production_guide가 지도로 좁아졌으니 step마다 무엇만 쓸지 정한다. 옛 판이 step을 산출물로만 정의해 대리물이 된 자리를, 목적이 이뤄졌는지 묻는 판별 질문으로 막는다.
- 질문: step마다 여섯 줄만 둔다. 목적, 끝났는지 묻는 판별 질문 하나, 누가, 입력, 산출물, 따르는 가이드. 판별 질문은 수단이 아니라 목적이 이뤄졌는지 묻는다(예: 영어 대사 step이면 "학생이 이 대사만 듣고 outline 2차가 정한 것을 이해하는가?"). 체크리스트는 가이드에 둔다.
- 추천: 이대로.
- Ji 답: "Q10 응"
- 결과: 확정.

**Q11. Ji 확인 자리**
- 의도: Q3에서 outline 산출물 형식은 미정이 됐지만, Ji가 어디서 확인해야 다음 step으로 넘어가는지는 지도 차원의 결정이다.
- 질문: Ji 확인 뒤에 다음 step으로 넘어가는 자리를 outline 1차 끝, outline 2차 끝, 영어 대사 끝 세 곳에 둔다. 무엇을 어떤 형식으로 확인받는지는 각 가이드가 정한다. 지도는 자리만 정한다.
- 추천: 세 곳. 논리가 대사 판에서 흔들린 사건이 83건이다.
- Ji 답: "Q11 응"
- 결과: 확정.

**Q12. revision_guide**
- 의도: Q4, Q7 Ji 답. revision_guide를 만들지, 범위와 경계를 정한다.
- 질문:
  - 만든다.
  - 범위: 이미 Ji에게 낸 산출물(outline이든 대사든)에 Ji의 수정이나 피드백이 들어왔을 때.
  - 담을 것: 논리와 대사를 가르는 판별 기준, 논리면 outline_guide로·대사면 대사_guide로 보내는 절차, Ji가 손대지 않은 문장 다루는 법, 확장 반영, 기록, 끝에 근거표 갱신 제안(옛 Step 9).
  - 담지 않을 것: 좋은 논리와 좋은 대사의 판단 기준(각각 outline_guide와 대사_guide).
  - 셀프 검토에서 나온 수정까지 다룰지는 셀프 점검 체계를 정할 때 정한다.
  - CLAUDE.md §1-1 3번("고치는 범위는 대사_guide_v2로")과 §4에 영향이 있다(끝 보고 목록).
- 추천: 만든다. 옛 판 실패가 가장 많이 몰린 곳이 수정 단계였고(방식-1-03, 방식-2, 방식-3), 수정은 outline과 대사에 걸쳐 있어 한쪽 가이드에 넣으면 다른 쪽이 빈다.
- Ji 답: "Q12 응 만들자"
- 결과: 확정. 가이드는 outline_guide, 대사_guide_v2, revision_guide 3종이다.

**Q13. "새 세션이나 subagent가 쓴다" 규칙**
- 의도: 옛 Step 4의 이 규칙이 실패를 막았는지 따져 남길지 정한다.
- 질문: 뺀다. 대신 "대사 step의 입력은 확정된 outline 2차와 가이드뿐이다. 앞선 대화 맥락은 근거가 아니다" 한 줄을 넣는다.
- 추천: 뺀다. 이 규칙은 실패를 막지 못했다(대사-1-05: 같은 날 다른 세션의 Agent가 같은 번역 실수를 되풀이). 쓴 사람이 자기 글을 의도한 뜻으로 듣는 문제는 셀프 점검 체계 몫이다.
- Ji 답: "Q13 응 빼자"
- 결과: 확정. 대체 한 줄도 함께 넣는다.

**Q14. 콘티 형식과 BEAT 규칙(옛 §3)의 위치**
- 의도: Q2 답(상세는 각 가이드)과 Q1(§3 남김)이 부딪힌다. 화면 지시 가이드를 따로 만들 계획이 없으니 어디에 둘지 정한다.
- 질문: 지금은 production_guide 안에 "화면 지시 step 상세" 절로 따로 묶어 둔다. 나중에 가이드로 떼어 내기 쉽게.
- 추천: 이대로.
- Ji 답(원문):
  > Q14 화면 지시 기획은 outline 2차 세부 논리 구성 단계에서 같이 맡기는 건 어떨까 싶어. pros cons 판별할 수 있게 upcoming round에 관련 내용 질문도 포함해줘
- 결과: 미정. 3라운드 Q15로 이어졌다.

---

## 5. 3라운드 (Q15~Q19): Ji 답 대기 중

아래는 Ji에게 보인 질문 원문이다. 내일 이대로 다시 보이고 답을 받는다. "응"이면 다섯 개 전부 추천대로 확정한다.

**Q15. 화면 기획을 어디에 둘까**
- 의도: Q14 Ji 답. 화면 기획을 outline 2차에 맡길지 pros/cons로 판단할 수 있게 한다.
- 확인한 사실: §2의 옛 판이 화면을 뒤로 둔 이유("조각 집필하면 연결이 끊긴다"), 근거표 4건(논리-6-02, 03, 08, 17, 모두 "화면 계획은 Ji가 알고 있었음"), 1-1 v7 FINAL에 BEAT 없음.
- 선택지:
  - A. outline 2차에서 문단마다 "화면이 맡을 것과 대사가 맡을 것"까지 정한다. BEAT 문구, 타이밍, 형식은 대사 확정 뒤 화면 step에서 쓴다.
  - B. 옛 방식. 화면은 전부 대사 확정 뒤.
  - C. outline 2차에서 BEAT까지 다 쓴다.

| | 좋은 점 | 나쁜 점 |
|---|---|---|
| A | 대사를 쓰는 Agent가 화면이 무엇을 보여 줄지 알고 쓴다(위 4건이 줄어든다). 비교, 그래프, 순서 바꾸기 같은 화면은 그 자체가 논리라 Ji가 2차를 확인할 때 같이 판단한다. 셀프 점검이 "화면을 모르고 들은 지적"으로 헛도는 일이 준다(옛 Step 6-2가 적어 둔 문제) | 2차가 무거워지고 Ji 확인 양이 는다. 화면 얘기가 논리 확인을 흐릴 수 있다. outline_guide가 화면 원칙(Show, don't tell)까지 맡는다 |
| B | 2차가 논리에만 집중한다 | 위 4건이 그대로 남는다. 대사 확정 뒤 화면 때문에 대사를 다시 고치는 왕복이 생긴다(옛 Step 8-2) |
| C | 한 번에 끝난다 | BEAT 타이밍은 대사 단어에 묶여 대사 없이는 못 정한다. 대사가 바뀔 때마다 BEAT도 다 고친다 |

- 추천: A. 2차가 무거워지는 건 화면 쪽을 문단마다 "화면이 맡을 것" 한 칸으로만 제한해서 줄인다. A로 가면 Show, don't tell 원칙은 outline_guide로, BEAT 작성 규칙(콘티 형식, 타이밍, 번호)은 production_guide의 화면 step 절에 남는다.

**Q16. step 0 입력 확인**
- 의도: Q2에서 정한 step 0의 내용과 lesson_topic_agent 시트의 역할을 정한다.
- 확인한 사실: lesson_topic_agent 시트 140행 전부 F열 채워짐(초안 123, GOLDEN SAMPLE 4). outline_ji는 Level 1의 1-3, 1-5~1-11에 있다.
- 질문: step 0을 따로 두지 않고 outline 1차의 "입력" 줄로 합친다. 입력은 그 레슨의 시트 행(특히 E열 Ji brainstorm 원문), outline_ji(있으면), 앞 레슨 확정 산출물, 매핑된 raw(실제 폴더 우선), raw 상단 Ji 메모. 시트를 새로 채우거나 고치는 step은 두지 않는다. outline 1차가 확정되면 그것이 그 레슨의 기준이다.
- 추천: 이대로.

**Q17. 판 번호**
- 의도: 작업 prompt "같이 정할 것"의 판 번호 규칙. 1-2는 판마다 파일 4~6개씩 v10까지 39개가 됐다.
- 질문: 판은 Ji 확인 자리에 낸 산출물마다 하나다. 셀프 검토로 고친 것은 Ji가 아직 안 봤으니 같은 판 안에서 고친다. 저장한 판은 고치지 않는다(Ji 의견이 어느 판에 대한 것인지 맞대 보려고, 옛 판의 이유 유지). 번호는 산출물마다 따로 매긴다(outline 1차, outline 2차, 대사 각각 v1부터).
- 추천: 이대로. 판 번호가 Ji 확인 횟수와 같아지면 판도 파일도 준다.

**Q18. 폴더**
- 의도: 작업 prompt "같이 정할 것"의 폴더 규칙.
- 질문: 판 폴더를 없애고 레슨 폴더 안 `제작/` 폴더 하나에 판 파일을 모은다. 1-1, 1-2의 옛 폴더(before_/after_대사_guide)는 그대로 둔다.
- 추천: 이대로. 판 하나에 파일이 2~3개로 줄면 폴더로 나눌 이유가 없다.

**Q19. 파일 종류**
- 의도: 작업 prompt "같이 정할 것"의 approach 존폐와 파일 종류.
- 질문:
  - 남김: outline 1차, outline 2차, draft, ji_edit(Ji가 직접 고치는 사본), 수정 기록(형식과 문장 전부를 적을지는 revision_guide 세션에서), 셀프 검토 기록(형식은 점검 체계를 정할 때).
  - 없앰: approach(Ji 결정은 그 결정이 바꾼 산출물에 반영되는 것으로 남는다. 레슨 핵심 같은 것은 outline 1차에, 문장 결정은 draft에. 경위는 conversation_log). 작성_prompt, handoff, 작성 계획은 레슨 폴더에 두지 않고 필요하면 01_inbox에.
  - Ji가 피드백을 목록 파일로 주는 방식(1-2 v8 "수정제안")은 revision_guide에서 Ji 검수 형식으로 다룬다.
- 추천: 이대로. approach는 이미 참고용이고(CLAUDE.md §4), 1-2_v1 approach 하나가 500줄을 넘었다.

---

## 6. 지금까지 확정된 설계 요약

- **production_guide의 목적**: 강의 하나가 어떻게 만들어지는지 보여 주는 전체 지도. step 상세 지시는 각 가이드가 맡는다(Q2).
- **가이드 3종**: outline_guide(outline 1차·2차 기획 원칙, 산출물 형식, 체크리스트), 대사_guide_v2(대사 기준), revision_guide(수정 판별 기준, 수정 절차와 원칙, 논리는 outline_guide로·대사는 대사_guide로, 옛 Step 9인 근거표 갱신 제안)(Q2, Q4, Q12).
- **step 순서**: 0 입력 확인(Q16에서 outline 1차 입력으로 합칠지 대기) → 1 outline 1차 → 셀프 검토 → 2 outline 2차 → 셀프 검토 → 3 영어 대사 → 셀프 검토 → 4 Ji 검수 → 5 화면 지시(Q2, Q6).
- **셀프 검토**: 자리만 표시, 체계와 세부(청자 입력, 장치)는 미정(Q6).
- **Ji 확인 자리**: outline 1차 끝, outline 2차 끝, 영어 대사 끝. 확인 형식은 각 가이드(Q11).
- **step 하나의 짜임**: 목적, 끝났는지 묻는 판별 질문 하나, 누가, 입력, 산출물, 따르는 가이드(Q10).
- **묻는 것과 추측하는 것**: Ji에게 묻는 것은 한국어의 실제 쓰임, Ji의 경험·원어민 감각·반박할 통념, Ji의 개념이나 용어 체계 결정, ji_intention과 근거표로도 추측이 갈리고 결과가 달라지는 것. 나머지는 Agent가 추측한다. edit_log "Ji 의도 칸"은 없앤다. 질문은 step 끝에 한 번에 묶는다(Q5).
- **자료 읽는 법, 여러 레슨 순서**: production_guide에 남긴다(Q1). Amira 행과 golden sample 줄은 Q8, Q9 문구로 바꾼다. 옛 §2의 대사 판단 문장(예: outline_ji 행의 "번역하지 않는다")은 대사_guide_v2로 보낸다(Q1 추천, Ji가 Amira와 golden sample만 고치고 나머지에 이의 없음).
- **"새 세션이 쓴다" 규칙**: 뺀다. "대사 step의 입력은 확정된 outline 2차와 가이드뿐이다. 앞선 대화 맥락은 근거가 아니다"를 넣는다(Q13).
- **질문 없이 따르는 것**: 실제 파일 우선(CLAUDE.md §10), approach를 큰 틀 출처로 쓰지 않음, examples와 hook 두 개 참조 삭제(§3).
- **ji_intention을 여는 때**: CLAUDE.md §1-2에 있다. production_guide는 가리키기만 한다.

**다른 세션으로 넘어간 것**
- outline 1차·2차 산출물 형식과 체크리스트, ji_intention 논리 항목을 1차와 2차에 나누는 것, golden sample에서 앞 레슨이 미확정일 때 학생 위치를 잡는 법: outline_guide 세션.
- Ji 문장과 Ji 직접 수정 다루는 기준(Q4 제안 내용이 재료), 수정 기록 형식: revision_guide 세션.
- 셀프 점검 체계(청자 위치와 입력, hook 등 장치): 별도 결정.

---

## 7. 다음 라운드 예정과 끝 보고 목록

**4라운드 예정** (Q15 답에 달림)
- Q15가 A면: 콘티 형식과 BEAT 규칙을 production_guide 화면 step 절과 outline_guide(Show, don't tell 원칙)로 어떻게 나눌지 확정.
- Q15가 B나 C면: 그에 맞춰 화면 step의 자리와 상세 위치를 다시 묻는다.
- 그다음: 지도 전체 초안(step별 여섯 줄)을 보이고 빠진 것이 없는지 확인한다.
- 작업 prompt §7 끝나는 조건 중 남은 것: ji_intention과 근거표를 갱신하는 자리(Q12로 revision_guide 끝에 둠, 지도에 어떻게 가리킬지), 기록 파일과 판·폴더 규칙(Q17~Q19).
- 쓰고 나서 ji_intention.md 각 항목의 "원칙 위치" 연결은 Ji 승인을 받고 한다(작업 prompt §3-2).

**끝에 보고할 CLAUDE.md 갱신 거리** (이 세션에서는 고치지 않는다)
- 작업 prompt에 이미 있던 것: outline 1차·2차 이름이 정해지면 §1-2의 "outline 작업" 표현을 맞춘다. §4 라우팅 표에 production_guide 행을 넣는다.
- 이 세션에서 생긴 것:
  - §4 라우팅 표와 "문서끼리 부딪힐 때 따르는 순서"에 outline_guide, revision_guide를 넣는다.
  - §1-1 3번("고치는 범위는 대사_guide_v2.md로 판단한다")을 revision_guide에 맞춘다.
  - §4 우선순위의 "ji_edit 사본과 그 안의 Ji 메모"를, Ji의 결정은 내용과 논리이고 영어 표현은 잠정이라는 방향(Q4 제안, revision_guide에서 확정)에 맞춘다.
- CLAUDE.md 밖에서 보인 것(고치지 않음): 코스 제작 지도(02_course_creation.md)의 대사 가이드 v1, production guide v2 링크는 옛 판을 가리킨다(작업 prompt "앞으로"의 깨진 링크 정리 몫).
