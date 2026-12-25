# 레슨 계획 작업 세션 시작 prompt: 한글 섹션

작성: 2026-12-03, `input_guide` 세션(Agent)이 Ji의 요청으로 썼다.
대상: 레슨 계획([02_product/02_course_creation/production/lesson_plan_input.md](../../../02_product/02_course_creation/production/lesson_plan_input.md))에 한글 섹션(Hangul-1~7)을 채우는 세션의 Agent.

## 이 세션의 일

한글 섹션 7개 레슨의 레슨 계획을 만들고, Ji의 섹션 확인을 받는다. 레슨 계획이 실제 레슨으로 처음 채워지는 세션이라, 채우면서 레슨 계획의 형식도 Ji와 함께 다듬는다.

## 왜 이 일이 있나: 레슨 계획과 input_guide가 나온 경위

- **레슨 제작의 목표**: outline 1차에서 Ji가 고치는 것이 Ji가 그 자리에서 새로 내리는 판단뿐이게 한다. Ji가 이미 내린 판단을 다시 고치게 되면 Ji의 검수가 Agent의 일을 대신한다.
- **문제**: Ji의 판단이 여러 곳에 흩어져 있다. Curriculum Map V8의 Title·brainstorm·비고, `02_product/lessons/`의 outline_ji, raw 첫머리 Ji 메모, golden sample 작업물. 지난 작업에서 Agent가 이것을 놓친 이유는 몰라서가 아니었다.
  - 1-3: Agent가 정리한 레슨 주제 시트(lesson_topic_agent)에 레슨 핵심과 1-2와 이어지는 논리가 빠졌고, outline_ji에 이미 답이 있는 것을 Ji에게 다시 물었다. Ji의 의도가 Agent가 raw에서 뽑은 줄과 같은 무게로 섞여서 묻혔다.
  - 1-2: "요 VS 니다 차이는 1-10에서 가르친다고 예고"가 V8 brainstorm에 있었지만 작업 구조상 그 자료를 읽지 않았다.
- **설계 순서**: `outline_guide` 세션이 먼저 "outline Agent가 input에서 무엇을 받아야 하나"를 Ji와 정했다([outline_agent_필요사항.md](outline_agent_필요사항.md)). input_guide 세션(2026-12-03)이 그것으로 input을 기획했다.
- **input_guide 세션에서 Ji가 정한 것**
  - step 0은 레슨마다가 아니라 레벨(섹션)마다 한 번, 그 레벨을 제작하기 전에 한다. 산출물은 레슨별 input 파일이 아니라 레슨 계획 md 파일 하나다. Ji는 레벨 묶음으로 한 번 확인한다(Ji 확인 자리 다섯 곳 가운데 맨 앞).
  - outline Agent가 받는 레슨 내용 input은 레슨 계획 하나다. 출처는 필요할 때 연다. outline_ji가 있으면 반드시 읽는다. 흐름과 꼭 넣을 것·피할 것은 outline_ji에 두고 레슨 계획으로 옮기지 않는다.
  - Ji가 아무것도 쓰지 않은 레슨도 칸을 다 채워 넘긴다. outline Agent가 계획 초안을 쓰지 않는다.
  - 관련 레슨은 "개념" 같은 표준 용어 키로 찾지 않는다. 예를 들어 "습니다"와 "formal high"는 이어져 있는데 이름이 달라 끊긴다. 그래서 레슨 사이는 문장 링크로 양쪽 항목에 쓰고, 개요 표의 레슨 핵심 문장으로 뜻을 찾게 했다.
  - 표시는 줄 끝 꼬리표가 아니라 별도 열에 쓴다. 구분은 glossary §2의 근거와 참고 정의를 따른다.
    - 확정 근거: Ji가 최종 확인한 것
    - 기록 근거: Ji의 예전 판단 기록이라 바뀔 수 있는 것
    - 참고: Agent의 추측과 참고 자료
    - 확인 필요
  - Ji_draft는 Ji가 예전에 쓴 초안이지만 지금 기준이 아니라서 참고다. 기록 근거가 Ji_draft를 base로 쓰라고 지정하면 따르지도 버리지도 말고 Ji에게 묻는다. 기록 근거끼리 다를 때도 Agent가 고르지 않고 묻는다.
  - V8은 순서, 식별자, Title의 정본이다. 레슨 계획의 Title은 사본이다.
  - 레슨 계획을 고치는 규칙(레슨 계획 머리 "고칠 때")과 input_guide §6은 잠정이다. revision_guide가 모든 수정을 다룰 때 다시 정한다.

## 레슨 계획은 초안이다 (Ji 강조)

