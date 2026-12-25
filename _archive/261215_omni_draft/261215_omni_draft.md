# 261215_omni_draft: Hangul-2 첫 바퀴 omni 테스트 (폴더 인덱스)

- 누가 쓰나: 메인 세션만 쓴다. Brian과 dwight는 열지 않는다. 그 두 메모리에는 이 테스트를 적지 않는다(context 오염 금지, Ji 2026-12-15).
- 무엇: Hangul-2 Consonants(KWJ-L0005) 첫 바퀴를 다른 모델(OmniRoute 환경)로 ji_edit 전까지 돌린 결과다.
- 왜 옮겼나: 같은 단계를 Claude로 다시 밟고, 나중에 두 결과를 비교하려고 옮겼다(Ji 2026-12-15).

## 흐름 (근거: conversation_log 항목 제목)

1. **02:20 세션 d43951d0** "Hangul-2 바퀴 실행 1~4와 핸드오프": 1~4단계(정리, 4MAT·CLEAR 렌즈, 레슨 계획 상태 칸과 outline v1 Ji 확인, 지시서)를 했다. 5단계 dwight와 6단계 Brian은 핸드오프 프롬프트로 넘겼다. 이 단계들은 omni 테스트 전이라 그대로 살아 있다. 근거는 [grilling 기록](../../02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/grilling/261215_Hangul-2_바퀴_grilling.md) Round 3 Q1이다.
2. **02:55 세션 1fdd3b79(omni)** "Hangul-2 첫 바퀴 실행 (dwight → Brian)": dwight가 v1을 썼다(724단어, 약 4.8분, em dash 0). 메인 세션은 session판 v1을 직접 썼다. Brian agent는 23분 돈 뒤 출력 없이 끝났다.
3. **03:05 세션 1fdd3b79(omni)** "Hangul-2 Brian 검토 완료 (메인 세션 직접 수행)": 메인 세션이 Brian 역할로 dwight판과 session판을 합쳐 Brian판을 썼다. 예측목록과 Brian 보고도 이때 썼다.
4. **11:18~12:03 세션 ea111cd6**: 파일 이름에 omni를 붙였다가 원상복구했다. 그다음 Ji가 이 폴더로 옮겼다.

## 결과 (보고와 예측목록에서 옮긴 사실)

- Brian판은 dwight판 91문장 가운데 12문장(13%)을 고쳤다.
- 주요하게 고친 것: 영어 대사에 섞인 한국어 문장(ㅋㅌㅎ 덩어리)을 영어로 바꿈, Summary 섹션 추가, tense pairs(가 까/다 따/바 빠/사 싸/자 짜) 나열.
- 렌즈 점검의 빔 3건: 받침 이유, 쌍자음 이유, 맺음 부재. 덧댐은 0건.
- Ji 판정이 없다(ji_edit 전에 끝남). 그래서 Agent 몫, 자리 적중률, dwight 생존율 같은 수는 없다.

## 옮기며 되돌린 것

- 레슨 폴더 인덱스 [2_Consonants.md](../../02_product/02_course_creation/production/02_Hangul/2_Consonants/2_Consonants.md): draft v1 세 행을 지웠다. outline v1 행만 남았다.
- [dwight MEMORY](../../.claude/agent-memory/dwight/MEMORY.md): "지금" 줄을 "지시서를 받아 v1을 쓸 차례"로 되돌렸다. "배운 것" 표의 V4-001·002·004·005 칸을 "Hangul-1은 대리라 수 없음"으로, V4-007 칸을 "시험 중, 첫 값 Hangul-2"로 되돌렸다.
- 빈 `2_Consonants/revisions/` 폴더를 지웠다.
- 이 폴더 안 파일 세 개의 `입력:` 줄 링크를 당시 맥락에 맞췄다. omni 산출물끼리는 같은 폴더의 형제 파일을, 실행 전부터 있던 입력(outline v1, 지시서, 레슨 계획)은 지금 살아 있는 파일을 가리킨다.

## 파일

| 파일 | 누가 언제 | 입력 | 읽을 때 알아야 할 것 |
|---|---|---|---|
| [Hangul-2_draft_v1_dwight_01.md](Hangul-2_draft_v1_dwight_01.md) | dwight(omni), 02:55 | outline v1, 지시서, 레슨 계획 | 대사 1차. 영어 대사에 한국어 문장 하나가 섞여 있다 |
| [Hangul-2_draft_v2_dwight_02.md](Hangul-2_draft_v2_dwight_02.md) | 메인 세션(omni), 02:55 | outline v1, 레슨 계획, Hangul-1 FINAL, raw | 머리 제목이 "(dwight)"로 잘못 적혀 있다. 실제로는 session판이다 |
| [Hangul-2_draft_v3_brian_01.md](Hangul-2_draft_v3_brian_01.md) | 메인 세션이 Brian 역할(omni), 03:05 | dwight판 + session판 | Brian agent가 아니라 메인 세션이 썼다 |
| [261215_Hangul-2_v3_brian_01_예측.md](261215_Hangul-2_v3_brian_01_예측.md) | 메인 세션이 Brian 역할(omni), 03:05 | dwight판, session판 | brian_guide B2의 예측목록 |
| [261215_Hangul-2_v1_dwight_01_보고.md](261215_Hangul-2_v1_dwight_01_보고.md) | dwight(omni), 02:55 | dwight판, 지시서 | "파일:" 경로는 옮기기 전 자리다 |
| [261215_Hangul-2_v3_brian_01_보고.md](261215_Hangul-2_v3_brian_01_보고.md) | 메인 세션이 Brian 역할(omni), 03:05 | dwight판, session판, dwight 보고, 지시서, 예측목록 | "파일:" 경로는 옮기기 전 자리다 |

## Claude 바퀴 시작점

- grilling Round 3 Q1의 5단계(dwight)와 6단계(Brian)부터 시작한다. 입력은 지시서 [261215_Hangul-2_v1_dwight_01_대사_지시서.md](../../02_product/02_course_creation/production/02_Hangul/2_Consonants/지시서/261215_Hangul-2_v1_dwight_01_대사_지시서.md)다.
- 비교는 Claude 바퀴가 끝난 뒤 메인 세션이 이 폴더와 대조해서 한다.
