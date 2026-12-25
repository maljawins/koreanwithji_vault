# 다음 세션 핸드오프: Hangul-3 Dwight v1 작성 (메인 세션이 Dwight 역할 수행)

**작성 일시**: 2026-12-17
**목적**: 별도 Dwight 서브에이전트 호출 없이, 메인 세션이 Dwight의 작업 카드(D1)를 따라 Hangul-3 Vowels 초안을 작성한다.

---

## 1. 지금 상황 한눈에 보기

| 항목 | 상태 | 비고 |
|------|------|------|
| **Hangul-2 FINAL** | ✅ Ji 확정 2026-12-16 | `production/02_Hangul/2_Consonants/draft/Hangul-2_draft_FINAL.md` |
| **Hangul-2 출처표** | ✅ S27/S45 수정 완료 | [261217_Hangul-2_출처표.md](../../../02_product/02_course_creation/production/02_Hangul/2_Consonants/self-check/261217_Hangul-2_출처표.md) |
| **Hangul-2 B2 판정 안** | ✅ Ji 승인(4건 모두 "응") | 운명 A13/B50/C0/D0/E7/F4 |
| **Hangul-2 B4 셈** | ✅ 레슨지표표 갱신 | dwight 생존율 18.6%, Brian 문장 적중률 23.6% |
| **Hangul-2 B3 협업보고** | ✅ 작성 완료 | [261217_Hangul-2_협업보고.md](../../../02_product/02_course_creation/production/02_Hangul/2_Consonants/self-check/261217_Hangul-2_협업보고.md) |
| **Hangul-2 outline v2** | ✅ Ji 확인 전 | ji_edit 논리 변경 17개 반영, `outline/Hangul-2_outline_v2.md` |
| **Hangul-3 지시서** | ✅ 칸 2·7 채움 | [261217_Hangul-3_v1_dwight_01_대사_지시서.md](../../../02_product/02_course_creation/production/02_Hangul/3_Vowels/지시서/261217_Hangul-3_v1_dwight_01_대사_지시서.md) |

---

## 2. 다음 세션이 해야 할 일: **Hangul-3 Dwight v1 작성**

**작업 카드**: `dwight_guide.md` §3 D1 (33-39행)

### 2-1. 읽는 순서 (이 순서대로)

```
1. .claude/agent-memory/dwight/MEMORY.md          (지금 상태, 배운 것)
2. .claude/agent-memory/dwight/dwight_guide.md    (전체)
3. 지시서: 02_product/02_course_creation/production/02_Hangul/3_Vowels/지시서/261217_Hangul-3_v1_dwight_01_대사_지시서.md (칸 3 고른 Ji 결정 포함)
4. 기준: 대사_guide_v3 §0~§6, §3 기준 지도, display_guide [확정]
5. 입력: outline v2, 레슨 계획 Hangul-3, raw 지정, 연관 레슨 대사
6. .claude/skills/ji-script-writing/SKILL.md      (쓰기 직전 프로필 다시 읽기)
7. 작성 → 셀프 점검(지시서 칸 7, v4 행) → MEMORY "배운 것" 적재
```

### 2-2. 입력 파일들 (지시서 칸 2가 가리키는 것)

| 구분 | 경로 | 비고 |
|------|------|------|
| **제작 outline** | `production/02_Hangul/2_Consonants/outline/Hangul-2_outline_v2.md` | Ji 확인 전, ji_edit 논리 변경 반영 |
| **레슨 계획** | `production/lesson_plan_input.md` (Hangul-3 항목 + 코스 공통 표) | |
| **raw 지정** | 레슨 계획이 가리킨 파일·부분 | 메인 세션이 지정 |
| **연관 레슨 대사** | `production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_FINAL.md` (음절 블록)<br>`production/02_Hangul/2_Consonants/draft/Hangul-2_draft_FINAL.md` (첫소리 ㅇ) | |

### 2-3. 고른 Ji 결정 (지시서 칸 3)

지시서의 "3. 고른 Ji 결정" 칸에 적힌 줄만 읽는다. 가이드 본문과 부딪히면 그 결정이 앞선다.

---

## 3. 작성 규칙 핵심 (dwight_guide §3-1, §4)

