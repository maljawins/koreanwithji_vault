# Hangul-3 셀프피드백 → Hangul-4 준비 핸드오프

작성: 2026-12-18, 메인 세션

---

## 1. 이 핸드오프가 하는 일

다음 세션에서 **Hangul-3 셀프피드백을 완료하고 Hangul-4 대사 지시서를 쓰기 위해** 읽어야 할 것, 실행할 순서, 주의점을 한 곳에 모은다.

---

## 2. 현재 상태 (확정 사항)

### Hangul-3 대사 판 사슬 (최종 확정)

| 순번 | 파일명 | 작성자/단계 | 상태 | 비고 |
|---|---|---|---|---|
| 1 | [Hangul-3_draft_v1_dwight_01.md](../../../02_product/02_course_creation/production/02_Hangul/3_Vowels/draft/Hangul-3_draft_v1_dwight_01.md) | Dwight(메인 세션 대행) v1 | Ji 확인 전, Brian 검토 전 | 첫 초안, 약 1,350단어 |
| 2 | [Hangul-3_draft_v2_brian_01.md](../../../02_product/02_course_creation/production/02_Hangul/3_Vowels/draft/Hangul-3_draft_v2_brian_01.md) | Brian v1 | Ji 확인 전 | Brian 수정본, 약 1,280단어, 17곳 고침 |
| 3 | `Hangul-3_draft_v3_ji_01.md` | Ji ji_edit (가단계) | — | Ji가 Brian판 직접 수정 |
| 4 | [Hangul-3_draft_v4_ji_edit_01.md](../../../02_product/02_course_creation/production/02_Hangul/3_Vowels/draft/Hangul-3_draft_v4_ji_edit_01.md) | 메인 세션 (나단계) | — | Ji ji_edit 반영, opu_chat v1 |
| 5 | `Hangul-3_draft_FINAL.md` | **Ji 확정 2026-12-18 (다단계)** | **정본** | 영어 표현 39곳 다듬음, gpt_chat v1 거쳐 확정 |

> **파일명 규칙(production_guide_v3 §5):**
> - Codex: `ast_br`, `sol_dw`, `gpt_chat`
> - Claude Code: `opu_br`, `son_dw`, `opu_chat`
> - 위 표는 실제 파일명에 맞춰 표기함(기존 인덱스의 `v1_brian` → `opu_br_v1`, `opu_chat_v1`은 그대로)

### 레슨 계획·폴더 인덱스

- 레슨 계획: `lesson_plan_input.md` Hangul-3 항목에 **Ji 확인 2026-12-18** 기록됨.
- 폴더 인덱스: `3_Vowels.md`에 "지금 정본: draft/Hangul-3_draft_FINAL.md (Ji 확정 2026-12-18)" 기록됨.
- **인덱스 수정 필요:** "다음 step은 conti" → 셀프피드백 빌드 완료 후. `ji_edit_v1`, `opu_chat_v1` 행 추가.

---

## 3. 자동 승인 적용 (레슨 제작 예외)

- **CLAUDE.md Hard Stop 1 예외 (a):** 레슨 제작은 §1-1에 따라 Ji 확인 전 판의 생성·수정, 수정 고리 산출물의 새 판 생성을 승인한다.
- **세션 한정 auto-accept edits 모드(Shift+Tab):** 이번 세션부터 적용. UI에서 Shift+Tab으로 켜진 시점을 Ji 승인으로 간주해 파일 생성·수정·삭제 전 확인 생략.
- **적용 범위:** `production/` 폴더 안 레슨 제작 파일만. 그 밖은 기존대로 확인 필요.

---

## 4. 다음 세션 수행 순서

### 4-1. 링크 보정 (lesson-link-fix)

**파일명 변경에 따른 가리키는 링크 전체 수정**

| 변경 전 | 변경 후 | 영향 범위 |
|---|---|---|
| [Hangul-3_draft_v2_brian_01.md](../../../02_product/02_course_creation/production/02_Hangul/3_Vowels/draft/Hangul-3_draft_v2_brian_01.md) | [Hangul-3_draft_v2_brian_01.md](../../../02_product/02_course_creation/production/02_Hangul/3_Vowels/draft/Hangul-3_draft_v2_brian_01.md) | Brian 보고, 예측 목록, 인덱스, 지시서, 레슨 계획, 출력 표 등 |

**실행:**


### 4-2. 셀프피드백 실행 (Hangul-3)

**순서 (production_guide_v3 step 3, brian_guide B2~B4):**

