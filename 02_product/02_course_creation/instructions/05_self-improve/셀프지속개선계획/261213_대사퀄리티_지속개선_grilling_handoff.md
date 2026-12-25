# Handoff: 대사 퀄리티 지속개선 grilling (Brian 질문부터)

- 쓴 때: 2026-12-13 23:30, 메인 세션(29646ca0). Ji 요청: "별도 세션에서 Brian 질문을 시작으로 grilling 한다. 핸드오프 작성해줘."
- 대상: 다음 세션의 메인 agent. 이 문서는 시작점과 지금 상태를 넘긴다. 기준은 각 가이드에 있고, 여기에는 옮기지 않았다.

---

## 1. 이 grilling의 목표 (Ji 원문 요약)

- **shared understanding**: Hangul-2로 **dwight 제작 → Brian 검토**를 하기 위한 준비.
- **프로젝트**: Process_Prompts.docx([02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/자료/Process_Prompts.docx](자료/Process_Prompts.docx), George Blackman)를 응용한다. 셀프 퀄리티 피드백을 자체적으로 받아 레슨마다 대사 퀄리티가 개선되는 **대사 퀄리티 지속개선 프로젝트**를 실시한다.
- **규칙(Ji 2026-12-13)**: 이번 grilling은 **한 round에 질문을 두 개 넘게 하지 않는다.** grilling 스킬의 "frontier 전부를 한 round에"보다 이 규칙이 앞선다.
- **첫 질문**: Brian 질문(아래 §4의 Q1~Q8)에서 시작한다.

## 2. 세션 시작 때 할 것

1. [CLAUDE.md](../../../../../CLAUDE.md) 규칙대로 conversation_log 직전 1~2개 항목을 읽는다(2026-12-13 23:25, 23:28).
2. grilling 스킬([.claude/skills/grilling/SKILL.md](../../../../../.claude/skills/grilling/SKILL.md))을 Ji가 부르면 쓴다. 기록은 [grilling/](../261224_brian-memory_before_audit/grilling/)에 새 파일로 남긴다(질문마다 의도, 추천과 이유, Ji 답, 받아들임/바꿈/거절).
3. 아래 §3의 두 Brian 산출물을 읽는다. 질문의 근거가 거기 있다.
   - Brian 협업 보고 #1: [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/self-check/261213_Hangul-1_협업보고_1.md](../../../production/02_Hangul/1_Introduction_to_Hangul/self-check/261213_Hangul-1_협업보고_1.md)(287행. §6 원리 여섯, §7 분류와 예측 적중, §9 갱신안 G1~G7)
   - Ji 목소리 프로필 v0(초안): [261213_Ji_목소리_프로필_v0.md](../261224_brian-memory_before_audit/reports/261213_Ji_목소리_프로필_v0.md)(176행)
