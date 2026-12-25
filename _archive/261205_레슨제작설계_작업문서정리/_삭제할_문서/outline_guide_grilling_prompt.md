# outline_guide grilling 세션 prompt

작성: 2026-12-04, outline_guide 작성 세션(Hangul-6 outline을 만든 세션)이 Ji의 요청으로 썼다.
대상: outline_guide.md를 Ji와 grilling으로 기획하는 새 세션의 Agent.

## 이 세션의 일

Hangul-6 outline 1차·2차를 만든 과정을 토대로, Ji와 grilling 인터뷰를 해서 outline_guide.md에 outline을 어떻게 짜야 하는지 기획한다(Ji 진행 순서, 2026-12-04: Ji가 Hangul-6 outline을 확인하고 finalize한 뒤 grilling).
- 질문은 vault 안의 `grilling` 스킬([.claude/skills/grilling/SKILL.md](../../../.claude/skills/grilling/SKILL.md))과 CLAUDE.md §3을 따른다. 라운드로 묶고, 질문마다 번호, 추천 답, 본질 점검 줄(CLAUDE.md §6-5)을 단다.
- 이 세션은 가이드 작업이라 레슨 제작이 아니다. 파일을 고치기 전에 이해한 것을 보이고 Ji의 "응"을 받는다(CLAUDE.md §6-2, Hard Stop 1). grilling이 끝나 Ji가 공유된 이해를 확인하기 전에는 가이드를 고쳐 쓰지 않는다.

**시작할 때 Ji에게 먼저 확인할 것 하나**: Hangul-6 outline1 v8과 outline2 v4는 이 prompt를 쓸 때 Ji 확인 전이었다. 이 둘을 확정 판으로 기록할지 묻는다. 확정이면 레슨 계획 Hangul-6 상태 칸에 적는다(production_guide_v3 §3, 적는 모양은 레슨 계획 머리 "고칠 때").

## 먼저 읽을 것

