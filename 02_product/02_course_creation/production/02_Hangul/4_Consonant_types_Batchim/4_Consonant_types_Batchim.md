# Hangul-4 Consonant types & Batchim: 레슨 폴더 인덱스

이 폴더의 파일마다 무엇인지와 맥락이다(production_guide_v3 §5). 전 판(지금 작업하는 판의 입력이 아닌 판)은 Ji가 열라고 할 때만 연다(production_guide_v3 §0). 열 때는 이 표로 그 판이 무엇인지 알고 읽는다.

**지금 정본**: 대사는 [draft/Hangul-4_draft_FINAL.md](draft/Hangul-4_draft_FINAL.md)(Ji 확정 2026-12-19). outline은 [outline/Hangul-4_outline_v2.md](outline/Hangul-4_outline_v2.md)(FINAL의 논리를 옮김, Ji 확인 2026-12-19). 셀프피드백(출처표, 판정)은 셀프 체크 일이라 spector 기획에서 정한다(Ji 2026-12-24).

## 폴더 구조

```
4_Consonant_types_Batchim/
├─ 4_Consonant_types_Batchim.md   이 인덱스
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
| [outline/Hangul-4_outline_v1.md](outline/Hangul-4_outline_v1.md) | 메인 세션, 2026-12-18 | outline_guide_v3, 레슨 계획 Hangul-4, Hangul-1~3 outline/대사 FINAL, outline_ji, Ji_draft(구), YouTube/Amira 자료, 표준 발음법 | Ji 확인 2026-12-18(대사 작성 진행 지시) | dwight 대사 작성의 입력이었음. 전 판 | 자음 세 종류, ㅅ/ㅆ, 받침 7소리, 쌍자음 발음, 겹받침, 읽기 연습을 한 흐름으로. V4-006,008,009 반영. Ji가 draft에서 바꾼 논리는 v2에 있음 |
| [수정기록/Hangul-4_outline_v1tov2_수정기록.md](수정기록/Hangul-4_outline_v1tov2_수정기록.md) | 메인 세션, 2026-12-19 | outline v1, draft FINAL, 판 경로 grep | 해당 없음 | v1 → v2에서 바뀐 자리와 누가 바꿨는지 | 계기는 draft v3_ji_01~v7_ji_03(production_guide_v3 §4) |
| [outline/Hangul-4_outline_v2.md](outline/Hangul-4_outline_v2.md) | 메인 세션, 2026-12-19 | outline_guide_v3, outline v1, draft FINAL | Ji 확인 2026-12-19 | outline 정본 | FINAL 흐름 그대로. 읽기 연습·발받침·Dad VS 닫·닭 등 Ji가 지운 것은 범위 "다루지 않음(Ji)" |
| [outline/outline_ji/Hangul-4_outline_ji.md](outline/outline_ji/Hangul-4_outline_ji.md) | Ji, 파일 날짜 2026-12-04 | Ji가 직접 설계 | Ji가 씀 | outline Agent가 레슨 계획 자료 메모로 읽는다. 대사 Agent에게는 길 밖(production_guide_v3 §0) | 레슨 흐름 전체가 있다. Ji가 계속 고치는 문서라 지금 판을 따른다 |

## draft

| 파일 | 누가 언제 | 기준과 입력 | Ji 확인 | 지금 쓰임 | 읽을 때 알아야 할 것 |
|---|---|---|---|---|---|
| [draft/Hangul-4_draft_v1_dwight_01.md](draft/Hangul-4_draft_v1_dwight_01.md) | dwight, 2026-12-18 | `대사_guide_v3`, [261218_Hangul-4_v1_dwight_01_대사_지시서.md](지시서/261218_Hangul-4_v1_dwight_01_대사_지시서.md), outline v1 | Ji 확인 전, Brian 검토 전 | v1_dwight_01 dwight판 | 학생이 들을 영어 대사 + 화면 메모 + 의도·배경 주석 |
| [draft/Hangul-4_draft_v2_brian_01.md](draft/Hangul-4_draft_v2_brian_01.md) | Brian, 2026-12-18 | `대사_guide_v3`, `v1_dwight_01`, 예측 목록 [261218_Hangul-4_v1_dwight_01_예측.md](self-check/261218_Hangul-4_v1_dwight_01_예측.md), outline v1, 레슨 계획 Hangul-4 | Ji 확인 전 | v2_brian_01 Brian 수정본 | dwight판에서 사실 오류/누락/표현 21곳 수정(B1-01~21). 19개 자음(ㅎ 포함), ㄿ ㅍ dominant, 닭 ㄺ 규칙, 22개 실단어. V4-007 빔 8건. outline 3-6 닭 예외 충돌 보고 |
| [draft/Hangul-4_draft_v3_ji_01.md](draft/Hangul-4_draft_v3_ji_01.md) | Ji, 2026-12-19 | v2_brian_01 사본(겹받침 5부는 dwight판 문장) | Ji 직접 편집(가단계) | 나단계 v4_ji_edit_01의 입력 | Ji 한국어 메모("Ji 설명")가 Intro, 2부, 3부, 4부에 있음. 발받침·화창하다, Strong=Aspirated, ㅇ·ㅡ placeholder, Dad vs 닫, 읽기 연습(옛 6부)을 지움. 머리 줄(입력, 상태)은 dwight판 때 그대로라 실제 바탕과 다름 |
| [draft/Hangul-4_draft_v4_ji_edit_01.md](draft/Hangul-4_draft_v4_ji_edit_01.md) | 메인 세션 작성, Ji 저장, 2026-12-19 | v3_ji_01, revision_guide_v1 §1-2, 대사_guide_v3 | 나단계 | v5_ji_02의 바탕 | Ji 한국어 메모를 영어로. 이응을 plain 목록에 더함(19개), ㄽ을 "almost never used today"로 |
| [draft/Hangul-4_draft_v5_ji_02.md](draft/Hangul-4_draft_v5_ji_02.md) | Ji, 2026-12-19 | v4_ji_edit_01 | Ji 직접 편집(가단계) | v6_ji_edit_02의 입력 | 닭 줄과 겹받침 소리 예 지움, 3부 다시 씀(lesson one·in principle 뺌), 5부·6부 Ji 메모, "last piece of 한글" 금지 |
| [draft/Hangul-4_draft_v6_ji_edit_02.md](draft/Hangul-4_draft_v6_ji_edit_02.md) | 메인 세션, 2026-12-19 | v5_ji_02 | 나단계 | v7_ji_03의 바탕 | 5부·6부 메모를 영어로, 니은지읒(앉) 더함, 리을피읖. 머리 "대사 분량: WORDCOUNT"가 채워지지 않음(실제 1,072단어) |
| [draft/Hangul-4_draft_v7_ji_03.md](draft/Hangul-4_draft_v7_ji_03.md) | Ji, 2026-12-19 | v6_ji_edit_02 | Ji 직접 편집(가단계) | v8_ji_edit_03의 입력 | 제목 영어로, 5부 예를 "this is pronounced" 목록으로, 3부 긴장 문장 다시 씀. 머리 줄은 v6_ji_edit_02 그대로라 실제 판과 다름 |
| [draft/Hangul-4_draft_v8_ji_edit_03.md](draft/Hangul-4_draft_v8_ji_edit_03.md) | 메인 세션, 2026-12-19 | v7_ji_03 | 나단계 | FINAL의 바탕 | 5부 대사 안 괄호를 화면 메모로, 쉼표·콜론만. 1,108단어 |
| [draft/Hangul-4_draft_FINAL.md](draft/Hangul-4_draft_FINAL.md) | Ji 확정, 2026-12-19 | v8_ji_edit_03 | Ji 확정 2026-12-19 | 영어 대사 정본 | v3에서 맺음 두 줄만 Ji가 고침(복습 당부). 1,099단어, 약 7.3분 |

## 하위 폴더와 바깥 자료

- [지시서/](지시서/): 메인 세션이 쓴 dwight 지시서(판마다).
- [feedback/](feedback/): dwight 보고와 Brian 보고, Hangul-3 셀프피드백 → Hangul-4 준비 핸드오프.
- [self-check/](self-check/): 셀프 체크 자료(2026-12-24 전 Brian 기록: 예측 목록과 그 끝의 판정 안, 출처표, 협업 보고). 폴더 체계는 spector 기획에서 정한다(Ji 2026-12-24).
- [display/](display/): 영상 편집 때 붙일 자료. 입력이 아니다. 지금은 비어 있다.
- 레슨 계획: [production/lesson_plan_input.md](../../lesson_plan_input.md) Hangul-4 항목(상태 칸에 Ji 확인 2026-12-03)
- raw 자료: [02_product/01_raw/01_by_level_lesson/02_Hangul/4_Consonant_types_Batchim/](../../../../01_raw/01_by_level_lesson/02_Hangul/4_Consonant_types_Batchim/)(Ji_draft, yt_md, Amira, 표준 발음법)
- Hangul-3 피드백: [../3_Vowels/feedback/](../3_Vowels/feedback/)(Brian 보고), [../3_Vowels/self-check/](../3_Vowels/self-check/)(협업 보고, 출처표, 판정 안). dwight 셀프 점검 때 읽음
- Hangul-4 셀프 피드백(2026-12-20): 출처표 [261220_Hangul-4_출처표.md](self-check/261220_Hangul-4_출처표.md), 판정 안(Ji 확인 전)은 [261218_Hangul-4_v1_dwight_01_예측.md](self-check/261218_Hangul-4_v1_dwight_01_예측.md) 끝의 "판정 안" 절. 셈과 협업 보고는 하지 않는다. 셀프 체크는 spector 기획에서 정한다(Ji 2026-12-24).
