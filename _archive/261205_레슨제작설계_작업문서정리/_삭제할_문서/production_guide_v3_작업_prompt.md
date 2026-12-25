이번 세션에서는 production_guide를 새로 설계한다. 진행은 grilling 방식으로 한다. 파일은 내가 설계를 확정한 뒤에 만든다.

## 1. 지금 무슨 작업 중인가

나는 레슨 대사 작성 시스템 전체를 다시 짜고 있다. 대사 작업의 문제는 문서 한 장이 아니라 작업 방식 전체에 있었기 때문이다.

완료
- CLAUDE.md 개편(2026-12-01, 아래 §3-1). 대사 작업 관련 핵심은 §1-1, Hard Stop 2·5의 대사 예외, §4의 문서 우선순위와 참고용 자료 규칙이다.
- 정리: 옛 `대사_guide_v1`, `production_guide_v2`, examples, 작업방식 재설계 prompt, selfcheck hook 두 개를 [_archive/261201_대사_프로세스_update/](../../261201_대사_프로세스_update/)로 옮겼고 hook 등록을 해제했다.
- ji_intention.md 설계와 작성(2026-12-01, 아래 §3-2).

지금
- production_guide 새로 쓰기(이 세션)

앞으로 (순서 미정)
- 대사_guide_v2.md 작성
- 셀프 검증 시스템 (스킬, hook, 필요하다면 청자 agent 등)
- 코스 제작 지도(02_course_creation.md) 등 깨진 링크 정리
- CLAUDE.md 갱신(production_guide 완료 후 내가 다른 세션에서 한다). 이미 알려진 갱신 거리는 아래 둘이다. 이 세션에서는 CLAUDE.md를 고치지 않는다. production_guide 설계가 CLAUDE.md에 새로 요구하는 변경이 생기면 이 목록에 더해 끝에 보고한다. ji_intention 관련 갱신(§1-2 여는 때, Hard Stop 2 예외를 outline 작업까지)은 2026-12-01에 끝났다.
  - outline 1차·2차의 이름이 정해지면 CLAUDE.md §1-2의 "outline 작업" 표현을 그에 맞춘다.
  - §4 라우팅 표에 production_guide 행이 없다. 새 production_guide의 이름과 위치가 정해지면 대사 작업 행과 함께 고친다.
- 테스트: 위를 전부 바꾼 뒤 과거 실패 사례를 새 시스템으로 다시 돌려 archive의 이전 판과 비교한다.

이 세션에서는 production_guide 말고 다른 문서를 고치지 않는다. 겹치는 것이 보이면 기록해 두었다가 끝에 보고만 한다.

## 2. 왜 다시 짜는가

목표: 내가 일일이 설명하지 않아도 Agent가 `02_product/lessons/Level_1/1_How_Korean_works/after_대사_guide/1-1_v7/1-1_draft_v7_FINAL.md` [= 02_product/02_course_creation/production/Level_1/1_How_Korean_works/draft/1-1_draft_FINAL.md] 수준의 대사를 쓰게 하는 것이다. 내 검수에는 나만 판단할 수 있는 것만 남게 한다.

진단 (2026-11-26 내가 확인함)
- Agent가 내 목적을 하기 쉽고 확인하기 쉬운 대리물로 바꿔치기하고, 그 대리물을 채우면 끝났다고 판정했다. 대리물의 예: 지적 목록 처리, 한국어 메모를 문장 단위로 번역, 규칙이나 도구 통과, 누가 쓴 문장인지.
- 대사를 쓴 Agent는 자기 글을 자기가 의도한 뜻으로 듣는다.
- 실패할 때마다 문서나 장치를 하나씩 더 붙였다. 그것들도 결국 형식만 채우는 대리물이 되어 같은 실패가 반복됐다.

2026-12-01 근거 분석에서 확인한 것
- 1-1·1-2 작업(11-20~11-30)의 사건 133건 중 103건은 그때 Agent가 가진 근거(대사_guide v1, 내 이전 지시)만으로 맞힐 수 있었다. 실패 원인은 내 의도를 몰라서가 아니라 내 입력을 대리물로 처리한 데 있었다.
- 같은 실패가 경고 뒤에도 반복됐다. 예: 한국어 메모를 줄마다 번역한 실수가 11-25에 지적받고 11-26 하루에 두 번 다시 났다. 경고가 문서로 남아도 다음 Agent의 작업을 바꾸지 못했다.

