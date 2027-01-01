# grilling 기록: Hangul-1 테스트 전 정비 Round 1 (2026-12-12, 메인 세션)

Ji가 메인 세션에서 grilling을 부름. agenda: 1 dwight 맥락, 2 Brian이 [revision_guide_v1.md](../../../../../../_archive/270102_파일체계_재구성/revision_guide_v1.md) 작성, 3 이해도 갱신. 이 Round는 agenda 1. 질문은 메인 세션 agent가 냈다(Brian 예측 아님, 이해도 셈 대상 여부는 Ji가 정하지 않음).
- Round 번호는 이 grilling 안에서 1부터 센다(R36~R48 연번과 다름).
- Ji 정정(같은 turn): 처음 요청의 "대사_guide_v3_초안.md도 우선 따르게함"은 잘못 넣은 것이라 무시.

## Q1 지시서 §2-3 Ji_draft 문구
- 의도: Dwight가 Ji_draft를 어디까지 쓰는지(Ji의 표현을 살리는지 버리는지) 정함.
- 추천: R30 Q2 정본 문구(지금 outline이 다루는 개념에 대한 Ji의 말과 비유만) + 오늘 번복(말투 출발점은 기준 세 편). 예로 Chrome 비유, "Absolutely not". 이유: 메인이 넣은 "내용의 근거로만"은 Ji 원문이 아니고 outdated 정의(내용과 흐름이 지금 기준 아님)와 부딪힘.
- Ji: "Round 1 - Q1 : "Absolutely not"은 빼고 다른 예시넣어줘. 나머지는 OK"
- 결과: 바뀜(예만). 예를 Chrome 비유, Latin 비유(둘 다 R28 Q2 목록)로. 지시서 22, 32, 42, 57행 반영.

