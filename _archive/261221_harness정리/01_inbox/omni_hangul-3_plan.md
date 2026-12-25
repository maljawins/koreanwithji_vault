# Hangul-2 셀프체크 완료 → Hangul-3 생산 사이클 실행 계획

**작성 일시**: 2026-12-17
**목적**: Hangul-2 FINAL 데이터를 이용해 Brian의 셀프체크(B2 판정 안, B4 셈, B3 협업 보고)를 완료하고, 그 결과를 Hangul-3 지시서에 반영해 Dwight → Brian 첫 바퀴를 돌린다.

---

## 1. 현재 상태 요약 (증거 경로 포함)

| 항목 | 상태 | 증거 |
|------|------|------|
| **Hangul-2 FINAL** | ✅ Ji 확정 2026-12-16 | `production/02_Hangul/2_Consonants/draft/Hangul-2_draft_FINAL.md` 머리 주석 |
| **출처표(261217)** | ✅ 생성됨, S27/S45 오연결 있음 | [261217_Hangul-2_출처표.md](../../../02_product/02_course_creation/production/02_Hangul/2_Consonants/self-check/261217_Hangul-2_출처표.md) |
| **B2 판정 안** | ❌ 미수행 (메인 블로커) | `2_Consonants.md` 행 14: "Brian 판정 안(B2) 아직 없음" |
| **B4 이해도 셈** | ❌ 대기 (B2 뒤) | `brian_guide.md` §3 B4 |
| **B3 협업 보고** | ❌ 대기 (B4 뒤) | `brian_guide.md` §3 B3, Hangul-3 지시서 칸 7 비어 있음 |
| **Hangul-3 지시서** | ⚠️ 칸 2·7 비어 있음 | [261217_Hangul-3_v1_dwight_01_대사_지시서.md](../../../02_product/02_course_creation/production/02_Hangul/3_Vowels/지시서/261217_Hangul-3_v1_dwight_01_대사_지시서.md) |
| **outline v2 필요** | ⚠️ ji_edit 논리 변경 반영 필요 | `2_Consonants.md` 행 14 "ji_edit 논리 변경으로 outline v2 필요" |
| **Codex 환경** | 공유 자원, 파일명만 다름 | [AGENTS.md](../../../AGENTS.md), `conversation_log` 2026-12-17 18:06 |
| **Auto 모드** | 세션 한정 승인됨 (Shift+Tab) | [CLAUDE.md](../../../CLAUDE.md) Hard Stop 1 예외 (b), `conversation_log` 2026-12-14 23:41 |

---

## 2. 실행 순서 (의존성 순)

### Phase 1: Hangul-2 후속 작업 완료 (블로커 해소)

#### 1.1 B2 판정 안 작성 (Brian 수행)
- **입력**: FINAL, 출처표(운명 후보 A~E, 문장 경로), Dwight v1·Brian v1 판, 예측 목록(261215_v1_dwight_예측)
- **산출**: 예측 목록 파일 끝에 "판정 안" 절 추가
  - 운명 표(A~F), 적중(맞음/부분/틀림), 가름(맞음 예상 / Ji 확인 필요)
  - 의도 칸: 의도 맞음·표현 빗나감 / 의도 다름
- **기준**: `brian_guide.md` §3 B2 (91-118행), `grilling/판정사례표_셈.py` `sentences()`로 문장 분할, 0.95 문턱
- **검증**: 운명 A~F 합 = dwight판 문장 수, Agent 몫 + Ji 몫 = 판정 행 수

#### 1.2 Ji 판정 확인
- **대상**: B2 판정 안의 "Ji 확인 필요" 줄만 훑어 승인
- **기준**: `brian_guide.md` B2 "Ji는 'Ji 확인 필요' 줄을 훑는다"

#### 1.3 B4 이해도 셈
- **입력**: 확인된 판정 안, `grilling/판정사례표.csv`, `grilling/판정사례표_셈.py`
- **산출**:
  - 판정사례표 행 추가
  - `grilling/레슨지표표.csv` Hangul-2 행 1개 (기준별 표, 맞은 곳 지도 포함)
  - MEMORY "지금 상태"에 Brian 수만 갱신
- **기준**: `brian_guide.md` §3 B4 (134-146행), 셈.py `--lesson`로 동일 표 읽음

#### 1.4 B3 협업 보고
- **입력**: FINAL, 모든 agent 판과 보고, 출처표, 확인된 판정 안, 대사_guide_v3 §3 지도, v4 재료
- **산출**: `.claude/agent-memory/feedback/feedback_brian/Hangul-2/{YYMMDD}_Hangul-2_협업보고_N.md`
  - 맞은 곳 지도(운명 A+D 몰린 곳), 기준별 표(고침 B+C+E 몰린 곳 → v4 제안 행)
  - dwight 몫: 지표(생존율, 유지율, 자리 적중률), Ji가 dwight 원문 고른 자리(운명 D), 출처표 1·3·4절 링크
  - v4 재료 제안 행(회귀 점검 포함), Ji 목소리 프로필/실례집 갱신 안, 두 v1 다음 안