## 3. 오늘(2026-12-01) 한 일

### 3-1. CLAUDE.md 개편 (재설계의 첫 단계)

- 방식: 옛 CLAUDE.md([_archive/261201_대사_프로세스_update/CLAUDE.md](../../261201_대사_프로세스_update/CLAUDE.md))를 바탕으로, 내가 grilling 인터뷰로 항목마다 결정했다. 출발점은 §2의 진단이다.
- 세 문서의 역할을 이렇게 나눴다. production_guide 설계도 이 구분을 따른다.
  - CLAUDE.md: 모든 작업에 공통인 행동 규칙, 라우팅, 각 규칙이 어디까지 적용되는지
  - 대사_guide_v2: 대사 기준 전부(좋은 대사란 무엇인가, 의도 추측 방법, 고치는 단위)
  - production_guide: 절차(어떤 step을 어떤 순서로 하고, step마다 무엇을 내는가)
  - 대사_guide 내용이 대화 요약(compaction) 뒤 사라지는 문제는 CLAUDE.md에 내용을 옮겨 넣지 않고, 다시 읽는 때를 정하는 라우팅으로 푼다.
- 바꾼 것
  - §1-1 신설 "대사 작업일 때 달라지는 것": 대사의 정의(draft·ji_edit의 대사 본문, 대화창의 대사 제안, 그 HTML 주석), 기준 문서 대사_guide_v2.md를 전부 읽고 다시 읽는 때, 내 의도 적극 추측, 고치는 범위는 대사_guide_v2로 판단, conversation_log는 직전 1~2개 항목만, 나와 대화할 때 쓰는 규칙과 i-have-adhd·get-to-the-point 스킬은 대사에 쓰지 않음.
  - Hard Stops: 내가 그 자리에서 명시적으로 승인한 행동은 그 승인을 따른다. Hard Stop 2(모르면 묻는다)에 대사 의도 추측 예외, Hard Stop 5(요청받은 것만 한다)에 대사 수정 범위 예외. 대사가 아닌 작업에서는 둘 다 그대로다. 멋대로 추측하지 않는다.
  - §3: 나와 대화하는 규칙만 남겼다. tech 설명 규칙은 [03_tech/tech_expl.md](../../../03_tech/tech_expl.md)로 옮기고 라우팅만 남겼다. 내 결정이 필요한 질문은 grilling 방식으로 묻는다.
  - §4: 문서끼리 부딪힐 때 순서를 Hard Stops > 내 최신 결정(지금 대화, ji_edit과 그 안의 내 메모) > 대사_guide_v2 > production_guide로 정했다. 참고용 자료(지난 approach, handoff prompt, 이전 판의 edit_log·listener·selfcheck, worklog, conversation_log의 옛 항목)는 내가 열라고 할 때만 연다. Agent가 전에 어떻게 일했는지 보는 자료이지 지시가 아니다.
  - §6: 착수 전에 이해한 요청, 의도, 완료 조건, 가정을 먼저 보이고 내 "응"을 받는다(§6-2). 끝났다고 보고할 때는 의도와 그 의도가 결과의 어디서 이뤄졌는지를 먼저 쓰고, 수단 점검은 그 아래에 둔다(§6-4). 옛 §6-4 "정밀하게 고친다"는 지웠다. 대사 일부가 바뀌면 레슨 전체 논리를 다시 봐야 하는 경우가 잦기 때문이다. "정밀하게 고친다"는 다시 정의해 대사_guide_v2에 넣는다.
  - §10: raw 자료는 실제 폴더와 파일이 index 엑셀보다 우선한다. 내가 따로 짚은 raw 파일은 그 레슨에 매핑돼 있지 않아도 연다.
  - 그 밖: §8 세션 루틴 압축, "잘 팔리는 코스" 에이전트 설정 줄 삭제.
