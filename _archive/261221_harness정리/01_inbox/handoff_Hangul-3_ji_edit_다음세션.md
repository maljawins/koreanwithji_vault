# 다음 세션 핸드오프: Hangul-3 ji_edit v1 (메인 세션이 Ji와 함께 대사 다듬기)

**작성 일시**: 2026-12-18
**목적**: Brian v1 수정본을 받아 Ji가 ji_edit으로 다듬는 다음 세션 준비. 별도 agent 없이 메인 세션이 Ji와 직접 작업.

---

## 1. 지금 상황 한눈에 보기

| 항목 | 상태 | 비고 |
|------|------|------|
| **Hangul-2 FINAL** | ✅ Ji 확정 2026-12-16 | `production/02_Hangul/2_Consonants/draft/Hangul-2_draft_FINAL.md` |
| **Hangul-3 dwight v1** | ✅ 작성 완료 2026-12-17 | `production/02_Hangul/3_Vowels/draft/Hangul-3_draft_son_dw_v1.md` (약 1,350단어, 9.0분) |
| **Hangul-3 Brian v1** | ✅ 검토·수정 완료 2026-12-18 | `production/02_Hangul/3_Vowels/draft/Hangul-3_draft_v1_brian.md` (약 1,280단어, 8.5분) |
| **Brian 보고** | ✅ 작성 완료 | [261218_Hangul-3_v2_brian_01_보고.md](../../../02_product/02_course_creation/production/02_Hangul/3_Vowels/feedback/261218_Hangul-3_v2_brian_01_보고.md) |
| **예측 목록** | ✅ 작성 완료 | [261218_Hangul-3_v1_dwight_01_예측.md](../../../02_product/02_course_creation/production/02_Hangul/3_Vowels/self-check/261218_Hangul-3_v1_dwight_01_예측.md) (18개 예측, 17개 고침 적용) |
| **두 v1 가이드** | ✅ 갱신 완료 | `revision_guide_v1.md` §2, `self_check_system_v1.md` |
| **레슨 폴더 인덱스** | ✅ Brian v1 행 추가 | `production/02_Hangul/3_Vowels/3_Vowels.md` |
| **ji_edit v1** | 🔄 **다음 작업** | `production/02_Hangul/3_Vowels/draft/Hangul-3_draft_v3_ji_01.md` (이미 생성됨, Ji 수정 들어감) |

---

## 2. 다음 세션이 해야 할 일: **Hangul-3 ji_edit v1 작성**

**작업 카드**: `revision_guide_v1.md` §1-2 (Ji 확인 뒤: Ji의 수정과 피드백을 반영할 때)  
**흐름**: `production_guide_v3.md` step 3 — 가단계(Ji ji_edit) → 나단계(Ji와 메인 세션) → 다단계(FINAL) → 출처표.py → B2 판정 안

### 2-1. 읽는 순서 (이 순서대로)

```
1. 이 핸드오프 파일
2. 02_product/02_course_creation/production/02_Hangul/3_Vowels/self-check/261218_Hangul-3_v1_dwight_01_예측.md (Brian이 고친 곳과 예측)
3. production/02_Hangul/3_Vowels/draft/Hangul-3_draft_v1_brian.md (Brian 수정본, 베이스)
4. production/02_Hangul/3_Vowels/draft/Hangul-3_draft_v3_ji_01.md (이미 생성됨, Ji 수정 들어갈 파일)
5. production/02_Hangul/3_Vowels/draft/Hangul-3_draft_son_dw_v1.md (dwight 원본, 비교용)
6. 기준: 대사_guide_v3 §0~§6, §3 기준 지도, display_guide [확정]
7. 입력: outline v2, 레슨 계획 Hangul-3, raw 지정, 연관 레슨 대사(Hangul-1 FINAL, Hangul-2 FINAL)
8. .claude/skills/ji-script-writing/SKILL.md §3-1 "쓰기 직전 프로필 다시 읽기"
9. 02_product/02_course_creation/production/02_Hangul/3_Vowels/feedback/261218_Hangul-3_v2_brian_01_보고.md §6 (dwight 결과물 평가 — Brian이 고친 원인 갈래)
10. 02_product/02_course_creation/production/02_Hangul/2_Consonants/self-check/261217_Hangul-2_협업보고.md §3-4 (v4 재료 제안 행, V4-006/007/008/009)
```

### 2-2. 입력 파일들