4. Brian이나 dwight를 부르기 전에 vault 맨 위로 이동한다([CLAUDE.md §10](<../../../../../CLAUDE.md#10. Known Gotchas>)).

## 3. 지금까지 된 것 (2026-12-13)

**Process_Prompts 응용 계획(Ji 승인, 22:0x ExitPlanMode)**
- 계획 원본은 vault 밖 `C:\Users\Jigyo\.claude\plans\snazzy-yawning-locket-of-29646ca0-97df-443c-aaa6-6901af935ee4.md`. vault에 옮길지 Ji에게 물을 것(§5-3).
- 요지: vault에 이미 있는 것(Hierarchy, Avatar, 대사_guide_v3, ji_intention, 실례집)은 두고 빈 곳 둘을 채운다.
  - **Ji 목소리 프로필**(Step 3·5): Ji가 직접 쓴 글자만, 규칙이 아니라 관찰 + Ji 원문 예. "여러 레슨 / 한 레슨" 칸을 나눠 한 번 나온 것을 규칙으로 키우지 않는다. 레슨마다 협업 보고의 Tier 1로 갱신.
  - **레슨 끝 협업 보고**(Step 4): Ji 대사 확정 뒤 Brian이 그 레슨의 agent 초안 전부와 Ji 최종을 비교해 원리로 정리. dwight에게는 직접 주지 않는다(피하기 목록이 되므로, 과정_기록 #64).
  - **기능별 최고 예**(Step 6): 실례집에. dwight는 읽지 않는다(베끼기, #39).
  - **쓰기 직전 프로필 재독**(FOCUS RULE).
- Ji가 승인한 결정: dwight는 최고 예를 읽지 않는다 / S1 CALIBRATION은 Hangul-2에서 한 번 시험(dwight 전체 작성 → Ji가 Intro 한 부분만 ji판 → dwight가 나머지를 맞춰 다시 씀 → Ji 전체 검토) / 협업 보고 #1 때 메인 세션 작업물을 Brian에게 연다 / 프로필 작성자는 Brian.
- 잴 것(Hangul-2 시험, Hangul-1과 비교): Ji 수정 회차, Ji가 바꾼 문장 비율(스크립트로), Brian 예측 적중률.
- 피할 것: 과정_기록 #3(Ji 수정마다 규칙 추출 → 규칙 지키기가 목표), #39(예문 베끼기), #64("지난 지적 피하기" 목록 → 땜질), brand_voice_analysis(11-21, 인용 38개 중 8개가 AI 문장).

**Hangul-1**
- 대사 최종본 [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_FINAL.md](../../../production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_FINAL.md)(Ji 확정 2026-12-13), outline v3(Ji 확인 2026-12-13). 레슨 계획 Hangul-1 세 행(꼭 이해시킬 것 1, 배경, 받침)을 FINAL에 맞춤(Ji 2026-12-13).
- 시험판: v13_dwight_04, v14_brian_05(둘 다 outline v3로, 메인 작업물 없이 씀). 맥락은 레슨 폴더 인덱스 [1_Introduction_to_Hangul.md](../../../production/02_Hangul/1_Introduction_to_Hangul/1_Introduction_to_Hangul.md).
- 과정 기록: [02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/feedback/261213_Hangul-1_FINAL_과정보고.md](../../../production/02_Hangul/1_Introduction_to_Hangul/feedback/261213_Hangul-1_FINAL_과정보고.md).

**Hangul-2**
- outline v1: [02_product/02_course_creation/production/02_Hangul/2_Consonants/outline/Hangul-2_outline_v1.md](../../../production/02_Hangul/2_Consonants/outline/Hangul-2_outline_v1.md)(메인 세션, outline_guide_v3_초안, **Ji 확인 전**). 레슨 폴더 인덱스 [2_Consonants.md](../../../production/02_Hangul/2_Consonants/2_Consonants.md).
- Hangul 섹션 재료 검토(2026-12-13 22:29 보고): 레슨 계획 Hangul-1~7 Ji 확인, 확인 필요 행 0. 구멍은 Hangul-2~7 production outline 없음(Hangul-2만 v1), outline_guide가 초안, Hangul-4 outline_ji 오타(압/앞)와 Closure 자리, Hangul-5 규칙 목록 없음, Hangul-6 outline_ji 없음, Hangul-7 첨부 자료 위치 모름.
- Ji 결정(23:09): Hangul-2 outline은 메인 세션이 씀 / **dwight는 Brian 갱신안을 Ji가 "응"한 뒤 시작** / outline_guide v3 확정은 Hangul-2 outline 뒤.

## 4. grilling에서 물을 것 (답 없음)

질문의 전문, 의도, 추천은 2026-12-13 23:25 메인 세션 보고와 Brian 협업 보고에 있다. 한 round에 둘까지.

**Brian 질문(먼저)**
- Q1. 협업 보고 §6 원리 여섯 중 1·2·3·6은 Hangul-2 지시서에, 4·5는 "시험"으로 넣을까(추천: 응).
- Q2. 설득 문장과 학생 물음을 지운 이유가 "코스를 산 학생이라 설득이 필요 없다"인가(추천, 추정: 응).
- Q3. 레슨 계획 Hangul-1 "꼭 이해시킬 것 3"의 앞 절반("비교하는 데만 쓴다")은 FINAL에서 뺀 것인가(추천: 뺀 것, 레슨 계획 행도 FINAL에 맞춤). 응이면 Hangul-2 outline v1 3-2 "헷갈릴 지점"의 근거를 Hangul-2 레슨 계획 321행("romanization 비교")으로 바꾼다.
- Q4. 예측 대리 셈 63.8%를 판정사례표에 "Ji 1차 고르기(대리)"로 넣을까(추천: 응).
- Q5. 기능별 최고 예를 실례집 §11-4에, dwight_guide에 "읽지 않음" 줄과 같이 넣을까(추천: 응, 둘을 꼭 같이).
- Q6. 프로필 정식 자리를 [02_product/02_course_creation/instructions/05_self-improve/Ji_목소리_프로필.md](../Ji_목소리_프로필.md)로 할까(추천: 응).
- Q7. raw Ji_draft나 outline_ji를 쓸 때 AI 도움을 받은 적이 있나(추천: 기억나는 파일만 짚기).
- Q8. Brian MEMORY.md "지금 상태"에 두 보고와 Q1~Q7 한 줄을 더할까(추천: 응).

**메인 세션 질문**
- A. Hangul-2 outline v1 확인 + ㄴ·ㅁ이 ㄷ·ㅂ처럼 들리는 이유를 Korean Linguist(YT-Hangul-2-5, denasalization) 설명으로 + 레슨 계획 레슨 사이 두 행(Hangul-1 "→ Hangul-2", Hangul-2 "← Hangul-1": ㄹ, 화면의 ㅇ no sound, 받침 unreleased와 "닫은 dad가 아니다")을 넣을까(추천: 응).

**Brian 갱신안 G1~G7(협업 보고 §9, 넣지 않음)**: G1 프로필 이동 / G2 실례집 §11-4 / G3 dwight_guide §3-1 새 6번(프로필 읽기와 재독, §11-4 제외) / G4 brian_guide(평가 기준, 협업 보고 단계, S1) / G5 revision_guide_v1 §3 / G6 production_guide_v3 §4 포인터 / G7 과정_기록 #66. 순서 G1 → G2·G3 같이 → 나머지. Ji "응" 뒤 넣는다.

## 5. grilling이 닿을 수 있는 더 큰 갈래 (메인 세션 판단, Ji에게 물을지 정할 것)

1. **지속개선 순환의 모양**: 레슨마다 "dwight 작성 → Brian 검토·수정 → Ji 판정 → Brian 협업 보고 → 프로필·실례집·지시서 갱신안 → Ji 응"을 고정 단계로 할지, 어디에 둘지(revision_guide, production_guide_v3 §4, brian_guide).
2. **셀프 퀄리티 피드백의 기준**: Ji 판정 없이 agent가 스스로 받는 피드백은 무엇인가(Brian 1차 검토, 프로필 대조, 예측과 적중). 계획의 지표 셋(수정 회차, 바뀐 문장 비율, 예측 적중률)을 레슨마다 어디에 쌓을지.
3. **계획 원본 위치**: vault 밖 plan 파일을 vault 안(예: [01_inbox/](../../../../../01_inbox/) 또는 과정_기록 행)으로 옮길지.
4. **Hangul-2 순서**: outline 확인 → 갱신안 → dwight 지시서(메인 세션이 씀, dwight_guide §7 칸) → dwight → Brian 검토·수정 → S1 calibration → Ji. dwight 지시서 칸 2 입력의 연관 레슨 대사는 Hangul-1 FINAL.

## 6. 미뤄 둔 일 (이 grilling과 별개, 잊지 말 것)

- [16_handoff_Brian_세션.md](../261224_brian-memory_before_audit/16_handoff_Brian_세션.md) 15행·117행 갱신(Brian에게 시킬 것을 다시 정한 뒤, Ji 2026-12-13).
- 비어 있는 [_archive/261212_Hangul_draft/](../../../../../_archive/261212_Hangul_draft/)를 가리키는 `01_inbox` 파일 다섯(261213_Brian_dwight수정_audit_handoff, 261212_Brian_Hangul-1_handoff, 261212_brian_dwight_계획, 261212_대사가이드_최적화_계획, brian_walkthru). 위와 같이 고칠 안을 내고 Ji 응 뒤.
- revision_guide 내용(ji판 먼저, 그다음 outline 등. [261213_Hangul-1_ji_01_grilling.md](../261224_brian-memory_before_audit/grilling/261213_Hangul-1_ji_01_grilling.md) 남은 할 일).
- 대사_guide v4 §5-7: 인사는 Ji가 따로 정한 레슨에만.
- Brian 판정사례표에 "Ji 직접" 기록. Brian 제작총괄 역할(별도 세션).
- Hangul-1 conti(4부 romanization d, p, a, i, n은 추정, conti 때 확인).
