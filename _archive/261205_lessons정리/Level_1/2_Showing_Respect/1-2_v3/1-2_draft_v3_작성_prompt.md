# 1-2 v3 작업: 새 제작 방식으로 1차 초안부터

## 0. 이 작업이 무엇인가

레슨 대사 제작 방식이 바뀌었다([production_guide_v2.md](../../../../261201_대사_프로세스_update/instructions/production_guide_v2.md)). 1-2가 이 방식을 처음 적용하는 레슨이다.
이 세션은 production_guide_v2 Step 4~6을 한다. 1-2 v3 1차 초안을 쓰고, 청자를 돌리고, 청자를 반영한 v4를 만들어 Ji에게 넘기는 데까지다. Ji 검수(Step 7)는 그다음이다.

- v3는 v2를 고친 판이 아니라 새로 쓰는 1차 초안이다. v2 문장을 확정 문장으로 보고 옮기지 않는다.
- 1-2 v2 작업 문서는 두 층으로 읽는다. 레슨의 큰 틀은 잠정 확정이고, 문장과 논리 연결 같은 세부는 비확정이다. 자세한 뜻은 [작업방식_재설계_prompt_v1.md §2-8](<../../../../261201_대사_프로세스_update/instructions/작업방식_재설계_prompt_v1.md#2-8. 1-2 적용 범위 (Ji 결정)>).

## 1. 기준 문서 (전체를 읽는다)

1. CLAUDE.md. 특히 §2(절대 규칙), §5(Single Source of Truth), §6(작업의 본질)
2. [production_guide_v2.md](../../../../261201_대사_프로세스_update/instructions/production_guide_v2.md) 전체. 특히 §1 Step 4~6, §1-1(판 번호, 폴더, edit_log)
3. [대사_guide_v1.md](../../../../261201_대사_프로세스_update/instructions/대사_guide_v1.md) 전체
4. [01_brand.md §4](<../../../../../_about/01_brand.md#4. 타깃 페르소나 (1차 ICP)>)

## 2. 자료와 쓰는 법

| 자료 | 위치 | 쓰는 법 |
|---|---|---|
| 큰 틀 | [1-2_v2_agent_approach.md §2](<../1-2_v2/1-2_v2_agent_approach.md#2. 레슨 핵심 (확정)>) 핵심, §3 레슨 구성, §4 결정 1~15. [1-2_draft_v2.md](../1-2_v2/1-2_draft_v2.md) | v3는 이 틀로 쓴다. 바꾸는 편이 본질에 낫다고 보면 지금 틀과 무엇이 다르고 본질의 어느 부분을 더 잘 이루는지 붙여 Ji에게 제안하고, 승인 뒤 바꾼다 |
| approach §7 (v1 문장 점검) | 같은 파일 | Ji가 왜 그렇게 판단했는지 이해하는 근거로만 읽는다. "확정"이라고 적힌 문장도 세부라 옮기지 않는다. §5, §6의 진행 방식과 질문 순서는 이어받지 않는다(CLAUDE.md §2-7) |
| Ji 원문 | [examples 1-2](../../../../261201_대사_프로세스_update/examples/1-2_introduction_to_politeness_level.md) | 큰 틀 안에서 보완할 내용을 찾는다 |
| raw | 02_product/01_raw/ (안내는 01_raw.md) | 읽기 전용. production_guide_v2 §2대로 사실과 예시 보완 |
| 앞 레슨 | [1-1_draft_v7.md](../../1_How_Korean_works/after_대사_guide_v1/1-1_v7/1-1_draft_v7.md) | 학생이 이미 아는 것. 청자에게도 넘긴다. 1-1 마지막 문장의 "called the politeness level" 문제는 알려진 문제다(approach 결정 9). 1-1은 고치지 않는다 |

알려진 기록 누락: draft_v2의 "This is precisely what I meant when I said the way you say "hi" ..."는 v1의 "That's why the way you say "hi" ..."에서 바뀌었는데, approach에는 이 문장이 "유지"로 적혀 있고 바꾼 기록이 없다. 세부이므로 v3에서 새로 판단한다.

## 3. 산출물 (판 폴더)

파일을 만들기 전에 Ji의 확인을 받는다(CLAUDE.md §2-1).

| 파일 | 내용 |
|---|---|
| 1-2_v3/1-2_draft_v3.md | 1차 초안. `#`/`##` 제목으로 부분을 나눈다. 화면 지시 없음. 작업 메모는 HTML 주석 |
| 1-2_v3/1-2_v2tov3_edit_log.md | v2에 있던 부분(도입부터 Formal High까지)은 v2 문장과 v3 문장을 맞대 바뀐 곳마다 행과 Agent 사유. v2에 없던 부분(Informal Low부터 Summary까지)은 부분마다 "새로 씀"과 학생이 이해할 것 한 줄. `draft_tools.py diff`로 빠진 행 검사 |
| 1-2_v3/1-2_v3_listener.md | 청자 보고서 원문과 `## 처리하지 않은 지적` |
| 1-2_v4/ | Step 6의 다음 판, v3tov4 edit_log, v4를 다시 들은 청자 보고서 |

## 4. 청자

- 이 세션에서 lesson-listener를 처음 쓴다. Agent 도구에서 불러지지 않으면 Claude Code 재시작이 필요하다고 Ji에게 알린다.
- 넘길 것: v3 사본, 1-1 v7 사본. 1-2가 기대는 앞 레슨이 1-1 말고 더 있는지 lesson_topic_agent H열로 확인한다.
- 레슨의 의도, 설계, 걱정되는 곳은 청자에게 쓰지 않는다(production_guide_v2 Step 5).

## 5. 하지 않을 것

- v2 approach의 진행 방식, 질문 순서, 남은 일 목록을 이어받지 않는다.
- Ji의 메모와 결정 기록을 문장 단위로 영어로 옮기지 않는다.
- 청자 통과를 완료로 보고하지 않는다.
- 02_product/01_raw/와 1-1 파일을 고치지 않는다.
- 피드백을 규칙으로 만들지 않는다(대사_guide §8).

## 6. 첫 행동

1. 1번 기준 문서를 전부 읽는다.
2. 2번 자료를 읽는다.
3. 레슨의 핵심 한 줄과 구성을 v2 큰 틀 그대로 쓸지, 바꿀 제안이 있는지 Ji에게 보고한다. 제안이 있으면 한 번에 하나씩 묻는다.
4. Ji 확인 뒤 v3를 쓴다. v3를 저장하면 Ji에게 알리고, Ji가 진행하라고 하면 Step 5로 간다.