1. **출처표 작성** (`출처표.py` 실행)
   - 입력: `--lesson Hangul-3 --dwight Hangul-3_draft_v1_dwight_01.md --brian Hangul-3_draft_v2_brian_01.md --ji-edit Hangul-3_draft_v3_ji_01.md --session Hangul-3_draft_v4_ji_edit_01.md --session-by 메인 --final Hangul-3_draft_FINAL.md --write`
   - 산출: `feedback/feedback_brian/Hangul-3/YYMMDD_Hangul-3_출처표.md`, 레슨지표표.csv 행 갱신

2. **B2 판정 안 작성** (Brian이 수행)
   - 열기: 출처표, FINAL, 예측 목록, v4 재료 시험 중 행, 대사_guide_v3 §0
   - 산출: 예측 목록 파일 끝에 "판정 안" 절 추가(운명 표, 적중, 가름)

3. **Ji 판정 안 확인** (메인 세션이 Ji에게 올림)

4. **B4 이필도 셈** (`판정사례표_셈.py` 실행)
   - 확인된 판정 안 → 판정사례표.csv에 추가 → 셈 → baseline 견주기
   - 산출: 판정사례표 행, 레슨지표표 행, MEMORY "지금 상태" Brian 수 갱신

5. **B3 협업 보고 작성** (Brian이 수행)
   - 열기: FINAL, 모든 agent 판, 출처표, 판정 안, 프로필, 실례집, v4 재료
   - 산출: `feedback/feedback_brian/Hangul-3/YYMMDD_Hangul-3_협업보고_N.md`
   - 핵심: dwight 몫 절(지표, v4 제안 행, Ji가 dwight 원문 고른 자리), v4 제안 행, 프로필/실례집 갱신 안, 두 v1 다음 안, 가이드 개선 안

### 4-3. Hangul-4 지시서 작성 (dwight_guide §7)

**칸 7(지난 레슨 피드백)에 다음을 링크로 연결:**

- Hangul-3 협업 보고 "dwight 몫" 절 → Ji 판정으로 배운 것
- Hangul-3 Brian 보고 11 "dwight 결과물 평가" → Brian 판정으로 배운 것
- **구체적 행동 지침 3줄을 본문에 추가(dwight_guide §7 7-2):**
  - V4-006: "Intro 두 번째 문단에 레슨이 답할 물음(모음 소리는 무엇인가, 왜 영어와 다른가)과 범위(기본→compound, diphthong 아님)를 연다. 목록 나열이 아니라 물음과 범위 열기 모양으로."
  - V4-008: "ㅇ placeholder(첫소리 소리 없음, 빈 원, placeholder consonant)와 ㅡ placeholder vowel(자음이 혼자 설 수 없을 때)을 Hangul-1 stress(한 음절에 자음 5개) + Hangul-2 ㅇ placeholder와 명시적으로 연결한다. 'acts as a placeholder' 한 마디로 끝내지 않는다."
  - V4-009: "진행 안내('Let's go through', 'Now let's talk about', 'Let me give you...'), 예고 안내('I'll tell you why in a moment', 'Well, this is the proper way...'), 확인 안내('If you did, you heard it right'), 축하 안내('congratulations')를 쓰지 않는다. 서술로 연결한다."

**칸 3(고른 Ji 결정):** V4-002, **V4-006, V4-008, V4-009** 추가 (시험 중 행, 대사_guide_v3보다 앞섬)

---

## 5. 읽는 순서 (다음 세션 시작 시)

1. **이 핸드오프**
2. `production_guide_v3` §1 step 3, §3 Ji 확인·셀프 검토, §4 수정 고리, §5 판·파일
3. `brian_guide` §3 B2, B3, B4
4. `dwight_guide` §7 지시서 칸, §4 배운 것 쌓기
5. `출처표.py` 머리(실행법), `판정사례표_셈.py` `--lesson` 설명
6. Hangul-3 레슨 계획 항목, 폴더 인덱스 `3_Vowels.md`
7. Hangul-3 Brian 보고([261218_Hangul-3_v2_brian_01_보고.md](../../../02_product/02_course_creation/production/02_Hangul/3_Vowels/feedback/261218_Hangul-3_v2_brian_01_보고.md)), 예측 목록([261218_Hangul-3_v1_dwight_01_예측.md](../../../02_product/02_course_creation/production/02_Hangul/3_Vowels/self-check/261218_Hangul-3_v1_dwight_01_예측.md))
8. Hangul-3 협업 보고(있으면), Hangul-2 협업 보고(261217_Hangul-2_협업보고.md) 3·4절
9. `대사_guide_v3` §0, §3, §4(4MAT·CLEAR는 프로필 §10·실례집 §11-4 포인터), v4 재료 시험 중 행
10. `Ji_목소리_프로필` §10, `15_실례집` §11-4
11. `ji-script-writing` 스킬 §5 "Brian이 검토할 때" (셀프 점검 순서)

