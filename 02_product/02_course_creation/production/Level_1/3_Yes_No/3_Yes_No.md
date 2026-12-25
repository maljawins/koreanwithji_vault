# 1-3 Yes & No: 레슨 폴더 인덱스

이 폴더의 파일마다 무엇인지와 맥락이다(production_guide_v3 §5). 전 판은 Ji가 열라고 할 때만 열고(§0), `old-outline/`과 `old-draft/`는 제작에서 읽지 않는다(Ji 2026-12-22).

**지금 정본**: 아직 production 체계로 만든 산출물이 없다. 새 결과물은 v1부터 센다(Ji 2026-12-22).

## 폴더 구조

```
3_Yes_No/
├─ 3_Yes_No.md   이 인덱스
├─ outline/     outline 판
│  └─ outline_ji/    Ji가 직접 쓴 outline. 레슨 계획 자료 메모로 outline Agent가 읽는다
├─ draft/       대사 판(dwight, brian, ji, ji_edit)과 FINAL
│  └─ old-draft/     production 체계 전 옛 draft와 conti. 제작에서 읽지 않는다
├─ 수정기록/   다음 판을 만들 때 거치는 수정기록(outline, draft)
├─ 지시서/         메인 세션이 쓴 dwight 지시서
├─ feedback/    dwight·Brian 보고
├─ self-check/  셀프 체크 자료(폴더 체계는 spector 기획에서 정함)
└─ display/     영상 편집 때 붙일 영상·이미지. 입력이 아니다
```

## outline

| 파일 | 누가 언제 | 기준과 입력 | Ji 확인 | 지금 쓰임 | 읽을 때 알아야 할 것 |
|---|---|---|---|---|---|
| [outline/outline_ji/1-3_outline_ji.md](outline/outline_ji/1-3_outline_ji.md) | Ji, 파일 날짜 2026-12-05 | Ji가 직접 설계 | Ji가 씀 | outline Agent가 레슨 계획 자료 메모로 읽는다. 대사 Agent에게는 길 밖(production_guide_v3 §0) | Ji가 원한 흐름과 꼭 넣을 것·피할 것(예문은 단순하게, 예문 앞 disclaimer, 4MAT·CLEAR). 레슨 계획 작성일 표기 2026-11-13. Ji가 계속 고치는 문서라 지금 판을 따른다 |

## draft

| 파일 | 누가 언제 | 기준과 입력 | Ji 확인 | 지금 쓰임 | 읽을 때 알아야 할 것 |
|---|---|---|---|---|---|
| [draft/old-draft/1-3_old-draft_01.md](draft/old-draft/1-3_old-draft_01.md) | 메인 세션(Claude), 2026-11-12~14 샘플 | 확인 못 함. 같은 계열 claude v2와 Ji 피드백이 바탕(추정) | Ji가 v2에 피드백. v3 확정 기록 없음 | 제작에서 읽지 않음 | 옛이름 1-3_draft_claude_v3.md. v1·v2·Ji 피드백은 [_archive/261114_draft_reset/samples/1-3_Yes_No/01_claude/](../../../../../_archive/261114_draft_reset/samples/1-3_Yes_No/01_claude/). 2026-12-05 archive로 갔다가 Ji가 lessons로 되돌림(log 261205) |

## 하위 폴더와 바깥 자료

- [지시서/](지시서/): 메인 세션이 쓴 dwight 지시서(판마다). 지금은 비어 있다.
- [feedback/](feedback/): dwight 보고와 Brian 보고. 지금은 비어 있다.
- [self-check/](self-check/): 셀프 체크 자료. 폴더 체계는 spector 기획에서 정한다(Ji 2026-12-24). 지금은 비어 있다.
- [display/](display/): 영상 편집 때 붙일 자료. 입력이 아니다. mp4 7개(outline_ji가 쓰는 클립, Tressuni-네 포함, 2026-11-10~13)
- 레슨 계획: [production/lesson_plan_input.md](../../lesson_plan_input.md) 1-3 항목.