- `lesson_plan_input.md`는 형식 초안이다. 칸, 구분, 짜임, 예시 항목(1-2, 1-3, 1-10)은 실제 레슨으로 검증된 적이 없다.
- 이 틀 안에서만 생각하지 않는다. 채우다가 Ji의 판단이 들어갈 칸이 없거나, 두 칸이 겹치거나, outline Agent가 읽기 어렵거나, 이 틀로는 판별 질문을 통과하지 못하는 곳이 보이면 형식을 고치는 것까지 염두에 둔다.
- 형식을 고칠 일이 보이면 그때그때 Ji에게 올린다. 무엇이 걸렸는지, 어떻게 고칠지, 왜 그게 판별 질문에 맞는지를 함께 쓴다. Ji가 "응"하면 레슨 계획 머리와 input_guide를 함께 고친다. input_guide는 `production/` 밖이라 고칠 때마다 Ji 승인을 받는다.
- 레슨 계획 머리와 input_guide §2에는 "Level 1을 채우는 세션에서 형식을 검토한다"고 적혀 있다. Ji가 한글 섹션을 먼저 하기로 했으니, 이 세션이 그 첫 검토 세션이다. 그 문구를 고칠지는 Ji에게 물어 정한다.
- 판단 기준은 형식이 아니라 input_guide §1의 판별 질문이다: outline Agent가 레슨 계획만 보고도, 이 레슨에 대해 Ji가 이미 내린 판단 중 출처에서 따로 찾아야 하는 것이 하나도 없는가?

## 먼저 읽을 것 (이 순서)

1. [CLAUDE.md](../../../CLAUDE.md)
   - §1-1: 레슨 제작이다. 레슨 계획도 레슨 제작에 들어간다.
   - §6-5: output 전 본질 점검.
