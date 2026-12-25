# 레슨 영상 콘티 production guide

상태: v1 (2026-11-19). 2026-11-21 브랜드, Agent 역할, 대사 기준을 [대사_guide_v1.md](../261201_대사_프로세스_update/instructions/대사_guide_v1.md)로 옮기고 이 문서는 제작 절차 가이드로 정리했다. Ji 검수 전.
대상: 레슨별 영상 콘티(Ji가 읽을 대사 + 영상 AI용 화면 지시)를 만드는 Agent.
**이 문서는 제작 절차의 지시서다.** 누가 무엇을 위해 어떤 기준으로 대사를 쓰는지(브랜드, Agent 역할, 대사 원칙)는 [대사_guide_v1.md](../261201_대사_프로세스_update/instructions/대사_guide_v1.md)를 따른다. `instruction_v1.md`, `instruction_v2.md`는 보관용이며 지시서로 쓰지 않는다.
산출물의 정체: 사람도 읽고 AI도 읽는 영상 설계서다. AI 입장에서는 VISUAL/VOICEOVER 필드를 그대로 영상, 음성 생성 AI 프롬프트로 넣고, Ji 입장에서는 바로 읽고, 수정하며 필요하면 직접 촬영,편집에도 참고한다.
근거: [제작audit_1118](../261118_제작audit/) (1단계 Ji 대사 기준, 2단계 실패 원인 진단, 3단계 시스템 설계). 규칙이 왜 생겼는지는 거기에 있다. 여기에 다시 쓰지 않는다.

---

## 1. 레슨 하나의 제작 단계

GOLDEN SAMPLE 레슨(Curriculum Map V8 비고에 표시된 1-1, 1-2, 2-1, 2-2)은 이 단계를 돌리지 않는다.

파일 이름의 `{L}`은 `레벨-레슨`이다(예: `1-3`). 레슨 파일은 모두 해당 레슨 폴더 `02_product/lessons/Level_{레벨}/{레슨 폴더}/`에 둔다. 폴더 이름은 raw 폴더(`01_raw/01_by_level_lesson/`)와 같게 한다.

| Step | 누가 | 산출물 |
|---|---|---|
| 1 레슨 주제 정리 | Agent | lesson_topic_agent 시트의 해당 행 |
| 2 confirm 문서 | Agent | `{L}_confirm.md` |
| 3 Ji 피드백 + 인터뷰 | Ji → Agent | `{L}_confirm.md`의 Ji 답변란, 하단 인터뷰 기록 |
| 4 집필 | Agent | (Step 5에 포함) |
| 5 자체 점검 + 화면 지시 | Agent | `{L}_claude_v1.md` |
| 6 Ji 수정 | Ji | `{L}_ji_edit_v1.md` |
| 7 반영본 | Agent | `{L}_claude_v2.md` |
| 8 수정에서 배우기 | (미정) | 작업이전선행필요 3번에서 설계 |

### Step 1. 레슨 주제 정리 (lesson_topic_agent 시트)

- 위치: [Curriculum Map V8](<../../02_product/02_course_creation/00_curriculum_and_index/Korean Course Curriculum Map_V8.xlsx>)의 `lesson_topic_agent` 시트. 레슨 하나가 한 행이다.
- 칸: A 레슨 식별자, B Ji 레벨, C Ji 레슨, D Ji 레슨 Title, E Ji brainstorm 원문, F 정리된 레슨 주제, G 영어와 다르게 작동하는 지점(Agent 제안), H 이미 배운 것(선행 레슨), I 다른 레슨으로 미룰 것, J 근거 Ref_No, K 확인 필요, L 상태.
- 이 행이 이후 모든 단계의 기준이다. F~K는 Lesson Brief의 추측 칸 역할을 한다.
- 행이 아직 없으면 같은 규칙으로 먼저 채운다: E는 본 시트 원문을 글자 그대로, F는 E 항목을 하나도 빼지 않고 자료에만 있는 것은 `[자료]` 표시, G는 근거가 있을 때만, J에 근거 Ref_No. 자료 규칙은 §2.
- **Ji가 쓴 것(E), 자료에 있는 것(F의 `[자료]`, J), Agent 제안(G)을 섞지 않는다.**