## Q2 dwight MEMORY 맥락 절
- 의도: Dwight가 지시서 밖에서 판단이 막힐 때 무엇을 여는지 정함.
- 추천: production_guide_v3는 §0 읽는 것과 step 3로 좁힘, "네 판"을 두 판으로, 낡은 커리큘럼 줄을 대사_guide §2 입력 4번 포인터로, ji_intention(필요 항목만)과 glossary(헷갈릴 때만) 더함, 근거표는 안 가리킴. 이유: Dwight도 레슨 제작 agent라 [CLAUDE.md §1-1](<../../../../../../CLAUDE.md#1-1. 레슨 제작>) 2가 적용됨.
- Ji: "Round 1 - Q2 : OK"
- 결과: 채택. MEMORY.md 맥락 절 반영.

## Q3 hook 확인 뒤 부르기
- 의도: 점검 문구 없이 Hangul-1 첫 판이 나오는 걸 막음.
- 추천: 새 세션(또는 /hooks) 뒤 Brian을 짧게 불러 확인.
- Ji: "Round 1 - Q3 : hook이 닿는지만 확인할 수 있는 아주 간단한 프롬프트로 테스트만 해봐줘. 실제 제대로 불리는지 Hangul-1 시작하기 전에 점검하고 시작한다."
- 결과: 바뀜. 새 세션 없이 지금 세션에서 짧은 시험 프롬프트로 Dwight와 Brian 둘 다 부름. 시험 결과는 log 2026-12-12 17:33 항목.

# Round 2 (agenda 2: Brian이 [revision_guide_v1.md](../../../../../../_archive/270102_파일체계_재구성/revision_guide_v1.md)를 씀)

## Q1 Brian을 두 번 부름(이해 보고 먼저, 그다음 작성)
- 의도: 이해가 틀린 채 가이드 한 편을 다 쓰는 걸 막음. 12-11 "최소 호출"과 부딪힘을 짚음.
- 추천: 두 번 부름. 이유: 이해 확인이 다시 쓰는 것보다 쌈(추정).
- Ji: "Round 2 - Q1 : OK / brian의 이해 보고를 받고 정확한지 네가 1차판단해서 보고해줘 / > brian의 보고 원문도 별도로 파일로 저장해놔."
- 결과: 채택 + 더함(메인 1차 판단, Brian 보고 원문 파일 저장).

## Q2 [revision_guide_v1.md](../../../../../../_archive/270102_파일체계_재구성/revision_guide_v1.md)를 instructions/에 새 파일로, 기존 revision_guide.md는 재료로
- Ji: "revision_guide_v1_재료.md로 파일명 바꿔서 이해과정_노트로 이동함. 재료로 두게 하는건 OK"
- 결과: 바뀜(Ji가 직접 옮김). 재료 파일 실제 위치: [02_product/02_course_creation/instructions/05_self-improve/재료/revision_guide_v1_재료.md](../../재료/revision_guide_v1_재료.md).

## Q3 재료는 [CLAUDE.md §4](<../../../../../../CLAUDE.md#4. 라우팅: 무슨 일이면 무엇을 먼저 여는가>) 가이드 설계 세션 규칙대로(Hangul_draft, 잠정목록 빼고)
- Ji: "OK" / 결과: 채택.

## Q4 v1은 대사 step만 먼저(셀프 검토 + Ji 수정 반영), outline·conti는 [열림]
- Ji: "OK" / 결과: 채택.

## Round 1 Q3 후속(hook)
- Ji: Brian이 CLAUDE.md를 열지 않았으니 essence 체크 지시는 못 받은 것 아닌가. "Essence check for this turn" 구문을 [brian.md](../../../../../../.claude/agents/brian.md), [dwight.md](../../../../../../.claude/agents/dwight.md) 혹은 각자의 MEMORY.md로 복사(어디가 적합한가), brian_essence_check.py와 dwight_essence_check.py 별도 파일.
- 결과: Round 3에서 사실 확인 뒤 질문.

# Round 3 (Brian 이해 보고 뒤. 보고 원문: [raw/261212_Brian_이해보고_revision_guide_v1전.md](../raw/261212_Brian_이해보고_revision_guide_v1전.md))

## Ji 정정: Brian 이해 보고 2번 표 0번(메인 세션도 알아둘 것)
- Ji 원문: "Hangul-1 테스트 할 일 순서가 다름. / 2. Hangul-1 테스트에서 할 일과 순서에서 0번 / - revision_guide v1 작성은 brian의 현재 1번 후 dwight 결과물 재료파일 + 이해도 + 과거기록 (필요 시)를 기반으로 brian이 실제 revision을 할 때 같이 작성한다. → Hangul-1에만 포함되는 게 아닌 커리큘럼 의 다른 모든 레슨 작업물에도 쓸 수 있게 작성한다. / - 나와 feedback과 작업 기록이 지속적으로 vault에 쌓임에 따라 revision_guide도 정기적으로 지속 업그레이드한다."
- 뜻: 순서는 Dwight 작성 → Brian이 Dwight판을 실제로 고치면서 revision_guide_v1을 같이 씀. Round 2 Q1의 "두 번째 부름 = v1 작성"은 "두 번째 부름 = 수정 + v1"로 바뀜. Brian 이해 보고와 메인의 Round 2 Q1 추천이 둘 다 이 순서를 틀렸다(메인 1차 판단도 "맞음"으로 놓침).

## Q1 hook은 지금대로(복사, agent별 py 안 만듦)
- 추천 이유: CLAUDE.md가 subagent에 자동 적재되고 hook이 §6-5 본문을 매번 CLAUDE.md에서 읽어 넣음(시험 확인). 복사는 [CLAUDE.md §5](<../../../../../../CLAUDE.md#5. 문서 작성 원칙 (Single Source of Truth)>)와 부딪힘.
- Ji: "OK" / 결과: 채택.

## Q2 v1을 Hangul-1 전 가설판으로, 옛 시점 줄에 "→ 바뀜"
- Ji: "내 위 피드백으로 대체." / 결과: 거부되고 위 정정으로 바뀜. 계획서 §3·흐름도·단계 표에 반영(메인). decisions 76행은 Brian이 Q7로 반영.

## Q3 셀프 검토 절차는 v1, self_check_system.md는 장치 쪽 재료로
- Ji: "dwight의 1차 작업물 revision 진행 중에 나올 revision_guide_v1과 함께 self_check_system_v1.md [= [self_check_system_v1.md](../../self_check_system_v1.md)]또한 같이 만든다."
- 결과: 바뀜. self_check_system도 v1을 같은 때 만든다. 두 가이드의 나눔은 Round 4.

## Q4 v1에는 Ji가 확인한 기준만 / Ji: "응" / 결과: 채택.
## Q5 예측과 판정은 `brian/revisions/Hangul-1/`, 레슨 폴더에는 판 사이 수정기록만 / Ji: "OK" / 결과: 채택.
## Q6 dwight MEMORY의 ji_intention 줄 빼고 v3 확정 뒤 연결(D-261211-6) / Ji: "OK" / 결과: 채택, 반영(메인). Round 1 Q2에서 메인이 D-261211-6을 놓친 것을 바로잡음.
## Q7 다음 부름에서 Brian이 grilling 결과를 decisions·MEMORY에 반영 / Ji: "OK" / 결과: 채택.
## 기타: 빈 폴더 `brian/for_dwight/`는 Ji가 직접 지움.

# Round 4 (두 가이드 v1의 나눔, 재료, 범위, 업그레이드, 링크)

## 링크 수정안(끊긴 링크 표 11행)
- Ji: "링크 수정안 OK 이대로 haiku subagent 불러서 수정해줘" / 결과: 채택. 지금 고칠 것(표 8, 9번)과 Q2 이동을 haiku subagent가 함. 나머지는 Q5 답 뒤.

## Q1 두 가이드를 층으로 나눔
- 추천: (나) revision_guide_v1 = 고치는 법(판별 질문, 고치고 두고 올리는 것, 고친 곳 찾기, 주석과 기록 모양. Ji 전 셀프 검토와 Ji 뒤 수정 반영 둘 다), self_check_system_v1 = 셀프 검토 체계(누가, 언제, 어느 산출물, 예측 목록, 원본 보관, 판정에서 이해도 셈까지, 장치). 이유: Ji 2026-12-12 "셀프 검토 때 쓰는 것이 revision_guide"와 맞음.
- Ji: "(나) - 층으로 나눈다" / 결과: 채택.

## Q2 self_check_system.md도 `대사_퀄리티_261208/self_check_system_v1_재료.md`로
- Ji: "OK 위의 링크 수정 할 대 부를 haiku subagent한테 같이 시켜" / 결과: 채택, haiku가 옮김.

## Q3 "모든 레슨에 쓸 수 있게" = 레슨을 가리지 않음, 단계는 대사 step 먼저 / Ji: "응" / 결과: 채택.
## Q4 정기 업그레이드 = 레슨 하나의 Ji 판정 끝마다 Brian이 근거 붙여 고칠 안, Ji "응"이면 고침, 파일 판 번호는 Ji가 "올려"라고 할 때만 / Ji: "응" / 결과: 채택.
## Q5 링크 8, 9번은 지금, 나머지는 v1이 나올 때 / Ji: "질문 elaborate 해줘" / 결과: 보류, 다시 설명해 올림.