| 구분 | 경로 | 비고 |
|------|------|------|
| **Brian 수정본(베이스)** | `production/02_Hangul/3_Vowels/draft/Hangul-3_draft_v1_brian.md` | Ji가 고칠 때 이 파일을 복사해 ji_edit v1로 시작 |
| **ji_edit v1(작업 파일)** | `production/02_Hangul/3_Vowels/draft/Hangul-3_draft_v3_ji_01.md` | 이미 생성됨. 파일 머리는 dwight v1 그대로. Ji 수정 들어갈 자리다 |
| **제작 outline** | `production/02_Hangul/2_Consonants/outline/Hangul-2_outline_v2.md` | Ji 확인 전, ji_edit 논리 변경 반영. 논리의 정본(§1-2) |
| **레슨 계획** | `production/lesson_plan_input.md` (Hangul-3 항목 + 코스 공통 표) | |
| **raw 지정** | 레슨 계획과 outline이 가리키는 부분 | |
| **연관 레슨 대사** | `production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_FINAL.md` (음절 블록, Romanization 비유, 발음 차이)<br>`production/02_Hangul/2_Consonants/draft/Hangul-2_draft_FINAL.md` (첫소리 ㅇ placeholder, 네/데 뭐/붜) | 대사_guide_v3 §2-4 |

### 2-3. Brian이 고친 핵심 17곳 (예측 목록 P-01~P-17)

| ID | 고침 | 적용 기준 | 예측 |
|----|------|-----------|------|
| B1-01 | Intro: What(미리보기) 문장 추가 | V4-006 | 맞음 |
| B1-02/04 | ㅇ/ㅡ placeholder 명시적 연결 | V4-008 | 맞음/부분 |
| B1-03/05/07/10/15/17 | 불필요 안내 제거(진행/예고/확인/축하) | V4-009 | 맞음/틀림(05) |
| B1-06 | "kind of" → "can" | humanizer §12 | 맞음 |
| B1-08 | "What are compound vowels?" 질문→서술 | V4-005 | 맞음 |
| B1-09 | "completely different" → 구체적 대비 | §1-1 1 | 맞음 |
| B1-11 | "The truth is" 제거, "pointless" 서술 유지 | V4-005 | 부분 |
| B1-12 | 영어 철자 비유(Here/Hear) 대사로 연결 | 실례집 §11-4 Calibrate | 맞음 |
| B1-13 | "The good news is" 제거, "almost always"→"exactly" | V4-009, §5-5 | 부분 |
| B1-14 | ㅢ "don't trust romanization" 반복 제거 | V4-001 | 맞음 |
| B1-16 | Summary: 약속 닫기("As for... now that you know") | §5-3, 프로필 §7·§8 | 부분 |

---

## 3. ji_edit 작업 규칙 핵심 (revision_guide_v1 §1-2)

| 규칙 | 내용 |
|------|------|
| **베이스는 Brian 수정본** | [Hangul-3_draft_v2_brian_01.md](../../../02_product/02_course_creation/production/02_Hangul/3_Vowels/draft/Hangul-3_draft_v2_brian_01.md)를 복사해 `Hangul-3_draft_v3_ji_01.md`에 작업. dwight 원본은 비교용만. |
| **수정을 논리와 대사로 가른다** | 고친 이유가 주장·순서·연결이 틀려서인가(논리 → outline 새 판), 뜻은 맞는데 원어민이 그 자리에서 할 말이 아니라서인가(대사)? |
| **Ji의 수정은 ji_edit에만** | outline은 Ji가 outline 판을 보고 준 피드백으로만 바뀜. ji_edit 자체가 Ji의 피드백. |
| **수정기록 계기** | "draft v1 ji_edit"로 적음. outline 다음 판은 Ji가 outline 보고 준 피드백으로 만듦(예외: ji_edit는 draft에만). |
| **영어만 고친 수정** | 바로 대사_guide로 감. outline 안 바꿈. |
| **한국어 메모로 준 내용** | 한국어 느낌·메시지·뉘앙스를 100% 영어로 살림. 순서 억지로 유지 안 함. 직역 어색하면 의역. |
| **Ji가 고친 논리가 outline에 영향 주면** | 나단계 판 먼저 쓰고(이게 Ji 최신 결정), 그다음 논리 수정 outline 새 판에 옮김. 같은 자리에서 Agent가 영향 범위 찾음. |
| **Ji 확인** | 나단계 판과 outline 새 판 같이 한 번 받음. 보고 맨 위에 outline 어떻게 바뀌었는지, Agent가 다른 자리 어디 고쳤는지 묶음. |

---

## 4. 주의할 점 (Brian 보고 §6, §11 + 경험칙)

| 주의 | 내용 |
|------|------|
| **V4-008 placeholder** | Brian이 이미 명시적 연결 강화함. Ji가 더 구체화하거나 다른 표현 원하면 반영. |
| **V4-006 여는 말 What** | Brian이 Intro에 미리보기 추가함. Ji가 모양 다르게 원하면 수정. |
| **V4-009 안내 제거** | Brian이 6곳 제거함. "congratulations"(B1-05)는 Ji 몫 가능성 높음(성취감용). |
| **§5-3 맺음 약속 닫기** | Brian이 "As for... now that you know" 패턴 적용함(B1-16). Hangul-1, 1-2 패턴과 일치하나 Ji가 다르게 쓸 수 있음. |
| **Calibrate(헷갈림 답)** | Brian이 영어 비유(Here/Hear)를 대사로 연결함(B1-12). dwight는 화면만 맡겼음. Ji가 더 자연스럽게 원하면 다듬기. |
| **인사 없음** | Hangul-3 레슨 계획에 인사 행 없음. 대사_guide_v3 §5-7 따름. |
| **dwight 원문 고른 자리** | Hangul-2에서 Ji가 dwight 원문 고른 자리 0곳(운명 D 0건). Brian이 고친 곳 위주로 검토. |
| **중복 romanization** | Brian이 ㅢ에서 "don't trust romanization" 반복 제거함(B1-14). V4-001 적용. |