### Step 2. confirm 문서 작성 (`{L}_confirm.md`)

목적: Ji가 F, G, H, I, K를 빠르게 확인하고 판단을 적게 한다.

- 이 문서는 Ji에게 보여주는 작업 문서다. i-have-adhd, get-to-the-point-skill을 적용한다. Ji의 읽는 양은 최소로, 내용은 빠짐없이.
- 두괄식. 맨 위에 "Ji가 판단할 것 N개"와 그 목록을 둔다.
- F, G, H, I, K 순서로 칸마다 한 묶음. 각 묶음은 Agent 정리 3~7줄 + `**Ji 답변:**` 빈칸. 근거 Ref_No는 줄 끝에 짧게.
- 시트 내용을 그대로 붙이지 않는다. 같은 내용을 줄이고, 판단이 필요한 지점을 질문으로 바꾼다. 판단이 필요 없는 칸은 "확인만" 한 줄로 둔다.
- 아래 세 가지는 Ji만 판단할 수 있으므로([대사_guide_v1.md §1-2](<../261201_대사_프로세스_update/instructions/대사_guide_v1.md#1-2. 너(Agent)의 역할>)) 시트에 근거가 없어도 반드시 묻는다. 형식은 질문 하나 + Agent 추측 하나:
  - 이 레슨의 핵심 한 줄(영어와 다른 지점 또는 학생이 겪을 문제)은?
  - 뺄 것, 묶을 것, 클립·화면으로 보여줄 것은?
  - Ji가 원어민으로서 넣고 싶은 감각, 경험, 반박할 통념은?
- outline_ji가 있는 레슨은 outline_ji를 먼저 읽고, outline_ji가 이미 답한 것은 묻지 않는다. 그 내용은 "outline_ji 반영" 한 줄로 보여 준다.
- 맨 아래에 `## 인터뷰 기록` 머리글만 만들어 둔다.

### Step 3. Ji 피드백과 인터뷰

1. Ji가 `{L}_confirm.md`의 Ji 답변란에 직접 쓴다. 한국어, 메모 형태 모두 된다.
2. Agent는 답변을 읽고, 답변 외에 집필 전에 확인이 더 필요한 것만 골라 인터뷰한다. 인터뷰는 [lesson-coauthor-interview](../261201_대사_프로세스_update/old_skills/lesson-coauthor-interview/SKILL.md) 스킬의 장면 B로 한다.
3. 인터뷰는 `{L}_confirm.md` 하단 `## 인터뷰 기록`에 질문, Agent 추측, Ji 답을 원문 그대로 append한다.
4. 마지막에 "집필 기준 요약" 5줄 이내를 인터뷰 기록 아래에 쓰고 Ji의 yes를 받는다: 핵심 한 줄, 흐름 뼈대(소주제 순서와 각 소주제가 답하는 학생 질문), 뺄 것과 보여줄 것, Ji 관점, 핵심 예문.

### Step 4. 집필

**대사는 [대사_guide_v1.md](../261201_대사_프로세스_update/instructions/대사_guide_v1.md)를 따른다.** 집필 전에 처음부터 끝까지 읽는다.

- 입력은 이것만: lesson_topic_agent 해당 행, `{L}_confirm.md`(Ji 답변, 인터뷰, 집필 기준 요약), 직전 레슨의 최종 콘티(학생이 이미 아는 것), 대사_guide_v1.md.
- 가능하면 맥락이 깨끗한 subagent에게 위 입력만 주고 집필시킨다. 긴 작업 대화를 거친 Agent가 직접 쓰면 앞선 자료와 지시가 섞인다.
- **Ji의 지시를 살린다.** Ji가 뉘앙스, 강조, 느낌, 이유, 조건을 따로 지시했으면 집필에서 그대로 살린다. Ji가 준 메모와 문장은 Ji의 생각을 전하는 재료다. 대사_guide §1의 본질대로 쓰고, 문장 단위로 옮기지 않는다. Ji의 영어 문장은 대사_guide 기준으로 걸리는 곳만 다듬고, 바꾼 곳은 알린다(대사_guide §9).
- 집필 기준 요약에 없는 내용, 자료에 있지만 Ji가 고르지 않은 쓰임새 목록은 넣지 않는다.
- 대사 전체를 먼저 끝까지 이어서 쓴다. 화면 지시는 나중에 넣는다.
- 판단이 비어 있어 쓸 수 없으면 빈칸을 추측으로 채우지 말고 멈추고 묻는다.

### Step 5. 자체 점검과 화면 지시 (`{L}_claude_v1.md`)

1. **집필 기준 대조**: 집필 기준 요약의 항목이 대사에 모두 있는지, 없는 것을 넣지 않았는지.
2. **대사_guide_v1.md 대조**: §2~§5의 확인 질문으로 대사를 다시 본다.
3. anti-slop 2회(Tier A 전수, Tier B 몰림)와 humanizer. 판정은 도구가 아니라 [대사_guide_v1.md §3](<../261201_대사_프로세스_update/instructions/대사_guide_v1.md#3. 말로 자연스러운 영어가 먼저다>)이 한다.
4. 소리 내어 읽는 속도로 처음부터 끝까지 다시 읽는다.
5. 화면 지시(BEAT)를 넣는다(§3).
6. 검증: 경로 존재, 단어 수와 BEAT 수는 직접 센다, 출처 주석, em dash 0, 대사와 화면 지시의 타이밍 단어 일치.
7. `{L}_claude_v1.md`로 저장하고 Ji에게 보고한다. 판단이 필요한 것은 한 번에 하나씩 묻는다.

### Step 6. Ji 수정 (`{L}_ji_edit_v1.md`)

1. Ji가 요청하면 Agent가 `{L}_claude_v1.md`를 복사해 `{L}_ji_edit_v1.md`를 만든다. claude_v1은 고치지 않는다.
2. Ji가 ji_edit_v1 본문을 직접 읽으며 고친다. 이유는 고친 곳 바로 아래에 `<!-- Ji: 이유 -->`로 적는다. 말로 남기거나 한 줄이어도 된다.
3. Ji가 끝났다고 하면 Agent가 claude_v1과 ji_edit_v1을 비교해 문서 하단에 `## 수정 기록` 표를 만든다: 위치 | 원문 | 수정 | Ji 이유 | 해당 원칙(대사_guide_v1.md § 번호).
4. 이유가 비어 있는 수정은 한 번에 하나씩 Ji에게 묻고 표에 채운다. Agent가 이유를 추측해서 채우지 않는다. 질문은 [lesson-coauthor-interview](../261201_대사_프로세스_update/old_skills/lesson-coauthor-interview/SKILL.md) 스킬의 장면 A로 하고, 기록은 approach 파일이 아니라 이 `## 수정 기록` 표에 한다.

### Step 7. 반영본 (`{L}_claude_v2.md`)

- ji_edit_v1의 수정을 모두 반영한다.
- 같은 이유가 적용되는 곳이 Ji가 고치지 않은 부분에도 있으면 함께 고친다. 고친 곳은 v2 하단 `## v2 확장 반영` 표에 위치 | 바꾼 내용 | 근거가 된 Ji 수정 으로 적는다.
- 대사를 바꾼 BEAT는 화면 지시의 타이밍 단어도 함께 고친다.
- Ji에게 보고하고 확인을 받는다. 확인 중 Ji의 판단이 필요한 곳은 [lesson-coauthor-interview](../261201_대사_프로세스_update/old_skills/lesson-coauthor-interview/SKILL.md) 스킬의 장면 A로 묻는다. 확인된 v2가 그 레슨의 최종 콘티다.

### Step 8. 수정에서 배우기 (미정)

**Ji의 수정에서 배워 대사 품질이 계속 좋아지는 self-improving 시스템은 아직 갖추지 않았다.** [작업이전선행필요.md](../261118_제작audit/작업이전선행필요.md) 3번에서 설계한다([Process_Prompts.docx](../../02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/자료/Process_Prompts.docx) STEP 3~6 적용).

- 설계 전까지 레슨별 수정 기록은 Step 6의 `## 수정 기록` 표뿐이다.
- Ji의 수정을 규칙이나 사례 모음으로 일반화하지 않는다([대사_guide_v1.md §8](<../261201_대사_프로세스_update/instructions/대사_guide_v1.md#8. 피드백을 규칙으로 만들지 않는다>)).

---

## 2. 자료를 읽는 법

| 자료 | 성격 | 쓰는 법 |
|---|---|---|
| Curriculum Map V8의 `lesson_topic_agent` 시트 | 레슨 번호·순서와 레슨 주제 정리, Lesson Brief의 추측 칸 | 레슨 정보는 이 시트에서 읽는다. Step 1~4의 기준. `Curriculum Map_V8` 시트는 읽지 않는다(Step 1에서 행이 없는 레슨을 새로 채울 때 E열 원문을 옮기는 경우만 예외) |
| 출처 index xlsx ([00_curriculum_and_index](../../02_product/02_course_creation/00_curriculum_and_index/)) | 레슨별 매핑의 정본 | raw 트랙 폴더와 대조한다. 다르면 xlsx가 정답이고, 불일치를 보고한다 |
| outline_ji | Ji가 정한 흐름 | 있으면 기준 흐름으로 쓴다. 한국어 메모는 Ji가 대사로 전하려는 내용이다. 그 느낌과 뉘앙스를 살려 대사_guide §1의 설명 방식으로 쓰고, 문장 단위로 번역하지 않는다 |
| raw 상단 `Ji 메모:` | Ji의 자료 사용 지시 | 반드시 읽고 우선한다 |
| raw `01_Ji_draft` | Ji의 옛 Draft | 예시, 용어, 관찰을 가져온다. 흐름이 좋으면 따르고, 더 낫게 할 수 있으면 참고해서 보완한다. 어느 쪽인지와 이유를 주석에 남긴다. 다른 자료와 거의 같은 문장은 Ji 말투 근거로 쓰지 않는다 |
| raw `03_Amira` | Ji의 실제 수업 기록 | Ji 설명 방식의 근거. Day 20 Script는 AI 생성이라 쓰지 않는다 |
| raw `02_yt_md`, `04_HTSK` | 다른 사람이 만든 자료 | 사실, 원리, 상황, 설명 방식의 근거. 설명은 word for word로 베끼지 않는다. 예문은 그대로 복사하지 않는다 |
| 직전 레슨 최종 콘티 | 학생이 이미 아는 것 | 연결 고리와 학생 위치의 근거. 최종본이 없으면 lesson_topic_agent H열과 outline_ji |
| [05_teaching](../../05_teaching/05_teaching.md) CLEAR·4MAT | 설명 도구 | [대사_guide_v1.md §7](<../261201_대사_프로세스_update/instructions/대사_guide_v1.md#7. 설명 도구: CLEAR·4MAT>) |

- 출처 경로 찾기는 [01_raw.md](../../02_product/01_raw/01_raw.md). `_unmapped`는 읽지 않는다. `02_product/01_raw/`는 읽기 전용이다.
- **예문은 커리큘럼상 학생의 현재 위치로 정한다.** V8에서 이 레슨까지 배운 것으로 새로 만든다. 이 위치를 넘는 것은 빼거나, 꼭 필요하면 처음 나오기 직전에 한 번만 배울 레슨을 알려준다. 한글 발음법은 Hangul 섹션 소관이라 Level 1부터 다루지 않는다.

---

## 3. 콘티 형식

- 파일 맨 위 HTML 주석: 표기 안내, BEAT 유형, 레슨 공통 화면 규칙, 문서 정보(레슨, 상태, 대사 단어 수와 150wpm 기준 분량, BEAT 수와 유형 분포).
- `#` 섹션(Intro, Main Lesson, Closure 또는 Summary), `##` 소주제.
- 일반 본문 = Ji가 읽을 대사.
- 대사 안의 레슨·레벨 번호는 소리 내어 읽는 그대로 단어로 쓴다. 같은 레벨의 레슨은 "lesson nine", 다른 레벨의 레슨은 "Level two, lesson four", 레벨 전체는 "Level three". "1-9"나 "one-nine"은 대사에 쓰지 않는다. 정확한 번호(예: "Lesson 1-9")는 화면 라벨로 보여준다.
- `> **화면 지시** · BEAT N · 유형` = 영상 AI용 prompt. 유형은 Ji 화면, Motion Graphic, B-roll, Image.
- `> **화면 텍스트**` = 화면에 띄울 글자.
- HTML 주석 = CLEAR·4MAT, 출처, 제작 메모. 낭독하지 않는다.
- Closure는 뭘 배웠는지 일일이 다시 요약하지 않고 크게 묶어서 짚는다(1-3 피드백 S7, 1-1·1-2 Summary).

**BEAT 규칙**
- 화면 지시를 짤 때는 `technical-video-script` 스킬을 쓴다. 스킬과 아래 규칙이 부딪히면 아래 규칙을 따른다.
- **Show, don't tell. 학생은 화면을 보고 있다.** 화면이 전달하는 것(뜻 caption, 비교, 강조)은 대사로 다시 말하지 않는다. "화면 없이 들어도 이해되는 대사"를 목표로 하지 않는다.
  - 예: 1-1_draft_v2.md BEAT 12는 나는/너를/사랑해 아래 I/You/love를 같은 색으로 보여 주므로 대사로 "나는 means I"라고 말하지 않는다.
  - 예: 1-1_draft_v2.md BEAT 34처럼 저/저녁/집/치킨의 뜻을 화면에 보여 주면 대사로 "I, evening, home, chicken"을 낭독하지 않는다.
  - 단, 뜻을 말로 할지는 흐름으로 판단한다. 다음 문장이 그 뜻에 기대면 말로 한다(1-4 Ji 문답: "누구 means who"는 다음 문장 맥락상 유지).
- 대사에서 뺀 정보가 화면 지시에 실제로 들어 있는지 확인한다. 대사에 뜻이 없으면 caption 누락을 점검한다.
- BEAT 하나 = 대사 한 덩어리 = 화면 한 상태. 한 BEAT 안에서 화면이 바뀌면 "~ 발화 시"로 적는다.
- 타이밍은 대사 단어에 묶는다. 대사를 고치면 그 단어를 기준으로 삼은 화면 지시도 같이 고친다.
- 레슨 공통 화면 규칙은 맨 위에 한 번만 쓰고 BEAT마다 반복하지 않는다.
- Main Lesson의 번호 소주제가 바뀔 때마다 검은 화면에 소주제 제목을 띄우는 BEAT를 대사 없이 짧게 둔다. Ji 얼굴은 최소한으로 쓴다.
- 실존 인물 이미지는 필요한 대로 지시한다. 사용권 판단은 Ji가 한다. 쓸 수 없으면 예시를 바꾼다.
- BEAT 번호와 소주제 번호는 빈 번호 없이 매긴다.

---

## 4. 여러 레슨을 이어서 만들 때

- 커리큘럼 순서대로 집필한다. 앞 레슨 콘티가 확정되기 전에 뒤 레슨을 쓰면 "학생이 이미 아는 것"이 틀릴 수 있다.
- Step 1~3(주제 정리, confirm, 인터뷰)은 여러 레슨을 미리 몰아서 해도 된다. Step 4부터는 한 레슨씩 끝까지.
- Step 3이 끝나지 않은 레슨은 집필하지 않는다. 확인 대기로 멈춘다.
- 레슨 번호 예고는 V8에서 다시 확인한다. raw와 examples의 번호는 옛 커리큘럼일 수 있다.
- 매 레슨 Step 7(최종 콘티 확인)을 끝낸 뒤 다음 레슨 Step 4로 넘어간다.

---

## 5. 미정 사항

- Self-improving 시스템(Step 8): 작업이전선행필요 3번에서 설계한다. ji_edit모음.md는 Ji가 삭제했다(2026-11-21).
- technical-video-script 스킬 수정: 작업이전선행필요 5번. 수정 전까지는 §3 BEAT 규칙이 우선한다.
- 코스 제작 지도(02_course_creation.md)에 이 가이드와 대사_guide_v1.md 연결은 아직 하지 않았다.

다음 사항은 의도적으로 규칙으로 만들지 않았다. 레슨마다 흐름으로 판단한다: 레슨 하나에 개념을 몇 개 다룰지, 다음 레슨 미리보기를 넣을지, 앞 레슨을 불러오는 문장 형식, Ji 고유 용어를 소개하는 방식.