1. [01_inbox/conversation_log/conversation_log.md](../../../01_inbox/conversation_log/conversation_log.md)의 2026-12-04 항목(13:38부터 끝까지). 이 세션의 피드백 원문과 결정이 다 있다.
2. [outline_guide.md](../../261214_셀프지속개선_옛가이드/outline_guide.md) 전체. 지금 상태는 Hangul-6 1차 v1 방식(§3), 형식(§4), Ji 피드백에서 배운 것(§5, 1차 v1~v4와 2차 v1~v3), 아직 정하지 않은 것(§6).
3. [production_guide_v3.md](../../../02_product/02_course_creation/instructions/production_guide_v3.md) 전체.
4. [가이드문서_작업_context.md §4-3](<가이드문서_작업_context.md#4-3. outline_guide>)(outline_guide), §4-5(outline의 언어와 대사 퀄리티), §4-6(수정기록 재료).
5. Hangul-6 산출물: [02_product/02_course_creation/production/02_Hangul/6_Spacing_Special_Rules_띄어쓰기_사이시옷/](../../../02_product/02_course_creation/production/02_Hangul/6_Spacing_Special_Rules_띄어쓰기_사이시옷/)
   - `outline1/`: v1~v8과 수정기록 7개. v1~v5는 1차 피드백, v6~v8은 2차 피드백이 1차까지 바꾼 것.
   - `outline2/`: v1~v4와 수정기록 3개. v1이 처음 2차 형식, v4가 지금 판.
   - 수정기록마다 "결과 확인"이 있다. Ji의 수정이 레슨 계획에 이미 있던 판단인지 아닌지 적었다. 가이드가 무엇을 미리 잡았어야 했는지 보는 재료다.
6. 옛 대사 가이드 [_archive/261201_대사_프로세스_update/instructions/대사_guide_v1.md](../../261201_대사_프로세스_update/instructions/대사_guide_v1.md) (Ji 요청). 이 당시에는 outline과 대사를 따로 나누지 않아서, 지금 outline_guide가 맡을 것이 섞여 있다. 보관 자료라 지시로 쓰지 않고(Hard Stop 7) 가져올 후보로만 본다.
   - 참고: `대사_guide_v2.md`는 아직 제목 한 줄뿐이다. v1의 어느 부분이 outline_guide로, 어느 부분이 대사_guide_v2로 갈지 정하지 않으면 둘 다 빠지거나 두 곳에 들어간다(CLAUDE.md §5).

## 대사_guide_v1에서 outline_guide로 가져올 후보 (이전 세션 Agent가 본 것, Ji 확인 전)

| v1 자리 | 내용 | outline과 닿는 점 |
|---|---|---|
| §1 "대사 작업의 본질" 첫 문단 | 학생이 다음 것을 이해하는 데 필요한 것을 먼저 놓는 순서, 놓을 때마다 왜 지금 듣는지 납득, 앞에서 놓은 것이 뒤에서 다시 쓰여 맞물림, 헷갈릴 개념을 미리 예측해 나눠 정의, 아는 것에서 출발해 핵심 원리를 짚음, 논리로 설명할 것과 직관으로 익힐 것 구분 | 거의 전부 outline의 논리다. Hangul-6에서 Ji가 "맥락이 먼저다"(2차 v3 피드백)로 다시 짚은 것이 "왜 지금 납득"과 같다 |
| §0 둘째 항목 | 레슨 전체 구성을 먼저 세우고, 그 안에서 지금 부분이 맡는 것을 핵심, 앞뒤에서 한 말, 바로 앞뒤 문단으로 정한다 | 1차(전체 구성)와 2차(부분이 맡는 것)의 순서와 같다 |
| §1-1 브랜드 | Language Core, 문법은 OS, Translation Trap, Active learning(학생이 먼저 예측해 보게) | 레슨 설계 원칙이라 outline 몫일 수 있다 |
| §1-2 Agent 설정 | 성인이 되어 한국어를 독학한 영어 원어민 + college professor·코스 디자이너·pedagogy 전문가. 무엇이 헷갈릴지, 그 생각이 드는 바로 그 자리에서 다룬다. 본질에 비춰 더 나은 방향이면 제안한다 | 헷갈릴 지점을 어디에 둘지는 outline 몫. 영어 원어민 설정은 대사 몫 |
| §4 흐름 | 문단이 끝날 때 학생 머릿속에 생기는 질문이 다음 문단을 연다. 레슨 핵심 한 줄, 학생은 처음부터 무엇에 관한 레슨인지 안다. 확인 질문 "학생이 여기서 '왜 이 얘기를 하지?'라고 생각하는가?" | 2차의 "왜 지금" 칸과 같은 일. Hangul-6 6-3(뼈해장국 → "왜 뼛해장국이 아니지?")이 실례 |
| §5 첫 항목 | 학생이 지금 아는 것 위에서 말한다. 아직 모르는 것을 아는 것처럼 전제하지 않고, 이미 아는 것을 새것처럼 다시 가르치지 않는다. 반복은 새로 주는 것이 있는지로 판단 | Ji의 새 원칙(같은 섹션 앞 레슨에서 자세히 다룬 것은 다시 자세히 설명하지 않는다, 2차 v3 피드백)과 학생 칸 과장 금지(2차 v1 피드백)와 같다 |
| §8 피드백을 규칙으로 만들지 않는다 | Ji의 수정은 그 자리의 판단이다. 일반화하면 규칙을 지키느라 학생을 못 본다. 반영할 때는 그 이유가 어느 원칙에서 나왔는지 본다 | outline_guide §5의 "배운 것"을 가이드 원칙으로 옮길 때 그대로 걸린다. CLAUDE.md §6-1(공통 원인 하나 + 판별 질문)과 같은 방향 |
| §9 Ji에게 보이기 전에 학생으로 듣는다 | Ji의 검수는 Ji만 판단할 수 있는 것에 쓰여야 한다. 의도를 모르는 청자(lesson-listener) | outline 셀프 검토(production_guide_v3 §3, 미정)의 재료 |

대사 몫으로 보이는 것: §2(Ji가 학생 한 명에게 하는 말, 질문·명령), §3(말로 자연스러운 영어), §6(용어 표기), §7(CLEAR·4MAT를 쓴 자리를 HTML 주석에). 이것도 Ji와 확인한다.

## grilling 재료: 이번 세션에서 나온 Ji의 방향

- **2차를 본 Ji 피드백이 1차까지 바꾸는 일을 최소화하게 outline_guide를 설계한다**(Ji 2026-12-04). Hangul-6은 2차 v1~v3 피드백으로 1차가 v5에서 v8까지 갔다. 단 옛 부분 7(어떻게 읽나)을 없앤 것은 Ji가 그때 새로 정한 것이라 1차의 탓이 아니다(Ji). 2차 피드백 가운데 1차에 걸린 것: 부분 순서(역사 먼저), 물고기 뺌(주제와 무관한 예), 예외 축소, 새집 위치, 논리의 방향(글자에서 소리로), 맥락 먼저(간판 먼저), 앞 레슨 반복 금지. 각각 1차를 쓸 때 어떤 원칙이 있었으면 미리 잡혔을지가 질문거리다.
- **2차 칸 형식은 잠정 표준**(Ji 2026-12-04): 늘 있는 칸은 이해할 것, 왜 지금, 예, 화면이다. 필요할 때만 헷갈릴 지점, 말하지 않을 것을 둔다. 맨 앞에는 §0 대사 Agent에게 넘기는 결정을 둔다. grilling에서 develop한다.
- **Ji가 outline_guide에 꼭 명시하라고 한 것**: 맥락이 먼저다. 학생이 지금 이 얘기를 하는 이유를 납득해야 한다(2차 v3 피드백).
- **grilling 때 염두에 두라고 한 것**: 같은 섹션의 다른 레슨에서 자세히 다룬 내용은 다시 자세히 설명하지 않는다(2차 v3 피드백).
- **Ji가 2차 v2에서 짚은 것**: 학생은 글을 보고 소리 내어 읽는 법을 배운다. 규칙을 만드는 쪽의 방향(소리에서 표기로)으로 설명하면 학생에게 paradox가 된다. 땜질하지 말고 레슨 전체를 보라.

## 아직 정하지 않은 것 (outline_guide §6에서, grilling 후보)

outline_ji가 있는 레슨에서 쓰는 방식(다음 레슨 Hangul-1), 다른 섹션에서도 쓸 학생 위치 기준, outline 1차의 Ji 확인 형식, 2차의 언어(대사 단계에서 시험 예정), 화면 칸과 display_guide의 경계, ji_intention §1 항목을 1차와 2차에 나누기, 레슨 계획과 outline_ji가 어긋날 때 보고하는 법, golden sample, 셀프 검토. 어느 것이 지금 정할 수 있는 frontier인지는 grilling 스킬대로 나눈다.

## 이 세션 밖에 남은 일 (보고만 된 것, Ji 결정 전)

- `02_course_creation.md`의 input_guide 행이 "작성 전"으로 남아 있다(지금은 초안).
- 레슨 계획 머리 상태 줄에 "코스 공통 표 3행"이라 적혀 있다. 지금은 행이 더 많다.
- [outline_agent_필요사항.md §3-3](<outline_agent_필요사항.md#3-3. 수강생 공통 전제 [확정 O20]>)의 "자리: 아직 없다"가 낡았다(수강생 공통 전제는 레슨 계획 코스 공통 표 첫 행에 들어감).
- Hangul-4 outline_ji의 "숫소"는 표준어가 "수소"다.
- outline 다음 순서(grilling 뒤): Hangul-6 대사 step으로 2차 언어 시험, 그다음 Hangul-1(1차 한국어 서술, outline_ji 있음), Hangul-5.