- 옮겨 둔 것: 인터뷰 중 만든 "의도 추측 방법" 초안은 CLAUDE.md에서 빼서 `대사_guide_v2.md`의 "백업" 절에 두었다.
- 그때 찾은, production_guide에서 정리할 것(이 세션 몫)
  - 옛 production_guide_v2 185행 "다르면 xlsx가 정답"이 CLAUDE.md §10의 "실제 파일 우선"과 부딪힌다.
  - 옛 Step 4(67행)가 1-2 v2의 approach를 큰 틀로 쓰라고 지시한다. approach는 이제 참고용이다.
  - 옛 판이 examples 폴더와 selfcheck hook 두 개를 가리킨다. 셋 다 archive로 옮겨졌다.
- 같은 날 ji_intention 작업 뒤에 §1-2(ji_intention을 여는 때)를 더하고 Hard Stop 2 예외를 outline 작업까지 넓혔다.

### 3-2. ji_intention.md

- 위치: [ji_intention.md](../../../02_product/02_course_creation/instructions/05_self-improve/ji_intention.md)와 `ji_intention_근거표.md`
- 성격: 규칙 목록이 아니다. 내가 반복해서 원한 것과 그 이유가 실제 말과 사건에서 드러난 근거다. core principle 문장은 대사_guide와 production_guide에 둔다. ji_intention은 그 원칙이 왜 있는지 보여 준다.
- 구성: 1 논리 흐름(outline), 2 영어 대사, 3 작업 방식 그 자체. 항목마다 대표 사건 하나를 세 단으로 보여 준다. ① 내 피드백 → ② Agent의 해석과 적용 → ③ 내 다음 반응. 그리고 갈린 곳, 알 수 있었나를 붙인다.
- 논리와 대사를 가르는 판별 질문: 고친 이유가 주장, 순서, 연결이 틀려서인가(논리), 뜻은 맞는데 원어민이 그 자리에서 할 말이 아니라서인가(대사)?
- 여는 때(확정): 논리(outline) 작업 때, 영어 대사 작업 때, 두 결과물을 내게 내보이기 전 self-check 때. 근거표는 추측이 갈릴 때, 근거를 더할 때, 내가 열라고 할 때만 연다.
- 각 항목의 "원칙 위치"는 "(작성 후 연결)"로 비어 있다. production_guide를 쓰면 해당 항목을 연결한다. 연결 작업 자체는 이 세션에서 나에게 승인받는다.
- 같은 날 [대사_guide_v2.md](../../261214_셀프지속개선_옛가이드/대사_guide_v2.md)에 메모 두 개를 붙였다. 둘 다 이 세션에서 직접 다뤄야 한다(§4).

## 4. production_guide를 어떻게, 왜 바꾸려는가