---

## 5. 산출물 경로 및 파일명

| 항목 | 값 |
|------|-----|
| **폴더** | `production/02_Hangul/3_Vowels/draft/` |
| **작업 파일** | `Hangul-3_draft_v3_ji_01.md` (이미 생성됨, Ji 수정 들어감) |
| **나단계 판** | `Hangul-3_draft_v1_ji_edit_완성.md` (메인 세션이 Ji 수정 반영해 작성) |
| **나단계 v2** | `Hangul-3_draft_v1_ji_edit_v2.md` (Ji 2차 수정 시) |
| **FINAL** | `Hangul-3_draft_FINAL.md` (Ji 확정 시) |
| **인덱스 행** | `production/02_Hangul/3_Vowels/3_Vowels.md`에 각 판 행 추가 |
| **출처표** | `production/02_Hangul/3_Vowels/draft/Hangul-3_출처표.md` (FINAL 뒤 출처표.py로 생성) |
| **협업 보고** | `.claude/agent-memory/feedback/feedback_brian/Hangul-3/261218_Hangul-3_협업보고_N.md` (B3) |

---

## 6. 다음 세션 시작 시 실행 순서

```markdown
1. 이 핸드오프 파일 읽기
2. 예측 목록 읽기 (Brian이 고친 곳 17개, 예측 맞음/부분/틀림)
3. Brian 수정본(Hangul-3_draft_v2_brian_01.md) 전체 읽기 — 베이스가 됨
4. ji_edit v1(Hangul-3_draft_v3_ji_01.md) 열기 — 이미 생성됨, 파일 머리 확인
5. 기준 문서들 읽기 (대사_guide_v3 §0~§6, §3 지도, display_guide [확정])
6. 입력 문서들 읽기 (outline v2, 레슨 계획 Hangul-3, 연관 레슨 대사)
7. ji-script-writing SKILL §3-1 "쓰기 직전 프로필 다시 읽기" 수행
8. Ji와 함께 ji_edit 작업: Brian 수정본 바탕으로 Ji가 한국어 메모/수정 주기
   - 수정마다 논리/대사 판별
   - 논리 수정 시 outline v2 영향 범위 확인
   - 영어만 고침은 대사_guide로
9. 나단계 판 작성 (메인 세션이 Ji 수정 반영)
10. Ji 확인 → 나단계 v2 또는 FINAL 확정
11. 출처표.py 돌리기 → B2 판정 안 진행
```

---

## 7. 본질 점검 (CLAUDE.md §6-5)

**문제**: Brian v1 수정본을 베이스로 Ji가 ji_edit을 통해 Agent 몫 수정을 최소화하는 FINAL급 대사를 만든다.

**핵심 전제**: 
- 평가 기준은 최신 기준(대사_guide_v3, 프로필, 실례집, v4 재료 V4-006~009). Brian이 이미 적용한 것들은 검토만 하면 됨.
- dwight가 받은 기준에 없던 v4 행(V4-006, 007, 008, 009)은 Brian이 이미 고쳤으나, Ji가 더 다르게 원할 수 있음.
- 수정은 논리/대사로 갈라 논리는 outline에, 대사는 대사_guide에 반영.
- Hangul-2 협업 보고에서 드러난 핵심 원인(V4-008 placeholder, V4-006 What, V4-009 안내, §5-3 맺음)은 이미 Brian이 반영함.

**출처**: revision_guide_v1 §1-2, production_guide_v3 step 3, brian_guide B1 보고 §6·§11, Hangul-2 협업 보고.

**따진 결과**: Brian이 이미 v4 시험 중 행들을 적용해 주요 Agent 몫을 잡았으므로, Ji는 취향·표현·논리 미세 조정 위주로 ji_edit 하면 됨. 이 핸드오프가 위 순서를 명시하므로 그대로 수행하면 됨.

---

## 8. 완료 후 다음 단계

```
ji_edit v1 → 나단계 판(메인 세션 작성) → Ji 2차(필요 시) → FINAL 확정
    ↓
출처표.py 실행 → B2 판정 안(Brian) → B4 셈 → B3 협업 보고 → Hangul-3 outline v2 → Hangul-4 준비
```

---

**이 핸드오프로 다음 세션에서 바로 Hangul-3 ji_edit v1 작업 시작 가능.** 질문 있으면 Ji에게 바로 묻기.