2. [02_product/02_course_creation/instructions/production_guide_v3.md §0](<../../../02_product/02_course_creation/instructions/production_guide_v3.md#0. 이 문서가 하는 일>)~[§3](<../../../02_product/02_course_creation/instructions/production_guide_v3.md#3. Ji 확인과 셀프 검토>)
3. [input_guide.md](../../../02_product/02_course_creation/instructions/01_input/input_guide.md) 전체. 초안이고 Ji 확인 전이다.
4. [02_product/02_course_creation/production/lesson_plan_input.md](../../../02_product/02_course_creation/production/lesson_plan_input.md)
   - 머리 전체
   - 예시 항목 셋: 형식이 어떻게 쓰이는지만 본다. 한글 섹션 내용과는 관계없다.
5. [02_product/02_course_creation/glossary.md §2](<../../../02_product/02_course_creation/glossary.md#2. 작업 용어>)의 근거, 참고, 레슨 계획 행

필요할 때만 열 것:
- 경위 원문: conversation_log 2026-12-03 12:42부터의 항목
- 가이드 작업 기록: [가이드문서_작업_context.md §4-2](<가이드문서_작업_context.md#4-2. input_guide>)
- ji_intention.md: CLAUDE.md §1-1 2가 정한 때

## 출발점: 한글 섹션에 흩어진 Ji의 판단 (2026-12-03 확인한 사실)

| 레슨 | 식별자 | Title | V8 brainstorm | V8 비고 | outline_ji | raw 폴더 | lesson_topic_agent 상태 |
|---|---|---|---|---|---|---|---|
| Hangul-1 | KWJ-L0004 | Introduction to Hangul | 249자 | 있음(레슨 계획 지시) | 있음 | 01_Ji_draft, 02_yt_md, 03_Amira | 초안 |
| Hangul-2 | KWJ-L0005 | Consonants | 410자 | 없음 | 있음 | 01_Ji_draft, 02_yt_md | 초안 |
| Hangul-3 | KWJ-L0006 | Vowels | 17자 | "outline_ji.md 보유" | 있음 | 01_Ji_draft, 02_yt_md, 03_Amira | outline_ji 대체 |
| Hangul-4 | KWJ-L0007 | Consonant types & Batchim | 214자 | 있음(레슨 계획 지시) | 있음 | 01_Ji_draft, 02_yt_md, 03_Amira, 06_ext_sources | 초안 |
| Hangul-5 | KWJ-L0008 | Sound Change rules | 122자 | 없음 | 있음 | 01_Ji_draft, 02_yt_md, 03_Amira, 06_ext_sources | 초안 |
| Hangul-6 | KWJ-L0009 | Spacing & Special Rules: 띄어쓰기 & 사이시옷 | 64자 | 없음 | 없음 | 02_yt_md, 04_HTSK | 초안 |
| Hangul-7 | KWJ-L0010 | How to memorize 한글 | 232자 | 없음 | 있음 | 01_Ji_draft | 초안 |

**기록 근거가 있는 곳**
- **V8**: `02_product/02_course_creation/00_curriculum_and_index/Korean Course Curriculum Map_V8.xlsx`의 Curriculum Map_V8 시트. Title, brainstorm(E열), 비고(F열)를 본다. 읽을 때는 [draft_tools.py](../../../02_product/02_course_creation/instructions/01_input/draft_tools.py)의 `_sheet_rows`를 쓴다(openpyxl).
- **outline_ji**: `02_product/lessons/02_Hangul/{레슨 폴더}/Hangul-N_outline_ji.md`(Hangul-6은 없음).
  - 같은 폴더에 Ji가 모은 자료가 있다.
    - Hangul-2: Consonant visualization 이미지, Stroke Order 영상
    - Hangul-3: 영상 2개
    - Hangul-7: 영상 1개
  - 자료 메모에 적는다.
- **raw 첫머리 Ji 메모**: `02_product/01_raw/01_by_level_lesson/02_Hangul/`의 레슨별 폴더. 파일마다 첫머리에 Ji 메모가 있는지 본다.
  - 예: "Ji 메모"를 찾아보니 Hangul-1의 Ji_draft와 Miss Vicky 받침 영상 md, Hangul-6의 Go Billy 사이시옷 md에 있었다. 전수 확인은 이 세션에서 한다.
  - Ji는 한 raw 파일을 여러 레슨에 복사하고, 사본마다 그 레슨과 관련 없는 내용을 지웠다. 그래서 어느 레슨 폴더에 있는지도 Ji의 매핑 판단이다.
- **ji_intention.md**: 한글 섹션을 직접 다룬 항목은 없다.

**참고(재료)**
- lesson_topic_agent 시트(F~K열): Agent가 정리한 초안. 레슨 계획을 처음 만들 때만 재료로 쓴다. Hangul-3 행은 "outline_ji.md로 대체"다.
- Ji_draft(01_Ji_draft): outdated라서 참고. 다만 Ji 메모가 첫머리에 있으면 그 메모는 기록 근거다.
- raw 본문: 02_yt_md, 03_Amira, 04_HTSK.
- `06_ext_sources`: input_guide의 참고 자료 목록에 없는 폴더다(Hangul-4, 5). 참고로 다루고, 목록에 넣을지는 Ji에게 보고한다.
- 실제 폴더와 파일이 index 엑셀(`02_Hangul/Raw_files_new.xlsx` 포함)보다 우선한다(CLAUDE.md §10). raw는 읽기 전용이다.

## 일하는 법

- 레슨 제작 step 0이다. CLAUDE.md §1-1이 적용된다.
  - Ji의 의도는 가이드의 원칙으로 추측한다.
  - 내용에 관한 질문은 섹션 확인 때 한 번에 묶는다.
  - `production/` 안(레슨 계획)은 이 요청으로 승인된다. 범위는 한글 섹션 항목을 만들고, Ji 확인 전 항목을 고치는 데까지다.
  - 그 밖(input_guide, glossary, V8, CLAUDE.md, 다른 섹션의 예시 항목 내용)은 고치지 않고 보고한다.
- 형식에 관한 것은 위 "레슨 계획은 초안이다"대로 그때그때 올린다.
- 한글 섹션 항목은 레슨 계획의 "레슨 항목" 아래에 새 절로 만든다.
  - 개요 표의 Hangul-1~7 행에 구분, 레슨 핵심, 출처를 채운다.
  - Level 1 이후 레슨과 이어지는 곳은 그 레슨 항목에도 쓴다. 그 레벨이 아직 채워지지 않았으면 "링크만" 항목으로 만든다(input_guide §4).
- 한글 섹션에는 golden sample이 없다.
- 판단이 든 output마다 본질 점검 줄을 붙인다(CLAUDE.md §6-5, hook이 매 turn 넣는다).
- 매 답변을 conversation_log에 기록한다(hook marker 포함).

## 끝나는 조건

1. Hangul-1~7의 개요 표 행과 레슨 항목을 채웠다. input_guide §1의 판별 질문을 레슨마다 통과한다.
2. Ji의 섹션 확인을 받고, 구분을 레슨 계획 머리의 규칙대로 바꿨다.
3. 형식을 고쳤다면 레슨 계획 머리와 input_guide가 서로 맞고, 둘 다 Ji 확인을 받았다. 다음 섹션(Level 1)에 넘길 형식 메모가 있으면 남겼다.
4. Ji에게 끝을 보고할 때는 맨 앞에 이 세션의 의도가 결과의 어디서 이뤄졌는지 쓴다. 의도는 한글 섹션의 Ji 판단이 outline Agent에게 빠짐없이, 무게가 보이게 닿는 것이다. 경로, 수치, dash 점검은 그 아래에 둔다(CLAUDE.md §6-4).
