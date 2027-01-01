# Hangul-2 Consonants: 레슨 폴더 인덱스

- 레슨: Hangul-2 Consonants (KWJ-L0005). 레슨 계획 항목은 [production/lesson_plan_input.md](../../lesson_plan_input.md) Hangul-2.
- 이 인덱스는 파일마다의 맥락만 적는다. 규칙은 production_guide_v3 §5, 전 판을 여는 법은 §0.
- 이 레슨의 집계는 아래 기존 Claude Code `v1_dwight_01`·`v2_brian_01`을 기준으로 한다([출처표](self-check/261217_Hangul-2_출처표.md)).

## 폴더 구조

```
2_Consonants/
├─ 2_Consonants.md   이 인덱스
├─ outline/     outline 판
│  └─ outline_ji/    Ji가 직접 쓴 outline. 레슨 계획 자료 메모로 outline Agent가 읽는다
├─ draft/       대사 판(dwight, brian, ji, ji_edit)과 FINAL
├─ 수정기록/   다음 판을 만들 때 거치는 수정기록(outline, draft)
├─ 지시서/         메인 세션이 쓴 dwight 지시서
├─ feedback/    dwight·Brian 보고
├─ self-check/  셀프 체크 자료(폴더 체계는 spector 기획에서 정함)
└─ display/     영상 편집 때 붙일 영상·이미지. 입력이 아니다
```

