# Hangul-3 Vowels: 레슨 폴더 인덱스

이 폴더의 파일마다 무엇인지와 맥락이다(production_guide_v3 §5). 전 판(지금 작업하는 판의 입력이 아닌 판)은 Ji가 열라고 할 때만 연다(production_guide_v3 §0). 열 때는 이 표로 그 판이 무엇인지 알고 읽는다.

**지금 정본**: 대사는 [draft/Hangul-3_draft_FINAL.md](draft/Hangul-3_draft_FINAL.md)(Ji 확정 2026-12-18). outline은 [outline/Hangul-3_outline_v1.md](outline/Hangul-3_outline_v1.md)(FINAL에서 거꾸로 씀, Ji 확인 2026-12-19). 대사 셀프피드백은 셀프 체크 일이라 spector 기획에서 정한다(Ji 2026-12-24).

## 폴더 구조

```
3_Vowels/
├─ 3_Vowels.md   이 인덱스
├─ outline/     outline 판
│  └─ outline_ji/    Ji가 직접 쓴 outline. 레슨 계획 자료 메모로 outline Agent가 읽는다
├─ draft/       대사 판(dwight, brian, ji, ji_edit)과 FINAL
├─ 수정기록/   다음 판을 만들 때 거치는 수정기록(outline, draft)
├─ 지시서/         메인 세션이 쓴 dwight 지시서
├─ feedback/    dwight·Brian 보고
├─ self-check/  셀프 체크 자료(폴더 체계는 spector 기획에서 정함)
└─ display/     영상 편집 때 붙일 영상·이미지. 입력이 아니다
```

## outline

| 파일 | 누가 언제 | 기준과 입력 | Ji 확인 | 지금 쓰임 | 읽을 때 알아야 할 것 |
|---|---|---|---|---|---|
| [outline/Hangul-3_outline_v1.md](outline/Hangul-3_outline_v1.md) | 메인 세션, 2026-12-19 | outline_guide_v3, draft FINAL, 레슨 계획 Hangul-3, outline_ji, Hangul-1·2 FINAL | Ji 확인 2026-12-19 | Hangul-3 outline 정본 | 대사보다 먼저 쓴 outline은 없다. 옛 행 [outline/Hangul-3_outline_v1.md](outline/Hangul-3_outline_v1.md)(2026-12-17)는 만들어진 적 없는 파일이었고(git에도 없음), dwight 지시서는 Hangul-2 outline v2를 제작 outline으로 적었다. 이 판은 FINAL의 흐름을 옮긴 것(Ji 2026-12-19) |
| [outline/outline_ji/Hangul-3_outline_ji.md](outline/outline_ji/Hangul-3_outline_ji.md) | Ji, 파일 날짜 2026-11-12 | Ji가 직접 설계 | Ji가 씀 | outline Agent가 레슨 계획 자료 메모로 읽는다. 대사 Agent에게는 길 밖(production_guide_v3 §0) | 레슨 흐름 전체가 있다. V8 brainstorm은 "outline_ji.md로 대체". Ji가 계속 고치는 문서라 지금 판을 따른다 |

## draft

| 파일 | 누가 언제 | 기준과 입력 | Ji 확인 | 지금 쓰임 | 읽을 때 알아야 할 것 |
|---|---|---|---|---|---|
| [draft/Hangul-3_draft_v1_dwight_01.md](draft/Hangul-3_draft_v1_dwight_01.md) | dwight(메인 세션 대행), 2026-12-17 | 지시서 [02_product/02_course_creation/production/02_Hangul/3_Vowels/지시서/261217_Hangul-3_v1_dwight_01_대사_지시서.md](지시서/261217_Hangul-3_v1_dwight_01_대사_지시서.md), outline v2, Hangul-1 FINAL, Hangul-2 FINAL, 대사_guide_v3, Ji 목소리 프로필, 실례집, v4 재료 | Ji 확인 전, Brian 검토 전 | 첫 dwight판. Brian 검토의 입력 | 약 1,350단어, 150wpm 기준 약 9.0분. 문단마다 의도 주석, 화면 메모 포함 |
| [draft/Hangul-3_draft_v2_brian_01.md](draft/Hangul-3_draft_v2_brian_01.md) | Brian, 2026-12-18 | `v1_dwight_01`, `대사_guide_v3`, Ji 목소리 프로필, 실례집, v4 재료(V4-006,007,008,009), Hangul-2 협업 보고 dwight 몫, 예측 목록 [self-check/261218_Hangul-3_v1_dwight_01_예측.md](self-check/261218_Hangul-3_v1_dwight_01_예측.md) | Ji 확인 전 | Brian 수정본. ji판의 입력 | 약 1,280단어, 150wpm 기준 약 8.5분. 고친 곳마다 Brian 수정 B1-NN 주석, 예측 목록 대응 |
| [draft/Hangul-3_draft_v3_ji_01.md](draft/Hangul-3_draft_v3_ji_01.md) | Ji, 2026-12-18 | [v2_brian_01](draft/Hangul-3_draft_v2_brian_01.md) | Ji 직접 편집 | 가단계 | Brian 수정본에서 Ji가 고친 대사 |
| [draft/Hangul-3_draft_v5_ji_edit_02.md](draft/Hangul-3_draft_v5_ji_edit_02.md) | Ji와 Codex(sol 6.2), 2026-12-18 | [v3_ji_01](draft/Hangul-3_draft_v3_ji_01.md) | 나단계 검토판 | 영어 대사 39곳을 다듬은 판 | Ji가 지정한 네 번째 판 |
| [draft/Hangul-3_draft_FINAL.md](draft/Hangul-3_draft_FINAL.md) | Ji 확정, 2026-12-18 | [v3_ji_01](draft/Hangul-3_draft_v3_ji_01.md)을 Ji가 고름([v5_ji_edit_02](draft/Hangul-3_draft_v5_ji_edit_02.md)는 검토 뒤 쓰지 않음) | Ji 확정 2026-12-18 | 영어 대사 정본 | 영어 표현을 다듬기 직전 상태로 복원. 2026-12-19 오타 2곳과 화면 메모 2곳을 고침(Ji 승인, 고친 자리는 파일 머리) |
| [draft/Hangul-3_draft_v4_ji_edit_01.md](draft/Hangul-3_draft_v4_ji_edit_01.md) | 메인 세션, 2026-12-18 | [v3_ji_01](draft/Hangul-3_draft_v3_ji_01.md) | 중간 검토판 | 별도 Claude 세션판 | Ji가 지정한 다섯 판의 집계에서 제외 |

## 하위 폴더와 바깥 자료

- [지시서/](지시서/): 메인 세션이 쓴 dwight 지시서(판마다).
- [feedback/](feedback/): dwight 보고와 Brian 보고.
- [self-check/](self-check/): 셀프 체크 자료(2026-12-24 전 Brian 기록: 예측 목록과 그 끝의 판정 안, 출처표, 협업 보고). 폴더 체계는 spector 기획에서 정한다(Ji 2026-12-24).
- [display/](display/): 영상 편집 때 붙일 자료. 입력이 아니다. `Brother_으.mp4`, `Do you live alone.mp4`(outline_ji가 쓰는 클립)
- 레슨 계획: [production/lesson_plan_input.md](../../lesson_plan_input.md) Hangul-3 항목(상태 칸에 Ji 확인).
- raw 자료: [02_product/01_raw/01_by_level_lesson/02_Hangul/3_Vowels/](../../../../01_raw/01_by_level_lesson/02_Hangul/3_Vowels/)(Ji_draft, yt_md, Amira, 표준 발음법).