---

## 6. 빌드 상태 (셀프 지속개선 체계)

- **빌드 1(카드, 링크, MEMORY):** 완료 (2026-12-14)
- **빌드 2(v4 재료, 프로필, 실례집, 셈.py, 출처표, 레슨지표표, 협업보고):** 완료 (2026-12-15)
- **빌드 3(가·나·다 단계, 판정은 FINAL 기준, B2는 FINAL 뒤):** 완료 (2026-12-17, Ji "전부 Yes")
- **지금:** Hangul-3이 첫 실전 적용 레슨. Hangul-2는 출처표만 있음(판정 안·협업 보고 대기 중).

---

## 7. 열지 않는 것 (Hard Stop 5, production_guide_v3 §0)

- [_archive/](../../) 옛 판, 작업 자료
- 같은 레슨의 전 판(지금 작업의 입력이 아닌 판) — Ji가 열지 말라고 할 때까지
- Brian 메모리 폴터 안 판정 자료(예측, 판정 안, 판정사례표, 레슨지표표) — dwight는 feedback 폴터만 읽음
- `revision_guide_v1`, `self_check_system_v1` — Brian만 쓰고 dwight는 열지 않음

---

## 8. 다음 세션 시작 첫 액션

1. `lesson-link-fix` 스킬로 링크 조사 실행
2. 조사 결과와 1차 판단을 Ji에게 올리고 "응" 받기
3. "응"이면 링크 일괄 수정 → Hangul-3 인덱스도 함께 갱신(`ji_edit_v1`, `opu_chat_v1` 행 추가, "다음 step" 수정)
4. `출처표.py` 실행으로 셀프피드백 시작

---

## 9. 참고: Hangul-4 레슨 계획 핵심 (lesson_plan_input.md)

| 항목 | 내용 |
|---|---|
| 레슨 핵심 | 자음의 세 종류(Plain, Tense, Aspirated)와 짝, 받침이 무엇이고 뒤에 음절이 없을 때 나는 7개 소리, 받침 긴장으로 쌍자음 발음하는 법, 겹받침에서 소리 나는 자음 |
| 레슨 사이 | ← Hangul-2: ㅅ 발음법·쌍자음 발음법 이어받음, ← Hangul-1/2: 받침 심화 시작, ← Hangul-3: 다음 레슨에서 받침 배운다고 예고함, ← Hangul-1: Dad VS 닫 짧게 들려줌(여기서 깊이 다룸), → Hangul-5: sound change rule 넘김 |

---

## 10. 특이사항·주의

- **컨티(conti)는 셀프피드백 빌드 완료 후.** 지금 단계는 대사 셀프피드백과 Hangul-4 지시서까지만.
- **자동 승인**은 `production/` 안 레슨 제작 파일에만 적용. 가이드, 지시서, 메모리, 스킬 등은 기존처럼 Ji 확인 필요.
- **링크 사슬 규칙(dwight_guide §4):** 새 파일 머리 `입력:` 줄은 링크로, 레슨 폴터 인덱스에 행 추가. Brian 메모리 안 파일은 인덱스 "바깥에 있는 것"에만 한 줄.
- **두 v1 가이드 수정 권한:** Brian이 덮어쓰되 Ji "응" 뒤만. dwight는 고치지 않음.

---

이 핸드오프만 읽으면 다음 세션이 원천을 다시 찾지 않고 바로 실행할 수 있도록 했다. 파일은 만들지 않고 대화창에 둔다.

`본질 점검: 문제 = Hangul-3 셀프피드백을 완료해 그 결과를 Hangul-4 지시서에 연결하는 것. 핵심 전제 = FINAL 뒤 출처표 → B2 → Ji 확인 → B4 → B3 → 다음 지시서 칸 7 순서(production_guide_v3 step 3, brian_guide B2~B4). 출처 = production_guide_v3, brian_guide, dwight_guide §7, 빌드설계안_단계별출처표_261217. 따진 결과 = 그대로.`