방향 1. 레슨 설계(논리)와 영어 대사 작성을 다른 step으로 나눈다. outline은 두 step으로 간다.
- outline 1차, 큰 틀: 레슨의 핵심, 무엇을 넣고 뺄지, 부분(소주제)의 구성과 순서를 정한다.
- outline 2차, 세부 논리 흐름: 1차에서 정한 큰 틀 안에서 부분마다, 문단마다 논리가 어떻게 이어지는지 정한다. 학생이 무엇을 이미 알고, 이 자리에서 무엇을 이해하고, 왜 지금 이것을 듣고, 다음으로 무엇을 넘기는지가 여기서 정해진다.
- 영어 대사: outline 2차에서 결정된 내용대로 영어 대사를 쓰는 별도 step을 둔다.
- 이유: 지금 production_guide는 논리 흐름을 기획하는 부분이 부족하다. 옛 판(archive의 production_guide_v2)에서 논리 설계는 Step 3의 "집필 기준 요약" 5줄 안의 "흐름 뼈대"가 전부였다. 근거표의 논리 사건 83건(That's why 전제, 지금 듣는 이유, 헷갈릴 지점 예측, 세운 논리의 일관성 등)은 대부분 대사를 쓰는 중에 논리가 정해지거나 흔들린 자리다.
- ji_intention의 1부분(논리)은 outline 1차와 2차, 2부분(대사)은 대사 step, 3부분(작업 방식)은 모든 step에서 쓰인다. 1부분 안에서 어느 항목이 1차(큰 틀)이고 어느 항목이 2차(세부 논리 흐름) 몫인지는 이 세션에서 production_guide와 맞추면서 정한다.

방향 2. 내가 둔 문장과 내가 직접 고친 문장을 Agent가 다루는 기준을 정한다(반드시 다룬다).
- 문제 정리는 `대사_guide_v2.md`의 메모 "production_guide·대사_guide 갱신 때 반드시 다룰 것"에 있다. 요지는 셋이다.
  - 문제 1: 내가 마음에 들어 둔 문장을 다음 판에서 Agent가 고친다.
  - 문제 2: 내 직접 수정에는 논리를 다시 짠 것과 영어만 고친 것이 섞여 있다. 논리를 다시 짠 수정에서는 내가 놓친 논리의 허점과 레슨 다른 자리와의 충돌을 본다. 영어만 고친 수정에서는 원어민 자연스러움과 내 core message를 더 잘 담는 영어를 본다.
  - 문제 3: 기준이 없어 내 판단이 판마다 바뀌어 기록됐다.
- 나는 영어 원어민이 아니다. 내가 잠정적으로 넣은 질문 문장이나 "A, B", "FIRST reason" 같은 구조 표시도, 내 core message를 더 잘 담는 영어가 있으면 고쳐 주기를 원한다(대사_guide_v2.md 다른 메모).
- 실제로 일어난 예: 11-28 내가 "문장 어색하게 들려서 내가 바꿨어. 재검토해줘"라고 표시했는데 Agent가 v9에서 내 문장을 그대로 두었다(근거표 대사-2-20).

방향 3. 내 입력은 최소로 한다. Agent가 예측하지 못하는 것만 묻는다.
- 2026-11-27 결정: 직접 수정은 이유를 하나씩 묻지 않고 대사_guide 기준대로 본질에서 다룬다. 질문 개수는 하나로 못박지 않고 나만 정할 것이 남으면 묻는다.
- 그런데 옛 production_guide_v2 Step 7에는 "이유가 비어 있는 수정은 한 번에 하나씩 Ji에게 묻는다. Agent가 이유를 추측해서 채우지 않는다"가 남아 있었다. 그 결과 v9→v10 edit_log에 "Ji 의도 칸" 빈칸 43개가 내 몫으로 남았다. 이 충돌을 새 production_guide에서 정리한다. 대사 작업에서 의도 추측은 CLAUDE.md §1-1, Hard Stop 2 예외, ji_intention이 허용한다.
- 나만 정할 것: 한국어의 실제 쓰임, 내 경험과 원어민 감각. 레슨 핵심과 커리큘럼 배치는 golden sample 초안과 자료에서 Agent가 파악할 수 있다.

방향 4. 땜질하지 않는다. 규칙을 늘리지 않는다.
- 땜질의 정의는 [02_product/02_course_creation/glossary.md](../../../02_product/02_course_creation/glossary.md)에 있다. 짚은 것만 범위로 잡고, 그 자리가 무엇을 하려는지는 다시 정하지 않는 것이다.
- 옛 판은 실패할 때마다 step 안에 경우와 사례를 더했다(예: Step 6-3의 1-2 v4 다섯 가지 문제). 새 판은 각 step의 목적과 그 목적을 확인하는 판별 질문으로 쓰고, 경우를 나열하지 않는다(CLAUDE.md §6-1의 예).
- 지시를 더 적는 것만으로는 다음 Agent가 바뀌지 않았다. 독립 점검, hook, 산출물 형식처럼 쓴 Agent에 의존하지 않는 장치가 필요한 자리는 표시만 해 둔다. hook 재설계는 다음 작업이다.

같이 정할 것 (내가 아직 정하지 않았다)
- approach 파일을 계속 쓸지, 쓴다면 어떻게 쓸지
- 판 번호, 폴더, 파일 종류(draft, approach, edit_log, listener, selfcheck, ji_edit)를 어디까지 남길지. 1-2는 v10까지 가며 판마다 파일이 4~6개씩 쌓였다.
- 청자(lesson-listener) step을 어디에, 어떤 입력으로 둘지(청자 재설계는 다음 작업이지만 production_guide에서의 자리는 여기서 정한다)
- outline 1차와 2차 각각의 산출물 형식과, 내가 각각을 검수하는 방식(1차를 확정한 뒤 2차로, 2차를 확정한 뒤 대사로 넘어가는지 포함)
- Step 9(수정에서 배우기)를 ji_intention과 근거표 갱신으로 대신할지
- production_guide와 대사_guide_v2의 경계(같은 사실은 한 곳에만, CLAUDE.md §5)

## 5. 읽을 자료

이 세션에서 열어도 된다. 내가 지금 열라고 지시하는 것이다.
- 먼저: [_archive/261201_대사_프로세스_update/instructions/production_guide_v2.md](../../261201_대사_프로세스_update/instructions/production_guide_v2.md)(옛 판 전체), [_archive/261201_대사_프로세스_update/instructions/대사_guide_v1.md](../../261201_대사_프로세스_update/instructions/대사_guide_v1.md)(§1 본질, §8, §9가 방향), [대사_guide_v2.md](../../261214_셀프지속개선_옛가이드/대사_guide_v2.md)(백업 절과 메모 둘), `ji_intention.md`
- 필요할 때: `ji_intention_근거표.md`, [_archive/261201_대사_프로세스_update/대사_실수기록_261128.md](../../261201_대사_프로세스_update/대사_실수기록_261128.md)(하단 Agent 제안 해결책 포함), [_archive/261201_대사_프로세스_update/대사_작성_프로세스_정리_261128.md](../../261201_대사_프로세스_update/대사_작성_프로세스_정리_261128.md), [_archive/261201_대사_프로세스_update/instructions/작업방식_재설계_prompt_v2.md](../../261201_대사_프로세스_update/instructions/작업방식_재설계_prompt_v2.md)(옛 재설계의 맥락, 지시 아님), [lesson-listener.md](../../261201_대사_프로세스_update/old_listener/lesson-listener.md), `.claude/skills/lesson-coauthor-interview/SKILL.md` [= _archive/261201_대사_프로세스_update/old_skills/lesson-coauthor-interview/SKILL.md], 1-1 FINAL
- 레슨 폴더 `02_product/lessons/Level_1/2_Intro_to_Politeness_Level/after_대사_guide/` [= _archive/261205_lessons정리/Level_1/2_Showing_Respect/]의 판별 파일 구성은 옛 절차가 실제로 무엇을 만들어 냈는지 볼 때만 본다.

## 6. 진행 방식

1. 먼저 §5의 "먼저" 자료를 읽는다.
2. 옛 production_guide_v2의 step마다 무엇이 대리물이 되었는지 짧게 진단해서 보인다. 근거표의 사건으로 근거를 댄다.
3. 그다음 grilling으로 설계를 묻는다. 지금 정할 수 있는 질문을 한 라운드로 묶고, 번호와 추천 답을 붙인다. "응"이면 추천 답으로 확정한다. 이모지는 쓰지 않는다.
4. 사실 확인(무엇이 어디에 몇 건 있는지)은 네가 한다. 나한테 묻지 않는다.
5. 파일 생성과 수정은 설계를 확정한 뒤 내 확인을 받고 한다(Hard Stop 1, CLAUDE.md §6-2).

## 7. 끝나는 조건

아래가 전부 정해지고 내가 "공유된 이해에 도달했다"고 확인하면 설계가 끝난다. 파일 작성은 그다음이다.
- 새 production_guide의 목적과 대사_guide_v2와의 경계
- step 구성(outline 1차 큰 틀, outline 2차 세부 논리 흐름, 영어 대사 step의 분리 포함), step마다의 목적, 산출물, 판별 질문
- 내가 둔 문장과 내 직접 수정을 다루는 기준(논리와 대사 구분)
- 나에게 묻는 것과 Agent가 추측하는 것의 경계
- ji_intention과 근거표를 여는 자리와 갱신하는 자리
- approach, edit_log 등 기록 파일과 판·폴더 규칙