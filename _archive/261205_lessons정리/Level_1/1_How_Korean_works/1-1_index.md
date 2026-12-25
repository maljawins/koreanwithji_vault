### 1-1_index.md
1-1, 1-2, 2-1, 2-2의 4개 레슨을 나머지 레슨 작업 시 Ji의 말투와 스타일의 본보기 example로 쓸 예정 - 작업이전선행필요.md의 2번 항목에 해당
- 1-1 레슨의 대사 수정 작업을 아래 폴더 및 파일 구조로 기록해놓음.
- 파일명과 폴더 정리를 나중에 했기 때문에 문서 내 파일 출처 링크가 깨져있을 수 있음.

## 1. 대사 가이드를 새로 만든 배경

`before_대사_guide/` 폴더의 자료(drafts v1~v5, `_edit/`의 7개 파일, v5tov6 `ji_edit`와 analysis 포함)는 [대사_guide_v1.md](../../../261201_대사_프로세스_update/instructions/대사_guide_v1.md)를 만들기 전의 작업물이다.
그때는 Ji가 고친 문장마다 패턴을 뽑아 다음 버전에 규칙처럼 적용했다. 규칙이 89개까지 쌓이자 Agent는 학생 대신 규칙을 보고 대사를 고쳤고, 그렇게 고친 대사가 또 Ji의 수정을 불러 버전만 늘었다.
대사_guide_v1.md는 CLAUDE.md §6-1 내용대로 증상(개별 문장)을 덮지 않고 근본(대사의 존재 이유)을 주려고 만들었다.

근본 원인은 다섯 가지다. 근거와 전수 진단은 [1-1_problems_v1tov5.md](1-1_problems_v1tov5.md)에 있다.

1. 피드백을 규칙으로 쌓도록 설계된 문서
2. 한 자리의 판단을 "언제나"로 일반화
3. 이유가 빠진 규칙(추측한 이유, 또는 형태만 복사)
4. 규칙끼리 부딪히고, 다음 라운드는 규칙을 고치는 규칙을 더함
5. 규칙 점검이 흐름과 학생의 귀보다 앞섬

## 2. 폴더 트리

"문제"의 [원인 n]은 위 1장의 번호다.

- [1-1_index.md](1-1_index.md): 이 지도
- [1-1_problems_v1tov5.md](1-1_problems_v1tov5.md): v1~v5 작업 방식의 패턴 진단. 파일명은 v1tov5지만 v5tov6 ji_edit와 analysis까지 다룬다
- `before_대사_guide/`: 대사_guide_v1.md를 만들기 전의 작업물
  - `drafts/`: 1-1 레슨 작업 결과물
    - [1-1_draft_v1.md](before_대사_guide_v1/drafts/1-1_draft_v1.md): examples\1-1_how_korean_works.md를 기반으로 화면 지시를 추가하고 대사를 일부 수정
    - [1-1_draft_v2.md](before_대사_guide_v1/drafts/1-1_draft_v2.md): v1에서 대사 일부 수정. 옛 이름 1-1_conti_v2
    - [1-1_draft_v3.md](before_대사_guide_v1/drafts/1-1_draft_v3.md): 1-1_draft_v2_ji_01를 Agent가 반영한 버전. 수정 추적은 v3부터 가능. 화면 지시가 있는 마지막 버전
    - [1-1_draft_v4.md](before_대사_guide_v1/drafts/1-1_draft_v4.md): 1-1_draft_v3_ji_02(Ji가 직접 고친 v3 대사)를 외부 Claude(Claude desktop, 프로젝트 밖)가 윤문한 버전. 대사만 있다
    - [1-1_draft_v5.md](before_대사_guide_v1/drafts/1-1_draft_v5.md): Ji 수정 없이 Agent가 v4를 고친 버전. 현재 최신. 대사만 있다
  - `_edit/`
    - `01_ji/`: Ji가 직접 고친 원본. Ji의 판단이다. 문제는 파일이 아니라 Agent가 이 수정을 쓴 방식이다
      - [1-1_draft_v2_ji_01.md](before_대사_guide_v1/_edit/01_ji/1-1_draft_v2_ji_01.md): v2 → v3. v2에 _ji 표시와 수정메모를 붙임
        - 문제: Agent가 수정메모마다 패턴을 뽑아 다음 버전의 규칙으로 만들었다. 그 자리의 이유(자문자답, Level 번호 오류)가 다른 규칙으로 바뀐 곳이 있다 [원인 1, 2, 3]
      - [1-1_draft_v3_ji_02.md](before_대사_guide_v1/_edit/01_ji/1-1_draft_v3_ji_02.md): v3 → v4. Ji가 v3 대사를 직접 다시 씀. 이 라운드에는 새 수정메모가 거의 없다
        - 문제: Agent가 이유를 묻지 않고 수정 결과의 차이에서 이유를 추측해 규칙을 만들었다 [원인 3]
      - [1-1_draft_v5_ji_03.md](before_대사_guide_v1/_edit/01_ji/1-1_draft_v5_ji_03.md): v5 → v6. v5에 _ji 표시와 수정메모를 붙임. v6는 아직 작성 지시 전
        - 문제: Ji가 짚은 곳 대부분이 v5에서 규칙 때문에 바뀌었거나 규칙 점검을 통과한 문장이다 [원인 4, 5]
    - `02_ji_analysis/`: Agent가 Ji 수정을 분석해 패턴을 뽑은 문서
      - [1-1_draft_v2_ji_01_analysis.md](before_대사_guide_v1/_edit/02_ji_analysis/1-1_draft_v2_ji_01_analysis.md): 1-1_draft_v2_ji_01 분석. 규칙 36개와 다음 초안 지시 12개
        - 문제: "새 패턴은 이 문서에 추가한다"는 지시로 순환을 시작했다. 한 자리의 선택을 모든 자리의 규칙으로 만들었다 [원인 1, 2]
      - [1-1_draft_v3_ji_02_analysis.md](before_대사_guide_v1/_edit/02_ji_analysis/1-1_draft_v3_ji_02_analysis.md): 1-1_draft_v3_ji_02와 윤문본(v4) 분석. 규칙 34개, 지시를 22개로 누적
        - 문제: 문서 스스로 규칙이 추론이라고 밝힌다. 외부 윤문에서 나온 규칙이 있고, 앞 라운드 규칙(personally 등)을 뒤집었다. Another, 긍정형, 관계절 규칙이 여기 있다 [원인 2, 3, 4]
      - [1-1_draft_v5_ji_03_analysis.md](before_대사_guide_v1/_edit/02_ji_analysis/1-1_draft_v5_ji_03_analysis.md): 1-1_draft_v5_ji_03의 지적 J1~J6 분석. 규칙 6개. 나머지 수정은 미분석
        - 문제: 같은 방식으로 지적마다 PATTERN을 붙였다. "Ji 문장 그대로 복원"이 Ji 지시 "그대로 살리진 않고 다듬는다"와 부딪힌다 [원인 1, 4]
    - `03_agent_edit_approach/`
      - [1-1_agent_edit_approach_v4tov5.md](before_대사_guide_v1/_edit/03_agent_edit_approach/1-1_agent_edit_approach_v4tov5.md): v4 → v5. Ji 수정 없이 Agent가 v5를 만든 방식과 규칙 후보 11개
        - 문제: 규칙 위반 목록으로만 점검했고, 실수를 막으려고 "규칙과 충돌하는지 확인하라" 같은 규칙을 더 만들었다 [원인 4, 5]