| 파일 | 누가 언제 | 기준과 입력 | Ji 확인 | 지금 쓰임 | 읽을 때 알아야 할 것 |
|---|---|---|---|---|---|
| [draft/Hangul-2_draft_v1_dwight_01.md](draft/Hangul-2_draft_v1_dwight_01.md) | dwight, 2026-12-15 | outline v1(Ji 확인 2026-12-15), 지시서 [261215_Hangul-2_v1_dwight_01_대사_지시서.md](지시서/261215_Hangul-2_v1_dwight_01_대사_지시서.md), 대사_guide_v3, 기준 네 편 | Ji 확인 전 | Brian 검토 전의 dwight판 | 인사 없이 연다(레슨 계획에 인사 행 없음). 단어 1,068개, 약 7.1분. Korean Linguist 출처는 말로 밝히지 않고 주석에만 둠(보고 §5). 닫 - Dad 부딪힘은 1부(ㅏ와 받침 틀)에서 한 번 답함 |
| [draft/Hangul-2_draft_v2_brian_01.md](draft/Hangul-2_draft_v2_brian_01.md) | Brian, 2026-12-15 | dwight판 v1, outline v1, 지시서(칸 3 V4-002가 대사_guide_v3보다 앞섬), 대사_guide_v3, 프로필, 실례집 §11-4, v4 재료 시험 행 | Ji 확인 전. 이 판을 복사해 Ji가 ji판을 씀(2026-12-15) | Brian 1차 검토를 거친 판. ji판의 바탕 | dwight 문장 74개 중 6개 고침(8.1%), 고친 곳 V1-01~06은 파일 머리와 Brian 수정 주석. 단어 1,105개, 약 7.4분. 예측 목록(261215_v1_dwight_예측)과 보고(261215_Hangul-2_v1_brian_보고)는 아래 "바깥에 있는 것". 화면 메모에서 jpg 오른쪽 열(Aspirated 짝, (Smooth), ㅅ Sh)은 가림(V1-06) |
| [draft/Hangul-2_draft_v3_ji_01.md](draft/Hangul-2_draft_v3_ji_01.md) | Ji, 2026-12-15 | Brian판 v1 사본 | Ji가 직접 고친 판 | 가단계 끝 판(출처 표가 잼). 판정은 FINAL 기준(Ji 2026-12-16) | Brian 수정 주석과 dwight 주석이 Ji 문장과 안 맞는 곳이 남아 있음(v4_ji_edit_01에서 정리). 머리 1행은 Ji 메모. agent가 읽은 뒤 Ji가 4줄을 고쳐, 출처 표는 그때 모양으로 되살려 셈(되살림 명세는 아래 "바깥에 있는 것") |
| [draft/Hangul-2_draft_v4_ji_edit_01.md](draft/Hangul-2_draft_v4_ji_edit_01.md) | 쓴 이: 메인 세션, 2026-12-15 (Ji 요청). 옛 이름 `_ji_edit_완성`, 2026-12-17 이름 바꿈(Ji 2026-12-16 결정 6) | ji판(20시 무렵 상태), Brian판, outline v1, 대사_guide_v3 §5-5 | Ji 2차 수정의 바탕 | 나단계 1번 판. 다듬음 주석(전 / 이유)의 원문이 여기 있다 | 다듬음 E-01~E-26(화면 메모·제목 4곳 포함), Intro 두 문단은 Ji 문장 그대로. 3부 이유 문단은 Ji가 바꿀 예정이라 ji판 문장 그대로. 머리 주석의 "완성본", 상태 줄은 옛것. Ji가 ㄹ 줄 하나를 뒤에 고침(출처 표는 되살려 셈). 단어 1,025개, 약 6.8분 |
| [draft/Hangul-2_draft_v5_ji_02.md](draft/Hangul-2_draft_v5_ji_02.md) | 쓴 이: Ji, 2026-12-16. 옛 이름 `_ji_edit_완성_2`, 2026-12-17 이름 바꿈 | v4_ji_edit_01 사본 | Ji 확정 2026-12-16(이 판을 FINAL로) | 나단계 마지막 판. FINAL의 바탕(고치지 않음) | Ji 2차 수정: 3부 이유(Korean Linguist 비유 + Go Billy 콧소리), ㅅ 받침 까닭, ㅈ~ㅍ "This is". 머리 주석은 완성본 것 그대로라 상태 줄이 옛것 |
| [draft/Hangul-2_draft_FINAL.md](draft/Hangul-2_draft_FINAL.md) | 메인 세션, 2026-12-16 | v5_ji_02 | Ji 확정 2026-12-16 | 영어 대사 최종본. conti의 입력. 다음 step은 conti가 아니라 남은 레슨들의 대사 작업이다(Ji 2027-01-01). 판정(B2)의 기준 | 대사는 v5_ji_02와 같고 영어 네 곳(Ji OK 2026-12-16)과 주석만 정리. 머리의 "완성_2"는 옛 이름. 1,038단어, 약 6.9분. Brian 판정 안(B2) 아직 없음 |
| [outline/Hangul-2_outline_v1.md](outline/Hangul-2_outline_v1.md) | 메인 세션, 2026-12-13 | outline_guide_v3(그때 이름 outline_guide_v3_초안), 레슨 계획 Hangul-2, outline_ji, raw, Hangul-1 Ji 확인 산출물(outline v3, 대사 최종본) | Ji 확인 2026-12-15(셀프 점검 없이 v1 그대로 대사 입력으로) | Hangul-2 대사(dwight판, Brian판)의 입력 outline | ㄴ·ㅁ 이유는 Korean Linguist 설명을 골랐다(raw끼리 설명이 갈림, Ji 확인 대상). 받침 romanization(닫 - Dad)과 Hangul-1의 "닫은 dad가 아니다"는 3-2 헷갈릴 지점 |
| [outline/Hangul-2_outline_v2.md](outline/Hangul-2_outline_v2.md) | 메인 세션, 2026-12-17 | outline_guide_v3, outline v1, ji판/ji_edit 논리 변경(3부 이유 Korean Linguist+Go Billy, ㅅ 받침 까닭, placeholder, ㅁ monitor, ㅈ~ㅍ This is 통일, 쌍자음 Intro 연결, romanization 주의 삭제), revision_guide_v1 §1-2 | Ji 확인 전 | Hangul-2 outline v2. 대사·conti 입력용 outline | ji판 논리 변경 반영. 3부 구조 재배치(ㅔ/ㅝ 조립→질문→이유), ㅇ placeholder 명시, ㅅ 까닭 즉시 설명, ㄹ 위치별 표기. 수정기록: [Hangul-2_outline_v1tov2_수정기록.md](수정기록/Hangul-2_outline_v1tov2_수정기록.md) |
| [수정기록/Hangul-2_outline_v1tov2_수정기록.md](수정기록/Hangul-2_outline_v1tov2_수정기록.md) | 메인 세션, 2026-12-17 | outline v1, ji판, v5_ji_02, FINAL, revision_guide_v1 §1-2 | - | v1→v2 변경 경위와 내용 기록 | 변경 17개 항목, 논리 변경점 6개. 레슨 계획 반영 체크리스트 포함 |
| [outline/outline_ji/Hangul-2_outline_ji.md](outline/outline_ji/Hangul-2_outline_ji.md) | Ji, 파일 날짜 2026-12-03 | Ji가 직접 설계 | Ji가 씀 | outline Agent가 레슨 계획 자료 메모로 읽는다. 대사 Agent에게는 길 밖(production_guide_v3 §0) | 레슨 흐름 전체가 있다. Ji가 계속 고치는 문서라 지금 판을 따른다 |

## 하위 폴더와 바깥 자료

- [지시서/](지시서/): 메인 세션이 쓴 dwight 지시서(판마다).
- [feedback/](feedback/): dwight 보고와 Brian 보고.
- [self-check/](self-check/): 셀프 체크 자료(2026-12-24 전 Brian 기록: 예측 목록과 그 끝의 판정 안, 출처표, 협업 보고, 출처표 되살림 명세 [261217_Hangul-2_출처표_되살림.json](self-check/261217_Hangul-2_출처표_되살림.json)). 폴더 체계는 spector 기획에서 정한다(Ji 2026-12-24).
- 다음 레슨에서 적용할 피드백: [Hangul-3 Dwight 지시서](../3_Vowels/지시서/261217_Hangul-3_v1_dwight_01_대사_지시서.md) 칸 7.
- [display/](display/): 영상 편집 때 붙일 자료. 입력이 아니다. `01 Consonant visualization.jpg`(레슨 계획 자료 지정, outline v1·v2 화면 재료), `Hangul Stroke Order – A Simple Visual Guide.mp4`
- 레슨 계획: [production/lesson_plan_input.md](../../lesson_plan_input.md) Hangul-2 항목(상태 칸에 Ji 확인).
