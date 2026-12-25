# Hangul-2 예측 목록 (Brian 검토 전)

생성: 2026-12-15, 메인 세션이 Brian agent 실패 후 직접 작성.

## dwight판 예측 (어디를 고칠지 미리 적음)

### 1. 혼합 언어 오류 (가장 심각)
- **문장 68**: `ㅋ, ㅌ, ㅎ은 기본 자음의 짝이고, 세 자음은 세 종류 중 하나입니다.` — 영어 대사에 한국어 문장이 섞여 있음. 반드시 영어로 교체 필요.

### 2. 구조적 문제
- **Summary 섹션 부재**: dwight판은 # Summary 헤더 없이 바로 끝남. outline 3-6 "맺음"이 제대로 구현되지 않음. session판은 # Summary 헤더와 맺음 문장이 있음.
- **마지막 인사 갑작스러움**: "I'll see you in the next one"만 있고 맺음 요약이 없음. 기준 편들(Hangul-1 FINAL 등)은 Summary가 있음.

### 3. 표현 문제
- **문장 2**: "That's 받침." — 너무 짧고 단조로움. "That's called 받침"이 더 자연스러움.
- **문장 38**: "Neither one." — 앞문장 "And it's not R or L"과 겹침. 둘을 합치거나 재구성.
- **문장 71-72**: "Most consonants are light. We put weight only where the sound actually changes." — 추상적이고 맥락 없이 통보. 구체적 자리로 연결 필요.
- **문장 73**: "Now, ㄴ sounds like D, and ㅁ sounds like B — at the beginning of a word." — "Now"로 갑자기 전환. 앞 자음 설명과 ㄴ/ㅁ 특이 케이스 사이 다리 필요.

### 4. 내용 누락
- **Tense consonants 쌍 나열 부재**: outline 3-5에서 "가 까 / 다 따 / 바 빠 / 사 싸 / 자 짜"를 소리로 들려준다고 했으나 dwight판은 나열 없음. session판은 다섯 쌍을 명시함.

### 5. session판과 비교
- dwight판은 기본 자음 14개를 빠르게 나열하나, 일부 자음(ㅋ, ㅌ)에 대한 설명이 session판보다 빈약함.
- session판은 더 자세한 denasalization 설명과 "Your ears aren't broken" 같은 안심 문장 포함.

## Brian 수정 예상 수

- 문장 수: dwight판 91문장 중 약 10~15문장 수정 예상 (11~16%)
- 주요 수정: 혼합 언어 오류 1건, 구조 추가(Summary) 1건, 표현 다듬기 5~8건, 내용 보강(tense pairs) 1건

## 판정 안 (운명 표)

| # | 자리 | Ji가 할 것 같은 것 | 몫 | 근거 확인 | 놓친 쪽 | 의도 | 간 곳 |
|---|---|---|---|---|---|---|---|
| 1 | ㅋㅌㅎ 덩어리 | 한국어 문장을 영어로 교체 | Agent 몫 | 대사는 영어, 예시는 한국어(대사_guide_v3 §1) | dwight | 다름 | V4-001 |
| 2 | Summary | # Summary 헤더 추가, 맺음 문장 보강 | Agent 몫 | 대사_guide_v3 §5-3(레슨 끝 Summary는 둔다) | dwight | 다름 | V4-001 |
| 3 | 문장 2 | "That's 받침" → "That's called 받침" | Agent 몫 | 원어민 귀에 걸림(§5-5) | dwight | 맞음·표현 | V4-005 |
| 4 | 문장 38 | "Neither one." 삭제 또는 병합 | Agent 몫 | 앞문장과 중복(§1-1 3) | dwight | 맞음·표현 | V4-001 |
| 5 | 문장 71-72 | 추상적 연결을 구체적 자리로 | Agent 몫 | §1 맥락 층 1(왜 지금) | dwight | 다름 | V4-001 |
| 6 | 문장 73 | "Now" 전환을 다리로 연결 | Agent 몫 | §1 맥락 층 2(앞뒤 관계) | dwight | 다름 | V4-001 |
| 7 | Tense pairs | 가 까/다 따/바 빠/사 싸/자 짜 나열 추가 | Agent 몫 | outline 3-5 Ji의 선택 | dwight | 다름 | V4-001 |
| 8 | ㄹ 받침 flap | "light flap" 설명을 더 자연스럽게 | Agent 몫 | §5-5 원어민 영어 | dwight | 맞음·표현 | V4-005 |

## 렌즈(4MAT·CLEAR) 점검 예측

| 덩어리 | Why | Link | Abstraction | 빔/덧댐 |
|---|---|---|---|---|
| Intro | ✅ 약속 받아 시작 | ✅ 지난 레슨 | ⚠️ 19개 명시 | - |
| 틀(3-2) | ⚠️ 왜 받침까지 | ✅ Hangul-1 받침 | ✅ ㅏ+받침 | 빔: 받침 이유 |
| 기본 자음 14개 | ✅ 그림 연상 | ✅ 영어 단어 | ⚠️ 각 자음 | - |
| ㄴ/ㅁ 설명 | ✅ 흔한 질문 | ✅ 네/데 | ✅ denasalization | - |
| Tense consonants | ⚠️ 왜 쌍자음 | ⚠️ 기본 자음 짝 | ✅ 5개 목록 | 빔: 쌍자음 이유 |
| Summary | - | - | ⚠️ 요약 | 빔: 맺음 부재 |

빔 예상: 3건 (받침 이유, 쌍자음 이유, 맺음 부재)
덧댐 예상: 없음