| 규칙 | 내용 |
|------|------|
| **레슨 전체를 한 번에 쓴다** | 문단은 스스로 나눔 |
| **기준 네 편이 말투 출발점** | 1-1, 1-2, 2-1, Hangul-1 FINAL 통째로 읽기 |
| **Ji 목소리 프로필 전체** | 쓰기 직전 다시 읽기 |
| **실례집 §11-4** | 기능별 최고 예는 "옮겨 쓸 문장이 아니라 그 자리가 하는 일을 재는 잣대" |
| **v4 재료 시험 중 행** | 쓰기 전에 읽지 않고 **셀프 점검 때** 읽음 (V4-006, 007, 008, 009) |
| **의도 주석** | 대사 한 덩어리(문단)마다 HTML 주석 하나: 의도/배경/근거/판단 근거(기준 편, 실례집, v4 행, outline, 레슨 계획, raw) |
| **화면 메모** | 대사 사이에 `> 화면:`으로, 무엇을 보여 주는지만 |
| **파일 머리** | 레슨, 판(v1 dwight), 날짜, 입력(outline 판 + 지시서 링크), 상태(Ji 확인 전, Brian 검토 전) |
| **링크 사슬** | 파일 머리 `입력:` 줄에 입력 파일을 링크로, 레슨 폴더 인덱스에 행 추가 |
| **두 스킬 금지** | i-have-adhd, get-to-the-point-skill은 대사 본문과 주석에 쓰지 않음 |

---

## 4. 셀프 점검 (작성 후, 내기 전)

**dwight_guide §4 / ji-script-writing §5 순서**:

1. **지시서 칸 7 읽기**: Hangul-2 협업보고 3. dwight 몫, Brian 보고 11, v4 시험 중 행(V4-006~009)
2. **판별 질문 대보기**: 
   - V4-006: 여는 말에 What(미리보기) 있는가?
   - V4-007: 4MAT·CLEAR 렌즈(빔/덧댐)로 고칠 곳 없는가?
   - V4-008: placeholder(ㅇ, ㅡ) 설명을 미루지 않았는가?
   - V4-009: 진행 안내·로마자 재설명 등 불필요한 안내 남기지 않았는가?
3. **고친 곳 주석에 근거 남기기**: 적용한 v4 행, 실례집 예, 기준 편 위치
4. **MEMORY "배운 것" 적재**: 
   - 출처 1: Brian 판정(지난 레슨 Brian 보고 11 "dwight 결과물 평가")
   - 출처 2: Ji 판정(지난 레슨 협업보고 "dwight 몫" 절)
   - 부딪히면 Ji 판정 따르고 Brian 판정 줄에 "Ji 판정으로 뒤집힘" 적기

---

## 5. 산출물 경로 및 파일명

| 항목 | 값 |
|------|-----|
| **폴더** | `production/02_Hangul/3_Vowels/draft/` |
| **파일명** | [Hangul-3_draft_v1_dwight_01.md](../../../02_product/02_course_creation/production/02_Hangul/3_Vowels/draft/Hangul-3_draft_v1_dwight_01.md) (Claude Code Sonnet 환경) |
| **인덱스 행** | `production/02_Hangul/3_Vowels/3_Vowels.md`에 행 추가 |
| **보고** | [261217_Hangul-3_v1_dwight_01_보고.md](../../../02_product/02_course_creation/production/02_Hangul/3_Vowels/feedback/261217_Hangul-3_v1_dwight_01_보고.md) |
| **MEMORY 갱신** | [.claude/agent-memory/dwight/MEMORY.md](../../../.claude/agent-memory/dwight/MEMORY.md) "지금 상태", "배운 것" |

---

## 6. Hangul-3 레슨 핵심 (레슨 계획 + outline_ji 요약)

| 핵심 | 내용 |
|------|------|
| **ㅡ placeholder** | 초보자에게 가장 중요한 모음. 자음이 혼자 설 수 없을 때 placeholder 모음이 되어 영어 외래어 약 10,000개 읽게 함 (stress → 스트레스 4음절) |
| **compound vowel ≠ diphthong** | 글라이딩 없이 한 음절로 끝남. 영어 diphthong(my, day)과 완전히 다름 |
| **ㅐ/ㅔ, ㅒ/ㅖ, ㅚ/ㅙ/ㅞ = 같은 소리** | 차이 배우는 건 pointless. 한국인은 들을 때 차이 못 느낌. 단어마다 철자 익힘 (영어 Hear/Here처럼) |
| **Ji 표기 romanization** | ㅐ/ㅔ=eh, ㅒ/ㅖ=yeh, ㅚ/ㅙ/ㅞ=weh, 와=wa, 위=wi, 워=wuh, 의=ui(영어에 없는 소리, romanization 믿지 말 것) |
| **자료** | Hongdae guy(credit @seansolo, "Do you live alone"), Brother 으 영상 |