- **기준**: `brian_guide.md` §3 B3 (120-132행)

#### 1.5 Hangul-2 outline v2 작성
- **계기**: ji_edit에서 논리 변경(3부 이유 Korean Linguist+Go Billy, ㅅ 받침 까닭, ㅈ~ㅍ "This is", placeholder 설명, romanization 주의 삭제 등)
- **입력**: outline v1, ji_edit/ji_session 논리 변경분, revision_guide_v1 §1-2 흐름
- **산출**: `outline/Hangul-2_outline_v2.md`, `수정기록/Hangul-2_outline_v1tov2_수정기록.md`
- **Ji 확인**: outline v2에 대해 한 번 받음
- **레슨 계획 갱신**: 상태 칸에 outline v2 Ji 확인 기록

### Phase 2: Hangul-3 지시서 완성 및 첫 바퀴 실행

#### 2.1 Hangul-3 지시서 칸 2·7 채우기
- **칸 2(입력)**: outline v2 링크 + 레슨 계획 Hangul-3 항목 + 코스 공통 표 + 연관 레슨(Hangul-1 FINAL, Hangul-2 FINAL)
- **칸 7(지난 레슨 피드백)**: 
  - B3 협업 보고 "dwight 몫" 절 링크
  - Brian 보고 11 "dwight 결과물 평가" 링크
  - v4 재료 시험 중 행 ID (V4-001, V4-002 등 Hangul-2 판정에서 추가된 행)

#### 2.2 Dwight 호출 → Hangul-3 dwight v1 작성
- **입력**: 지시서(칸 3 고른 Ji 결정 포함), outline v2, 레슨 계획, raw 지정, 연관 레슨 대사
- **과정**: MEMORY → dwight_guide → 지시서 → 기준(대사_guide_v3 §0~§6, §3 지도, display_guide [확정]) → 입력 → ji-script-writing(프로필 재읽기) → 작성 → 셀프 점검(지시서 칸 7, v4 행) → MEMORY "배운 것" 적재
- **산출**: `draft/Hangul-3_draft_son_dw_v1.md`, 레슨 폴더 인덱스 행, 보고, MEMORY 갱신

#### 2.3 Brian 호출 → Hangul-3 brian v1 검토·수정
- **입력**: dwight v1, dwight 보고, 지시서, 이해도(baseline, decisions, MEMORY), 최신 기준(대사_guide_v3, outline v2, 레슨 계획, Ji 최신 결정)
- **과정**: 예측 목록 작성 → Brian판 작성(수정 주석) → 두 v1 가이드 갱신 → 가이드 개선 안 → 셀프 검토 → 보고
- **산출**: `draft/Hangul-3_draft_opu_br_v1.md`, 예측 목록, 두 v1 가이드, 보고, 레슨 폴더 인덱스 행

---

## 3. 시스템 파일 수정 필요 항목 (사이클 정상화를 위해)

| # | 파일 | 수정 내용 | 이유 |
|---|------|-----------|------|
| 1 | `<../<../_archive/261223_스킬정리/dot_claude/hooks/ji_edit_guard.py>>` | 보호 대상에 `_ji_session_숫자.md` 패턴 추가(현재 `_ji_session_*_완성`만) | Hangul-2에서 `_ji_session_1.md`, `_ji_session_2.md` 이름으로 변경됨 (production_guide_v3 §5 12-17 반영) |
| 2 | `grilling/판정사례표_셈.py` | `same()` 문턱 0.95를 상수화, `shortcut` 주석 제거 후 Hangul-3 판정 뒤 재확인 태스크 생성 | 추정 문턱 명시화, 재확인 트리거 확보 |
| 3 | `brian_guide.md` B4 | "Brian판 그대로율을 Brian 목표 지표로 쓸지는 Ji 확인 전" → 결정 후 반영 | 지표 확정 필요 |
| 4 | `production_guide_v3.md` §5 | 파일명 표에 Codex 환경(`ast_br`, `sol_dw`, `gpt_chat`) 기재 완료 확인 | 이미 반영됨(12-17), 검증만 |
| 5 | [.codex/hooks.json](../../../.codex/hooks.json) | vault_logging.py, essence_check.py, ji_edit_guard.py 경로가 Codex에서도 작동하는지 확인 | 양환경 공유 훅 검증 |

**수정 기록 방식**: 각 수정 시 `수정기록/시스템파일수정_YYYYMMDD.md`에 파일·줄범위·수정전·수정후 기록 후 `수정기록/index.md`에 한 줄 추가

---

## 4. 검증 기준 (완료 조건)

