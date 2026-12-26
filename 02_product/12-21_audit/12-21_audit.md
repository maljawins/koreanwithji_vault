# 12-21_audit 인덱스

> 2026-12-21부터 한 vault audit의 계획과 현황 자료가 모인 폴더다.
> audit이 끝나고 계획을 vault에 반영하면 이 폴더를 `_archive`로 옮긴다(Ji 2026-12-26).

## 무엇이 어디 있나

| 파일 | 목적 | 고치는 때 |
|---|---|---|
| [harness_총plan_261226.md](harness_총plan_261226.md) | audit 전체의 계획. 무엇을 왜 어떤 순서로 하는지 본다 | 계획이 바뀔 때만. 진행 상태는 적지 않는다 |
| [harness_진행현황_261226.html](harness_진행현황_261226.html) | 총plan을 기준으로 지금 어디까지 왔는지, 다음에 무엇을 할지 본다 | audit 상태가 바뀐 turn마다. 상태는 여기 한 곳에만 적는다 |
| [harness_대사작성파일체계_261226.html](harness_대사작성파일체계_261226.html) | 대사 작성 체계. 지시서에서 FINAL까지 누가 어떤 파일을 읽고 쓰는지 본다 | 대사 작성의 파일, 폴더, 이름, 흐름이 바뀔 때. 규칙의 정본인 [production_guide_v3.md §5](<../02_course_creation/instructions/production_guide_v3.md#5. 판, 폴더, 파일>)를 먼저 고친다 |
| [link-fix-system/](link-fix-system/) | 2026-12-25에 완료된 문서 링크 점검 시스템 | 끝난 자료라 고치지 않는다 |

[link-fix-system/](link-fix-system/) 안에는 둘이 있다.
- [link-fix-system_261226.html](link-fix-system/link-fix-system_261226.html): 링크 점검 시스템의 작동 원리(1-1절)와 만든 기록
- [docmv_expl_261226.md](link-fix-system/docmv_expl_261226.md): 옮기기 명령을 만들 때 참고한 오픈소스 docmv 설명

## audit을 이어 할 때 여는 순서

1. [harness_진행현황_261226.html](harness_진행현황_261226.html)의 결론과 4절(남은 것, Ji가 정할 것)
2. [harness_총plan_261226.md](harness_총plan_261226.md)에서 그 항목의 계획
3. 대사 작성의 파일을 만지면 [harness_대사작성파일체계_261226.html](harness_대사작성파일체계_261226.html)

링크를 쓰고 파일을 옮기는 규칙은 이 폴더가 아니라 [CLAUDE.md §5](<../../CLAUDE.md#5. 문서 작성 원칙 (Single Source of Truth)>)가 정본이다.