- `after_대사_guide/`: 대사_guide_v1.md를 만든 뒤에 쌓이는 결과물. 버전별 폴더로 나눈다
  - `1-1_v6/`: v6 작업 파일. 대사, Ji 검수, 작성 프롬프트, 결정 기록
    - [1-1_draft_v6.md](after_대사_guide_v1/1-1_v6/1-1_draft_v6.md): v6 대사
    - [1-1_draft_v6_feedback.md](after_대사_guide_v1/1-1_v6/1-1_draft_v6_feedback.md): v6에 대한 Ji 검수
    - [1-1_draft_v6_작성_prompt.md](after_대사_guide_v1/1-1_v6/1-1_draft_v6_작성_prompt.md): v6 작성 프롬프트
    - [1-1_v6_agent_approach.md](after_대사_guide_v1/1-1_v6/1-1_v6_agent_approach.md): v6 결정 기록(자리별 Ji 판단과 7장 결정)
  - `1-1_v7/`: v7 작업 파일. v6에 Ji 검수를 반영한 버전
    - [1-1_draft_v7.md](after_대사_guide_v1/1-1_v7/1-1_draft_v7.md): v7 대사. 현재 최신
    - [1-1_v7_agent_approach.md](after_대사_guide_v1/1-1_v7/1-1_v7_agent_approach.md): v7 결정 기록

## 3. v6에서 자료를 쓰는 법

| 자료 | 성격 | 쓰는 법 |
|---|---|---|
| [대사_guide_v1.md](../../../261201_대사_프로세스_update/instructions/대사_guide_v1.md) | 판단 기준 | 모든 판단은 여기서 한다 |
| [1-1_draft_v5_ji_03.md](before_대사_guide_v1/_edit/01_ji/1-1_draft_v5_ji_03.md) | Ji의 실제 판단 | v6에 반영할 대상 |
| [1-1_draft_v2_ji_01.md](before_대사_guide_v1/_edit/01_ji/1-1_draft_v2_ji_01.md), [1-1_draft_v3_ji_02.md](before_대사_guide_v1/_edit/01_ji/1-1_draft_v3_ji_02.md) | Ji 판단의 참고 | 이유를 읽는다. 표현은 그대로 복사하지 않는다 |
| `02_ji_analysis/`의 analysis 3개(v5tov6 포함), [1-1_agent_edit_approach_v4tov5.md](before_대사_guide_v1/_edit/03_agent_edit_approach/1-1_agent_edit_approach_v4tov5.md) | 보관 자료 | 패턴을 규칙으로 쓰지 않는다 |