---

## 7. 주의할 점 (지시서 칸 6 + 경험칙)

| 주의 | 내용 |
|------|------|
| **Hangul-2 → 3 연결** | Hangul-2가 ㅇ을 "소리 없는 placeholder"로 설명했음. Hangul-3은 ㅇ과 모음을 짝지어 읽고, ㅡ가 자음 placeholder 역할을 설명함 |
| **ㅔ/ㅝ 재등장** | Hangul-2 3부에서 네/뭐 예에 ㅔ/ㅝ가 등장했음. 이번엔 모음 모양·소리 가르치는 자리이므로 목적에 맞춰 다시 씀 |
| **인사 없음** | 레슨 계획 Hangul-3에 인사 행 없음 → 인사 쓰지 않음 (대사_guide_v3 §5-7) |
| **v4 행 적용** | V4-006(여는 말 What), V4-007(빔/덧댐), V4-008(placeholder 연결), V4-009(불필요 안내 금지) — **셀프 점검 때** 적용 |

---

## 8. 다음 세션 시작 시 실행 순서

```markdown
1. 이 핸드오프 파일 읽기
2. .claude/agent-memory/dwight/MEMORY.md 읽기 (지금 상태, 배운 것)
3. .claude/agent-memory/dwight/dwight_guide.md 읽기 (전체)
4. 지시서 02_product/02_course_creation/production/02_Hangul/3_Vowels/지시서/261217_Hangul-3_v1_dwight_01_대사_지시서.md 읽기
5. 기준 문서들 읽기 (대사_guide_v3 §0~§6, §3 지도, display_guide [확정])
4. 입력 문서들 읽기 (outline v2, 레슨 계획 Hangul-3, raw 지정, 연관 레슨 대사)
5. ji-script-writing SKILL §3-1 "Brian이 검토할 때"의 "쓰기 직전 프로필 다시 읽기" 수행
6. Hangul-3 대사 전체 작성 (문단마다 의도 주석, 화면 메모 포함)
7. 셀프 점검 (지시서 칸 7, v4 행 V4-006~009 판별 질문 대보기)
8. 파일 저장 + 인덱스 행 추가 + 보고 작성 + MEMORY 갱신
9. 메인 세션에 보고 제출 → Brian 호출 준비
```

---

## 9. 본질 점검 (CLAUDE.md §6-5)

**문제**: 메인 세션이 Dwight 역할을 대신해 Hangul-3 초안을 작성할 때, Dwight가 가진 기준(기준 네 편, 프로필, 실례집, v4 행)과 맥락(지난 레슨 피드백)을 온전히 적용해 Agent 몫 수정을 최소화하는 초안을 낸다.

**핵심 전제**: Dwight 서브에이전트가 읽는 문서·순서·규칙을 메인 세션이 그대로 따라야 함. 특히 **기준 네 편을 통째로 읽고, v4 시험 중 행은 쓰기 전에 읽지 않고 셀프 점검 때만 적용**하는 순서(빌드5 역설계 §1-3)가 핵심.

**출처**: dwight_guide §3-1, §4, ji-script-writing §5, 빌드5_역설계 §1-3

**따진 결과**: 이 핸드오프가 위 순서를 그대로 명시하므로 그대로 수행하면 됨.

---

## 10. 완료 후 다음 단계

작성 완료 → 메인 세션에 보고 제출 → 메인 세션이 **Brian 호출** (brian_guide B1 카드) → Brian이 검토·수정 → B2 판정 안 → B4 셈 → B3 협업보고 → Hangul-3 outline v2 → Hangul-4 준비

---

**이 핸드오프로 다음 세션에서 바로 Hangul-3 Dwight v1 작성 시작 가능.** 질문 있으면 Ji에게 바로 묻기.