| Phase | 완료 조건 | 확인 방법 |
|-------|-----------|-----------|
| 1.1 | B2 판정 안 파일에 운명 표·적중·가름 모두 있고, 셈 검증 통과 | 예측 목록 파일 끝 절 확인, 셈.py 자체 확인 로그 |
| 1.2 | Ji가 "Ji 확인 필요" 줄 승인 | conversation_log에 Ji 승인 기록 |
| 1.3 | 레슨지표표 Hangul-2 행 채워짐, 판정사례표 행 추가됨 | `grilling/레슨지표표.csv`, `grilling/판정사례표.csv` 행 수 |
| 1.4 | 협업 보고에 dwight 몫(지표·원리·행 ID·출처표 링크), v4 제안 행, 다음 안 모두 있음 | 협업 보고 파일 열람 |
| 1.5 | outline v2 생성·Ji 확인·레슨 계획 갱신 완료 | outline v2 파일, 레슨 계획 상태 칸 |
| 2.1 | Hangul-3 지시서 칸 2·7 모두 채워짐 | 지시서 파일 열람 |
| 2.2 | Hangul-3 dwight v1 생성·보고·인덱스·MEMORY 완료 | draft 폴더, 인덱스, MEMORY |
| 2.3 | Hangul-3 brian v1 생성·예측·수정·두 v1·보고 완료 | draft 폴더, revisions, instructions, feedback |

---

## 5. 위험 요소 및 대응

| 위험 | 영향 | 대응 |
|------|------|------|
| 출처표 S27/S45 오연결이 판정 안에 전파 | 운명 표 부정확 | B2 작성 전 오연결 수정된 출처표로 재실행하거나, 판정 안에서 해당 행 수동 보정 |
| 판정 규칙(문턱 0.95, 최소 표본 5) 미확정 | 가름 신뢰도 낮음 | shortcut 주석대로 Hangul-3 판정 뒤 재확인 태스크 생성, 일단 진행 |
| outline v2 Ji 확인 지연 | Hangul-3 지시서 칸 2 빈 채로 Dwight 호출 | outline v1로 시작하되 "outline v2 대기" 표시, v2 확인 뒤 dwight v2에서 반영 |
| Codex/Claude 양환경 훅 불일치 | 기록 마커 누락, ji_edit 보호 실패 | [.codex/hooks.json](../../../.codex/hooks.json)과 [.claude/settings.json](../../../.claude/settings.json) 훅 동일성 검증 선행 |

---

## 6. 다음 세션 핸드오프용 요약 (핸드오프 v3 확장)

```
1. conversation_log.md (2026-12-17 17:20~끝) - 최신 grilling Round 1, 빌드 결정, Codex 연결
2. 2_Consonants.md - Hangul-2 인덱스, 집계 범위(기존 Claude Code v1만)
3. 261217_Hangul-2_출처표.md - S27/S45 오연결, 판정 안 입력용
4. brian_guide.md §3 B2·B4·B3 - 다음 할 일 카드
5. 261217_Hangul-3_v1_dwight_01_대사_지시서.md - 칸 7이 협업 보고 dwight 몫 링크 필요
6. production_guide_v3 §3·§4·§5 - 수정 고리, 파일명 규칙
7. grilling/261215_Hangul-2_바퀴_grilling.md - Round 1~3 shared understanding
```

---

## 7. Auto 모드 하에서 수정 기록 관리

사용자 승인: "auto 모드 승인한다. 정상적으로 싸이클을 돌리기 위해 중간에 시스템 파일 수정해야 할 파일은 수정해놓고 수정기록해놓고 index로 표시해놓고 별도 폴더에 모아놔. 수정기록 파일은 정확히 어떤 파일의 몇번째 줄부터 몇번째까지 수정했는지 수정 전 기록과 수정 후 기록을 해놓기."

**수행 방식**:
1. 시스템 파일 수정 전: 대상 파일 Read → 수정 범위(줄 번호) 확정
2. 수정 실행: Edit 도구로 정확한 범위 수정
3. 즉시 기록: `수정기록/시스템파일수정_YYYYMMDD.md`에 다음 형식으로 추가
   ```
   ## YYYY-MM-DD HH:MM - {파일명}
   - 범위: {시작줄}~{끝줄}줄
   - 수정 전:
   ```
   {수정 전 내용}
   ```
   - 수정 후:
   ```
   {수정 후 내용}
   ```
   - 사유: {이유}
   ```
4. `수정기록/index.md`에 한 줄 추가: `YYYY-MM-DD HH:MM | {파일명} | {줄범위} | {한 줄 사유} | 수정기록/시스템파일수정_YYYYMMDD.md`

**대상 폴더**: `c:\vault\koreanwithji_vault\02_product\02_course_creation\production\수정기록\` (없으면 생성)

---

이 계획으로 Phase 1 → Phase 2 순서대로 진행하며, 각 단계 완료 시 검증 기준을 통과하면 다음 단계로 넘어간다. Ji가 중간에 방향을 바꾸거나 승인/거절하면 그 즉시 계획에 반영한다.