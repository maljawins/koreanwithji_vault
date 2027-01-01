---
입력:
  - "[Hangul-4_draft_v1_dwight_01.md](../draft/Hangul-4_draft_v1_dwight_01.md)"
  - "[Hangul-4_draft_v2_brian_01.md (2026-12-20 메인 세션이 판정 안을 쓰며 머리에 더함. 셈 도구가 입력 링크를 확인한다)](../draft/Hangul-4_draft_v2_brian_01.md)"
---
# Hangul-4 B1 예측 목록

- 레슨: Hangul-4 Consonant types & Batchim (KWJ-L0007)
- 날짜: 2026-12-18
- 대상: v1_dwight_01 ([02_product/02_course_creation/production/02_Hangul/4_Consonant_types_Batchim/draft/Hangul-4_draft_v1_dwight_01.md](../draft/Hangul-4_draft_v1_dwight_01.md))
- 기준: 대사_guide_v3 §0~§6, Ji 목소리 프로필, 실례집 §11-4, v4 재료(V4-006~011 시험 중), outline v1, 레슨 계획 Hangul-4 항목, 기준 네 편, Hangul-1~3 FINAL
- 작성: Brian (2026-12-18)
- 셈 규칙: [판정사례표_셈.py](../../../../instructions/05_self-improve/261224_brian-memory_before_audit/grilling/판정사례표_셈.py) `sentences()`, 운명 표 A~F, 적중 = 맞음 + 0.5×부분, 빗나간 방향: Brian이 Ji보다 무르게 매긴 쪽(R48)

---

## 고칠 곳 예측 (B1-NN)

### B1-01: Part 3, ㄱ 그룹 예시 오류
- **자리**: Part 3 "받침의 7개 대표음", 99행
- **전**: `ㄱ, ㅋ, and ㄲ are all pronounced as ㄱ when they're in the batchim position. So 앚, 앛, 앝 — they all sound like 앋.`
- **예측(후)**: `ㄱ, ㅋ, and ㄲ are all pronounced as ㄱ when they're in the batchim position. So 악, 앜, 앆 — they all sound like 악.`
- **기준**: outline 3-4, 표준 발음법 제9항(악/앜/앆 = 악), 대사_guide_v3 §1-1 1(학생이 글자 그대로 믿어도 맞아야 함), 실례집 §11-4 설명 잣대(예 먼저→규칙→이름)
- **원인**: dwight가 ㄱ 그룹 예시로 ㄷ 그룹 글자(앚=ㅈ, 앛=ㅊ, 앝=ㅌ)를 잘못 배치함. 실행(받은 기준에 있는데 못 지킴)
- **확신**: 높음
- **출처**: outline 3-4 Ji의 선택 "세 묶음(ㄱ 그룹, ㄷ 그룹, ㅂ 그룹)을 예와 함께 보인다: 악/앜/앆, 앋/앗/았/앚/앛/앝, 앞/압"
- **Ji가 받을까**: **예** — 사실 오류라 Ji가 반드시 고칠 것

### B1-02: Part 3, ㄷ 그룹 규칙·예시 누락
- **자리**: Part 3, B1-01 직후(현 100~101행 사이)
- **전**: (누락) → 바로 `And ㅂ and ㅍ are both pronounced as ㅂ.`로 넘어감
- **예측(후)**: `And ㄷ, ㅌ, ㅅ, ㅆ, ㅈ, and ㅊ are all pronounced as ㄷ. So 앋, 앗, 았, 앚, 앛, 앝 — they all sound like 앋.`
- **기준**: outline 3-4, 표준 발음법 제9항(ㄷ ㅌ ㅅ ㅆ ㅈ ㅊ → ㄷ), 대사_guide_v3 §1-1 3(아무것도 주지 않는 문장은 쓰지 않음 — 누락 자체가 학생에게 정보를 안 줌)
- **원인**: 기준 빈 곳(지금 기준으로도 판단이 바로 서지 않음 — outline에 명시돼 있는데 대사에 안 들어감)
- **확신**: 높음
- **출처**: outline 3-4 "ㄷ ㅌ ㅅ ㅆ ㅈ ㅊ → ㄷ (앋, 앗, 았, 앚, 앛, 앝 = 앋)"
- **Ji가 받을까**: **예** — outline에 명시된 핵심 규칙이 통째로 빠짐

### B1-03: Part 3, ㅂ 그룹 예시 중 "앞" 표기
- **자리**: Part 3, 현 101행
- **전**: `And ㅂ and ㅍ are both pronounced as ㅂ. So 압 and 앞 both sound like 압.`
- **예측(후)**: `And ㅂ and ㅍ are both pronounced as ㅂ. So 압 and 앞 — both sound like 압.`
- **기준**: 대사_guide_v3 §1-1 1(글자 그대로 믿어도 맞아야 함 — "앞 both sound like 압"은 앞이 압과 같다는 뜻이 안 통함), real-time 예시 정확성
- **원인**: 실행(영어 문장 구조가 한국어 예시와 안 맞음)
- **확신**: 중간
- **Ji가 받을까**: **예** — 어색한 문장 구조

### B1-04: Part 4, 악기/닫다 설명에서 sound change rule과 구분 불명확
- **자리**: Part 4, 127~135행(다섯 실단어 연습)
- **전**: `악 + 기 = 아끼`, `닫 + 다 = 다따`, `압 + 박 = 아빡`, `첫 + 사랑 = 처싸랑`, `낮 + 잠 = 나짬`을 쌍자음 발음 핵심으로만 제시하고, 이것이 다음 레슨의 consonant assimilation임을 명시하지 않음
- **예측(후)**: 각 실단어 뒤에 `<!-- 이 현상은 다음 레슨에서 consonant assimilation(자음동화)으로 다룹니다. 여기서는 받침 긴장을 유지해 쌍자음을 발음하는 요령으로만 보여 줍니다. -->` 주석 추가. 또는 대사 본문에 "이것은 다음 레슨에서 consonant assimilation이라고 부릅니다" 문장 추가.
- **기준**: 레슨 계획 Hangul-4 레슨 사이 "받침 뒤 된소리(악기 → 아끼)는 여기서 쌍자음 발음 요령으로 미리 보이고, Hangul-5가 이것을 consonant assimilation이라고 부르며 이어받는다", 대사_guide_v3 §1 층 2(앞뒤 관계), outline 3-5 "Hangul-5가 이것을 consonant assimilation이라고 부르며 이어받는다"
- **원인**: 기준 빈 곳(어디까지 이 레슨이고 어디부터 다음 레슨인지 대사에서 선을 긋지 않음)
- **확신**: 높음
- **Ji가 받을까**: **예** — 레슨 계획에 명시된 범위 구분이 대사에 없음

### B1-05: Part 6 읽기 연습, [강] — ㅋ batchim 오류
- **자리**: Part 6, 173~174행
- **전**: `[강] — ㅋ batchim. Sounds like 강.`
- **예측(후)**: `[강] — ㅇ batchim. The "ng" sound, like in "song." 강.`
- **기준**: 한글 음절 구조(강 = ㄱ+ㅏ+ㅇ, 받침은 ㅇ), 대사_guide_v3 §1-1 1(글자 그대로 믿어도 맞아야 함), Hangul-2 FINAL ㅇ 받침 ng 소리
- **원인**: 실행(받침 분류를 글자 첫소리 ㅋ으로 착각함)
- **확신**: 높음
- **Ji가 받을까**: **예** — 명백한 사실 오류

### B1-06: Part 6 읽기 연습, [삭] — ㅅ batchim 오류
- **자리**: Part 6, 177~178행
- **전**: `[삭] — ㅅ batchim. Sounds like ㄷ. Sounds like 삭.`
- **예측(후)**: `[삭] — ㄱ batchim. Sounds like 삭.` (받침은 ㄱ, ㅅ 받침 단어 아님)
- **기준**: 한글 음절 구조(삭 = ㅅ+ㅏ+ㄱ, 받침은 ㄱ), 대사_guide_v3 §1-1 1
- **원인**: 실행(글자 구성을 보지 않고 첫소리 ㅅ으로 착각함)
- **확신**: 높음
- **Ji가 받을까**: **예** — 명백한 사실 오류

### B1-07: Part 6 읽기 연습, "Sounds like 각" 류 무정보 문장
- **자리**: Part 6, 169, 173, 183, 185, 187, 189, 191, 193, 195, 197행 등
- **전**: `[각] — ㄱ batchim. Sounds like 각.`, `[강] — ㅋ batchim. Sounds like 강.`, `[읽] — ㄺ compound batchim. Second letter ㄱ is dominant. Sounds like 익.`, `[삶] — ㄻ compound batchim. Second letter ㅁ is dominant. Sounds like 삼.`, `[값] — ㅄ compound batchim. First letter ㅂ is dominant. Sounds like 갑.`, `[압] — ㅂ batchim. Sounds like 압.`, `[앞] — ㅍ batchim. Sounds like ㅂ. Sounds like 압.`, `[알] — ㄹ batchim. Keeps its own sound. 알.`, `[암] — ㅁ batchim. Keeps its own sound. 암.`, `[앙] — ㅇ batchim. The "ng" sound, like in "song." 앙.`
- **예측(후)**: 각 문장에서 "Sounds like X" 또는 "Keeps its own sound. X." 중복 제거. 예: `[각] — ㄱ batchim. Unreleased. Just 각.` / `[알] — ㄹ batchim. Self-explanatory. 알.` / `[압] — ㅂ batchim. Unreleased. Just 압.` / `[앞] — ㅍ batchim. Sounds like ㅂ. 압.` 식으로 새 정보(7소리 규칙 적용 결과, unreleased, dominant letter 결과)만 남김.
- **기준**: 대사_guide_v3 §1-1 3(아무것도 주지 않는 문장은 쓰지 않음 — "Sounds like 각"은 글자 자체를 읽는 것과 같음), 실례집 §11-4 설명 잣대(예 먼저→규칙→이름, 중복 설명 피함)
- **원인**: 실행(템플릿처럼 같은 패턴 반복하며 새 정보 안 줌)
- **확신**: 중간
- **Ji가 받을까**: **부분** — Ji가 "읽기 연습은 간결하게"를 원하면 받음, 템플릿 유지를 원하면 안 받을 수 있음

### B1-08: Part 6 읽기 연습, [옷] unreleased 표기
- **자리**: Part 6, 179~180행
- **전**: `[옷] — ㅅ batchim. Sounds like ㄷ. Unreleased. Just 옷.`
- **예측(후)**: `[옷] — ㅅ batchim (sounds like ㄷ). Unreleased. Just 옷.`
- **기준**: 대사_guide_v3 §1-1 1(글자 그대로 — "ㅅ batchim"이라 쓰고 "sounds like ㄷ"이라 하면 모순), 7소리 규칙 일관성
- **원인**: 실행(분류 표기와 소리 설명 충돌)
- **확신**: 중간
- **Ji가 받을까**: **예** — 모순된 표기

### B1-09: Intro, "sound change rule" 용어와 Part 4 예시 충돌 해소
- **자리**: Intro, 27행
- **전**: `But two things we won't cover here: any sound change that happens when a syllable is followed by another syllable, and how ㅎ works as an aspirator. Those belong to the next lesson.`
- **예측(후)**: `But two things we won't cover here: the full sound change rules that happen when a syllable is followed by another syllable — consonant assimilation, nasalization, and more — and how ㅎ works as an aspirator. Those belong to the next lesson. Here, we only preview how batchim tension creates double consonants (like 악기 → 아끼) as a pronunciation technique.`
- **기준**: 레슨 계획 Hangul-4 레슨 사이 "받침 뒤 된소리(악기 → 아끼)는 여기서 쌍자음 발음 요령으로 미리 보이고, Hangul-5가 이것을 consonant assimilation이라고 부르며 이어받는다", 대사_guide_v3 §1 층 2(앞뒤 관계 — Intro가 "sound change 안 다룬다" 하고 Part 4가 sound change 예시를 보이면 충돌)
- **원인**: 기준 빈 곳(범위 구분을 대사에서 명시 안 함)
- **확신**: 높음
- **Ji가 받을까**: **예** — 레슨 계획에 명시된 구분이 대사에 반영돼야 함

### B1-10: Part 3, "This only applies when..." 문장 V4-010 안내로 남김 확인
- **자리**: Part 3, 103~104행
- **현 상태**: `This only applies when there is no syllable after the batchim. When another syllable follows, the sound changes — but that is the next lesson, sound change rule.`
- **판단**: 이 문장은 V4-010(학생이 기다릴 이유가 있는 안내) 범위에 들어 감. "범위 설정(필수 정보)"로 B1-09에서 보완하되 이 문장은 둠.
- **기준**: V4-010 시험 중, 대사_guide_v3 §5-2(안내는 정말 필요한 것만)
- **확신**: 높음
- **Ji가 받을까**: **예** — 필수 범위 안내

### B1-11: Part 5 겹받침, "읍 sounds like 읍 — ㄿ is only in one word, 읊" 표기
- **자리**: Part 5, 157~158행
- **전**: `읍 sounds like 읍 — ㄿ is only in one word, 읊.`
- **예측(후)**: `읍 — ㄿ compound batchim. Second letter ㅂ is dominant. Sounds like 읍. ㄿ appears in only one common word, 읊.`
- **기준**: outline 3-6 "ㄿ(읊→읍)", 표준 발음법 제11항(ㄿ은 둘째 글자 ㅂ이 dominant), 대사_guide_v3 §1-1 1(글자 그대로 — "읍 sounds like 읍"은 동어반복)
- **원인**: 실행(동어반복, dominant letter 규칙 설명 누락)
- **확신**: 중간
- **Ji가 받을까**: **예** — 규칙 설명이 빠지고 동어반복만 남음

### B1-12: Part 5 겹받침, 닭 예외 표기
- **자리**: Part 5, 159행
- **전**: `And 닭 — the ㄹ sound is completely silent. 닭 sounds like 닥.`
- **예측(후)**: `And 닭 — an exception. The ㄹ is completely silent. 닭 sounds like 닥.`
- **기준**: outline 3-6 "닭(Chicken) 예외: ㄹ 소리가 완전히 묵음", 대사_guide_v3 §1-1 2(헷갈릴 지점은 그 자리에서 다룸 — "exception" 명시)
- **원인**: 실행(예외임을 명시 안 함)
- **확신**: 중간
- **Ji가 받을까**: **예** — 예외 표시가 outline에 명시됨

### B1-13: Part 6 읽기 연습, [닭] compound batchim exception 표기
- **자리**: Part 6, 175~176행
- **전**: `[닭] — Compound batchim exception. The ㄹ is silent. Sounds like 닥.`
- **예측(후)**: `[닭] — Compound batchim exception. The ㄹ is silent. Sounds like 닥.` (이미 적절함, 변경 없음)
- **기준**: outline 3-6, 실례집 §11-4 헷갈림 답 잣대
- **확신**: 높음
- **Ji가 받을까**: **예(변경 없음)** — 이미 맞음

### B1-14: Part 6 읽기 연습, [읊] 누락 확인
- **자리**: Part 6 (읊 단어 없음)
- **전**: (읊 없음)
- **예측(후)**: 20개 단어에 읊 추가 안 함(outline이 "20개쯤"이라 하고 읊은 ㄿ 한 단어만 써서 빈도 낮음). 대신 Part 5에서 ㄿ 설명으로 충분.
- **기준**: outline 3-7 "20개쯤", outline 3-6 "ㄿ은 읊(읍) 한 단어만"
- **확신**: 중간
- **Ji가 받을까**: **예(변경 없음)** — outline에 구체 단어 목록 없음, Agent 몫

### B1-15: Part 2, "Strong and Aspirated are the same thing here" 문장
- **자리**: Part 2, 49~50행
- **전**: `Strong and Aspirated are the same thing here — just two names for consonants with a puff of air.`
- **예측(후)**: `Strong and Aspirated are the same thing here — two names for consonants with a puff of air.`
- **기준**: humanizer §8(대시 제거), 대사_guide_v3 §5-1(서술로 풀 수 있으면 서술로)
- **원인**: 실행(em dash 사용 — humanizer 금지)
- **확신**: 중간
- **Ji가 받을까**: **예** — 대시 제거는 기계적 수정

---

## 두고 본 곳 (고치지 않음, Ji가 고치면 빗나감)

### D1: Part 1, "Think 'Smooth' / Think 'Sound'" 반복 구조
- **자리**: Part 2, 65~73행
- **이유**: Ji_draft와 Go Billy에서 온 검증된 비유 패턴. 실례집 §11-4 Calibrate 잣대(영어 경험에 한국어 원리 잇기)와 부합. V4-001(다른 자리가 이미 하는 일) 해당 안 됨 — 새 정보(원리)를 줌.
- **출처**: dwight 보고 4항 "Think smooth/Sound", outline 3-3 Ji의 선택

### D2: Part 4, "THIS is the key" 대문자 강조
- **자리**: Part 4, 123행
- **이유**: Ji_draft 원문 "notice a tension formed in your mouth... THIS is the key"를 정확히 살림(outline 3-5 Ji의 선택). 실례집 §11-4 헷갈림 답 잣대(의문이 드는 자리에서 바로 답 — "이게 핵심이야"로 강조). humanizer §2(드라마틱 조각) 해당 안 됨 — Ji 말투 특징.

### D3: Part 7 맺음, "As for..." + "now that you know..." 패턴
- **자리**: Part 7, 217~218행
- **이유**: 대사_guide_v3 §5-3, 프로필 §7·§8, Hangul-1~3 FINAL 검증된 패턴. V4-002(약속 닫기) 준수.

---

## 렌즈(V4-007) 검증: 빔/덧댐

| 고침 | 렌즈 걸림 | 구분 | 비고 |
|---|---|---|---|
| B1-01 | 예(What/Abstraction) | **빔** | ㄱ 그룹 예시가 없어 학생이 무엇인지 모름 |
| B1-02 | 예(What/Abstraction) | **빔** | ㄷ 그룹 규칙·예시 통째로 누락 |
| B1-03 | 아니오 | — | 표현만 다듬음 |
| B1-04 | 예(Link/What if) | **빔** | 다음 레슨 연결(What if) 비어 있음 |
| B1-05 | 예(What) | **빔** | 잘못된 정보로 학생이 왜곡된 지식 얻음 |
| B1-06 | 예(What) | **빔** | 잘못된 정보 |
| B1-07 | 예(Abstraction) | **덧댐(내용 중복)** | 템플릿 반복으로 설명 기능 채우려 함 |
| B1-08 | 예(What) | **빔** | 모순된 분류 |
| B1-09 | 예(Link/What if) | **빔** | 범위 구분 비어 있음 |
| B1-10 | 아니오(V4-010 안내) | — | 필수 안내로 남김 |
| B1-11 | 예(What/Abstraction) | **빔** | 동어반복으로 규칙 설명 누락 |
| B1-12 | 예(What) | **빔** | 예외 표시 누락 |
| B1-15 | 아니오 | — | 대시 제거만 |

**빔 개수: 8건(Agent 몫)** → V4-007 올림 조건(한 레슨 빔 2건 이상) 충족. 보고에 별도 4MAT·CLEAR 스킬 재검토 제안 예정.

---

## 최고 예 옮김 검증 (ji-script-writing §5-3)

dwight 판에서 실례집 §11-4 최고 예의 낱말/문장 틀을 옮긴 자리 없음. (Hangul-2 V1-01에서 H1 맺음 문구 옮긴 사례 있었으나 Hangul-4엔 해당 없음)

---

## 예측 요약

- **고칠 곳 예측**: 15건 (B1-01~15)
- **이 중 사실 오류/누락(높은 확신)**: 9건 (B1-01, 02, 04, 05, 06, 08, 09, 11, 12)
- **표현 다듬기(중간 확신)**: 4건 (B1-03, 07, 10, 15)
- **변경 없음(확인용)**: 2건 (B1-13, 14)
- **빔(V4-007)**: 8건 → 보고에 별도 스킬 재검토 제안
- **최고 예 옮김**: 0건

다음: Brian 수정본([02_product/02_course_creation/production/02_Hangul/4_Consonant_types_Batchim/draft/Hangul-4_draft_v2_brian_01.md](../draft/Hangul-4_draft_v2_brian_01.md)) 생성.

---

## 메인 최종 대조 후 추가 수정 (같은 v1 안)

### B1-16: Part 1, Aspirated에 ㅎ 누락
- **전**: `four Aspirated consonants: ㅋ, ㅌ, ㅍ, and ㅊ` (전체 18개)
- **후**: `five Aspirated consonants: ㅋ, ㅌ, ㅍ, ㅊ, and ㅎ` (전체 19개) + "This classification is about ㅎ's own sound. Its effect on a neighboring consonant is a separate sound-change rule for the next lesson."
- **기준**: raw Ji_draft 30~34행(ㅋ ㅌ ㅍ ㅊ ㅎ 5개), 레슨 계획 코스 개요(자음 19개), 대사_guide_v3 §1-1 1
- **원인**: 실행(받은 기준에 있는데 못 지킴)
- **확신**: 높음
- **Ji가 받을까**: **예**

### B1-17: Part 5, ㄿ dominant letter 오류
- **전**: `Second letter ㅂ is dominant. Sounds like 읍.`
- **후**: `In 읊, the only common word with ㄿ, the second letter ㅍ is dominant. And since ㅍ is pronounced as ㅂ in batchim, 읊 sounds like 읍.`
- **기준**: 표준 발음법 제11항(ㄿ = ㄹ+ㅍ, ㄹ 탈락, ㅍ → ㅂ), raw Miss Vicky 겹받침
- **원인**: 실행(ㅂ은 소리 결과이고 dominant letter는 ㅍ)
- **확신**: 높음
- **Ji가 받을까**: **예**

### B1-18: Part 3, "When another syllable follows, the sound changes" 과잉 단언
- **전**: `This only applies when there is no syllable after the batchim. When another syllable follows, the sound changes — but that is the next lesson, sound change rule.`
- **후**: `These seven sounds are the starting point for reading a syllable on its own. When another syllable follows, the sound can change, and the rules for those changes are the next lesson.`
- **기준**: 대사_guide_v3 §1-1 1(글자 그대로 믿어도 맞아야 함), 레슨 계획 Hangul-4 레슨 사이(쌍자음 발음 요령으로 미리 보임)
- **원인**: 기준 빈 곳(과잉 단언, Part 4와 충돌)
- **확신**: 높음
- **Ji가 받을까**: **예**

### B1-19: Part 6, 읽기 연습을 실제 단어 22개로 재구성
- **전**: [각], [삭], [압], [읽], [아끼] 등 독립 단어가 아니거나 어간만 있는 항목 포함
- **후**: raw Miss Vicky와 Ji_draft에 나온 실제 단어로 22개 재구성: 책, 부엌, 밖, 옷, 낮, 꽃, 앞, 밥, 물, 선물, 잼, 강, 한국, 닭, 삶, 값, 살/쌀, 악기, 닫다, 압박, 첫사랑, 낮잠
- **기준**: outline 3-7 "실제 단어 20개쯤", raw Miss Vicky Part#1 23~59행, 표준 발음법 제8~11항
- **원인**: 실행(실제 단어가 아닌 항목 포함)
- **확신**: 높음
- **Ji가 받을까**: **예**

### B1-20: Part 5, 닭을 예외가 아닌 ㄺ 규칙 예로 처리
- **전**: `And 닭 — an exception. The ㄹ is completely silent.`
- **후**: `Second letter dominant group: 닭 sounds like 닥. 읽 sounds like 익. 삶 sounds like 삼.` (닭을 second dominant 그룹 안에 포함)
- **기준**: 표준 발음법 제11항(ㄺ = ㄹ+ㄱ, ㄹ 탈락, ㄱ dominant), raw Miss Vicky 겹받침 27~35행
- **원인**: outline 3-6이 '닭 예외'라고 잘못 적은 충돌. 대사에서는 규칙 예로 처리하고, 보고에 outline 수정 안을 올림
- **확신**: 높음
- **Ji가 받을까**: **예** — outline 3-6 '닭 예외' 문구가 dominant 규칙과 충돌하므로 새 outline 판에서 수정할 안으로 올림

### B1-21: Part 2, ㅣ 중복 제거
- **전**: `When ㅅ meets ㅣ or a vowel with a y sound — ㅑ, ㅕ, ㅛ, ㅠ, ㅣ`
- **후**: `When ㅅ meets ㅣ or a vowel with a y sound — ㅑ, ㅕ, ㅛ, ㅠ`
- **기준**: 대사_guide_v3 §1-1 1(중복 제거), outline 3-3(ㅣ와 y 소리 모음)
- **확신**: 높음
- **Ji가 받을까**: **예**

---

## 최종 단어 수 (같은 방식으로 다시 셈)

| 항목 | 단어 수 | 방식 |
|---|---|---|
| v1_dwight_01 | **1,542단어** | HTML 주석·제목·화면 메모·독립 마크업 줄 제외, 공백 기준 |
| v2_brian_01(최종) | **1,699단어** | 같은 방식 |

- **계산 방식**: `re.sub(r'<!--.*?-->','',text,flags=re.S)`로 HTML 주석 제거 → `#`, `>`, `---`로 시작하는 줄 제외 → 나머지 본문을 `split()`으로 공백 기준 셈.
- **150wpm 기준**: dwight 약 10.3분, Brian 약 11.3분.
- **em dash**: Brian 최종 50개(독립 마크업 제외 본문 기준). humanizer는 대시를 완전히 없애라고 하지만, Ji가 쓴 원문과 한국어 예시 표기(예: `[각] — ㄱ batchim`)에서 쓰이는 구분자로 남겼다.

---

## 최종 수정 요약

- **총 수정**: B1-01~21 (21곳, B1-13은 B1-20으로 대체, B1-14는 B1-19로 대체)
- **사실 오류/누락**: B1-01, 02, 04, 05, 06, 08, 09, 11, 16, 17, 18, 19, 20, 21 (14건)
- **표현 다듬기**: B1-03, 07, 15 (3건)
- **범위/규칙 명시**: B1-04, 09, 18, 20 (4건)
- **V4-007 빔**: 8건 → 별도 4MAT·CLEAR 스킬 재검토 제안(보고 §12-1)
- **outline 수정 필요**: 3-6 '닭 예외' 문구가 dominant 규칙과 충돌(보고 §7-3)

---

## 판정 안 (B2, 2026-12-20, Ji 확인 전)

쓴 이: 메인 세션이 Brian의 B2 카드(`brian_guide` §3 B2)대로 씀(Ji 2026-12-20 "셀프피드백", Brian 호출 대신). 입력: [출처표](261220_Hangul-4_출처표.md), [FINAL](../draft/Hangul-4_draft_FINAL.md), 위 예측 목록, [v4 재료](../../../../instructions/05_self-improve/재료/대사_guide_v4_재료.md) 시험 중 행, [대사_guide_v3 §0](<../../../../../../_archive/270102_파일체계_재구성/대사_guide_v3.md#0. 완료 기준>).

### Ji 확인 필요

**수정 21건 가운데 맞음 6, 부분 5, 셈 밖 7, 대체됨 3으로 제안한다.** 셈 밖 7건은 Ji가 그 자리째 지운 결정(F)이다. Ji가 아래 다섯 결정을 정말 새 결정으로 보면 F, 기존 근거로 알 수 있었다고 보면 Agent 몫으로 세어 판정이 바뀐다.

1. **F로 잡은 다섯 결정(70문장).** F-1 Intro 도입 다시 씀(화창하다, 발받침, 미룬 약속, 9문장), F-2 Strong = Aspirated 삭제(1), F-3 ㅇ·ㅡ placeholder 연결 삭제(6), F-4 Dad vs 닫과 unreleased 깊이 삭제(7), F-5 읽기 연습 삭제(47). 앞 넷은 outline v1(Ji 확인 2026-12-18)과 레슨 계획에 있던 것을 Ji가 대사에서 지웠다. 근거로 알 수 없던 Ji의 방향 결정이라 F로 잡았다. 다만 F-3은 방향이 V4-008("ㅇ placeholder와 ㅡ placeholder를 앞 레슨과 명시적으로 연결")과 반대다. Ji가 이 레슨에서만 뺐는지, V4-008 자체를 바꾸는지가 걸려 있다. F-4도 레슨 계획이 "여기서 깊이 다룸"이라 적은 것을 Ji가 뒤집었다.
2. **Brian이 못 잡은 사실 오류 1건.** S108 dwight "ㄽ is only used in old Korean"은 사실이 과했다. 메인 세션 v4_ji_edit_01이 "almost never used today"로 고쳤고 Ji가 유지했다(outline 수정기록 3-6). Brian은 안 고쳤다(B로 셈).
3. **Brian이 맞게 짚은 outline 충돌.** B1-20(닭을 "예외"가 아닌 ㄺ 규칙 예로)은 outline 3-6의 "닭 예외"가 표준 발음법과 부딪힌다는 보고였다. Ji는 닭 줄을 통째로 지웠다(v5_ji_02). 방향은 같지만 Brian의 안(닭을 규칙 예로 둠)이 FINAL에 없어 부분으로 본다.
4. **사슬 입력 줄.** v3_ji_01~v7_ji_03 머리의 `입력:`과 `쓴 이:`가 옛 판 그대로라 출처표.py가 멈췄다. 원본은 고치지 않고 사본으로 돌렸다(출처표 0절 주의). 이 판정 안의 S 번호와 운명 후보는 그 출처표 기준이다.
5. **빔 8건 시험(V4-007).** 예측 목록은 빔 8건이라 했는데 FINAL에서 그 가운데 B1-01·02·11·16·17·21(사실을 채운 6건)은 살아남았고 B1-04(다음 레슨과의 선 긋기)는 Ji가 Intro로 옮겼다. "빔"으로 센 자리 중 사실 채움은 맞았고 설명을 보탠 자리는 Ji가 다른 곳에 둔다.

**가름.** [판정사례표](../../../../instructions/05_self-improve/261224_brian-memory_before_audit/grilling/판정사례표.csv)의 기존 "Brian 예측"은 의도 읽기와 문서로 옮기기뿐이고 Hangul-3 판정 안도 아직 Ji 확인 전이라 CSV에 없다. 이번 수정 판정을 범주별로 보면 사실과 뜻 n=7(맞음 5, 부분 2, 85.7%), 영어 다듬기 n=2, 레슨 구성 n=1, 안내 n=1이다. [Brian 가이드 §3](<../../../../../../.claude/agent-memory/brian/brian_guide.md#3. 작업 카드>) B2의 90% 이상과 표본 5 이상을 모두 채우는 범주가 없다. **맞음 예상 0건, 전 범주 Ji 확인 필요.** shortcut: 최소 표본 5는 추정, Hangul-3 판정 뒤 다시 본다.

### 수정별 적중

[결정 기록](../../../../instructions/05_self-improve/decisions.md) D-261212-5대로 Brian이 한 수정을 FINAL 기준으로 판정한다. B1-12·13·14는 Brian이 같은 판 안에서 B1-20·19로 바꿨다(대체됨, 세지 않음).

| 번호 | 범주 | 판정 안 | S와 FINAL 근거 |
|---|---|---|---|
| B1-01 | 사실과 뜻 | 맞음 | S70~71. ㄱ 그룹 예를 악·앜·앆으로. FINAL "these three all sound like 악"과 화면 |
| B1-02 | 사실과 뜻 | 맞음 | S71. ㄷ 그룹 규칙과 여섯 글자 추가. FINAL "these six all sound like 앋" |
| B1-03 | 영어 다듬기 | 부분 | S73. 대시 문장 구조를 고침. FINAL은 "these two both sound like 압"으로 다시 씀 |
| B1-04 | 레슨 구성 | 부분 | S94~103. 4부에 다음 레슨(consonant assimilation)과의 선을 긋는 말을 더하려 함. FINAL은 4부에 없고 Intro가 "multiple syllables ... next lesson"으로 선을 긋는다 |
| B1-05 | 사실과 뜻 | 셈 밖(F-5) | 읽기 연습 [강] 오류. 섹션을 Ji가 지움 |
| B1-06 | 사실과 뜻 | 셈 밖(F-5) | [삭] 오류. 같은 이유 |
| B1-07 | 영어 다듬기 | 셈 밖(F-5) | "Sounds like X" 중복. 같은 이유 |
| B1-08 | 사실과 뜻 | 셈 밖(F-5) | [옷] 표기 모순. 같은 이유 |
| B1-09 | 레슨 구성 | 셈 밖(F-1) | Intro 범위 문장. Intro를 Ji가 다시 씀 |
| B1-10 | 안내 | 부분 | S74~75. Brian은 "This only applies ..." 문장을 필수 범위 안내로 남기자고 예측했다. FINAL은 문장을 지우고 조건만 3부 끝에 남김, "다음 레슨" 약속은 Intro로 감 |
| B1-11 | 사실과 뜻 | 맞음 | S122. 동어반복 대신 dominant letter로 설명. FINAL은 둘째 글자 묶음에 읊을 넣음 |
| B1-12 | | 대체됨 | B1-20으로 |
| B1-13 | | 대체됨 | B1-20으로 |
| B1-14 | | 대체됨 | B1-19로 |
| B1-15 | 영어 다듬기 | 셈 밖(F-2) | Strong and Aspirated 문장의 대시 제거. 문장을 Ji가 지움 |
| B1-16 | 사실과 뜻 | 맞음 | S21. ㅎ을 aspirated에 넣어 19개. FINAL 다섯(히읗 포함)과 "all nineteen consonants" |
| B1-17 | 사실과 뜻 | 맞음 | S122. ㄿ의 dominant letter는 ㅍ. FINAL은 리을피읖을 둘째 글자 dominant 묶음에 넣음 |
| B1-18 | 사실과 뜻 | 부분 | S74. 과잉 단언 "the sound changes"를 약하게. FINAL은 단언 자체를 지우고 조건만 남김 |
| B1-19 | 사실과 뜻 | 셈 밖(F-5) | 읽기 연습 22단어 재구성. 섹션을 Ji가 지움 |
| B1-20 | 사실과 뜻 | 부분 | S123~124. 닭을 규칙 예로. FINAL은 닭 줄을 지웠다. outline 충돌 보고는 맞았다 |
| B1-21 | 영어 다듬기 | 맞음 | S58. ㅣ 중복 제거. FINAL "ㅣ or vowels that have two strokes" |

맞음 6(01, 02, 11, 16, 17, 21), 부분 5(03, 04, 10, 18, 20), 셈 밖 7(05, 06, 07, 08, 09, 15, 19), 대체됨 3(12, 13, 14). 합 21. 적중 = 맞음 + 0.5 × 부분 = 8.5 / 11 = 77.3%.

### 문장 운명 표

[출처표 §0](<261220_Hangul-4_출처표.md#0. 머리>)의 아홉 판과 §3의 S 번호를 썼다. dwight 176문장, FINAL 77문장. **A 3, B 95, C 1, D 0, E 7, F 70**으로 합계 176이다.

- B는 두 초안이 그대로 둔 문장을 FINAL에서 고친 것이라 모두 빗나감(무르게)이다. 대부분 Ji가 장면을 줄이고 한 문장에 묶은 것이라 의도는 맞고 표현이 바뀐 자리다. 의도 칸은 dwight 주석의 의도와 FINAL의 결과를 대어 매겼다.
- F는 위 확인 필요 1의 다섯 자리다. 근거 칸에 F-1~F-5로 묶었다. F는 셈 밖이다.
- 후보 보정 4행: S13(C→E), S74(C→E), S123·124(C→E). 출처표가 C로 준 것은 Brian이 고친 문장이 FINAL에 대응 문장 없이 빠진 경우였다. Brian 쪽도 FINAL 쪽도 아니라 E로 바꿨다. shortcut: 0.95 문턱과 "대응 문장 없음 = C"는 Hangul-3 판정 뒤 다시 본다.
- 자리 번호는 Ji 결정 하나가 한 자리다. 한 번에 옮긴 묶음은 같은 번호다.

| S | 운명 | 자리 | dwight 의도 | Brian 의도 | 근거와 후보 보정 |
|---|---|---|---|---|---|
| 1 | B | 1 | 맞음 |  | 앞 레슨 회고로 열기. FINAL은 "So far, you've learned"로 한 문장 |
| 2 | B | 1 | 맞음 |  | 앞 레슨 회고로 열기. FINAL은 "So far, you've learned"로 한 문장 |
| 3 | F |  |  |  | F-1 Intro 도입 다시 씀: 화창하다 문법 hook, 발받침, 세 레슨의 미룬 약속, batchim 이름 뜻. outline v1(Ji 확인 2026-12-18)에 있던 것을 Ji가 v3_ji_01에서 지움. 발받침은 Ji가 일부러 지움(2026-12-19) |
| 4 | F |  |  |  | F-1 Intro 도입 다시 씀: 화창하다 문법 hook, 발받침, 세 레슨의 미룬 약속, batchim 이름 뜻. outline v1(Ji 확인 2026-12-18)에 있던 것을 Ji가 v3_ji_01에서 지움. 발받침은 Ji가 일부러 지움(2026-12-19) |
| 5 | F |  |  |  | F-1 Intro 도입 다시 씀: 화창하다 문법 hook, 발받침, 세 레슨의 미룬 약속, batchim 이름 뜻. outline v1(Ji 확인 2026-12-18)에 있던 것을 Ji가 v3_ji_01에서 지움. 발받침은 Ji가 일부러 지움(2026-12-19) |
| 6 | F |  |  |  | F-1 Intro 도입 다시 씀: 화창하다 문법 hook, 발받침, 세 레슨의 미룬 약속, batchim 이름 뜻. outline v1(Ji 확인 2026-12-18)에 있던 것을 Ji가 v3_ji_01에서 지움. 발받침은 Ji가 일부러 지움(2026-12-19) |
| 7 | F |  |  |  | F-1 Intro 도입 다시 씀: 화창하다 문법 hook, 발받침, 세 레슨의 미룬 약속, batchim 이름 뜻. outline v1(Ji 확인 2026-12-18)에 있던 것을 Ji가 v3_ji_01에서 지움. 발받침은 Ji가 일부러 지움(2026-12-19) |
| 8 | F |  |  |  | F-1 Intro 도입 다시 씀: 화창하다 문법 hook, 발받침, 세 레슨의 미룬 약속, batchim 이름 뜻. outline v1(Ji 확인 2026-12-18)에 있던 것을 Ji가 v3_ji_01에서 지움. 발받침은 Ji가 일부러 지움(2026-12-19) |
| 9 | F |  |  |  | F-1 Intro 도입 다시 씀: 화창하다 문법 hook, 발받침, 세 레슨의 미룬 약속, batchim 이름 뜻. outline v1(Ji 확인 2026-12-18)에 있던 것을 Ji가 v3_ji_01에서 지움. 발받침은 Ji가 일부러 지움(2026-12-19) |
| 10 | F |  |  |  | F-1 Intro 도입 다시 씀: 화창하다 문법 hook, 발받침, 세 레슨의 미룬 약속, batchim 이름 뜻. outline v1(Ji 확인 2026-12-18)에 있던 것을 Ji가 v3_ji_01에서 지움. 발받침은 Ji가 일부러 지움(2026-12-19) |
| 11 | F |  |  |  | F-1 Intro 도입 다시 씀: 화창하다 문법 hook, 발받침, 세 레슨의 미룬 약속, batchim 이름 뜻. outline v1(Ji 확인 2026-12-18)에 있던 것을 Ji가 v3_ji_01에서 지움. 발받침은 Ji가 일부러 지움(2026-12-19) |
| 12 | B | 2 | 맞음 |  | 이 레슨이 다룰 것을 알림. FINAL은 "prerequisites ... next lesson" |
| 13 | E | 2 | 맞음 | 맞음 | Brian이 범위 문장을 고침(B1-09). FINAL은 두 문장 모두 지우고 Intro 둘째 문단에서 다음 레슨으로 넘김. 후보 C에서 E로 바꿈: FINAL에 대응 문장 없음 |
| 14 | B | 2 | 맞음 |  | 다음 레슨 준비라는 자리 잡기. FINAL Intro 마지막 문단 |
| 15 | B | 2 | 맞음 |  | 다음 레슨 준비라는 자리 잡기. FINAL Intro 마지막 문단 |
| 16 | B | 2 | 맞음 |  | 다음 레슨 준비라는 자리 잡기. FINAL Intro 마지막 문단 |
| 17 | B | 3 | 맞음 |  | 세 종류로 정리한다는 문장. FINAL "In Korean, there are three types" |
| 18 | B | 3 | 맞음 |  | 세 종류로 정리한다는 문장. FINAL "In Korean, there are three types" |
| 19 | B | 4 | 맞음 |  | plain 아홉 이름. FINAL은 한글 이름으로 |
| 20 | B | 4 | 다름 |  | "배운 것들"이라는 되짚기는 FINAL에 없음 |
| 21 | E | 4 | 다름 | 맞음 | Brian이 ㅎ을 더해 다섯으로(B1-16). FINAL은 한글 이름 다섯. dwight는 ㅎ 누락 |
| 22 | B | 4 | 맞음 |  | aspirated는 공기가 더 나온다는 뜻, tense는 세고 공기 없음. Strong 비교는 빠짐 |
| 23 | B | 4 | 맞음 |  | aspirated는 공기가 더 나온다는 뜻, tense는 세고 공기 없음. Strong 비교는 빠짐 |
| 24 | B | 4 | 맞음 |  | aspirated는 공기가 더 나온다는 뜻, tense는 세고 공기 없음. Strong 비교는 빠짐 |
| 25 | B | 5 | 맞음 |  | ㅅ만 aspirated 글자가 없다는 짚음과 sh로 넘기기. FINAL은 평서문 한 덩어리 |
| 26 | B | 5 | 맞음 |  | ㅅ만 aspirated 글자가 없다는 짚음과 sh로 넘기기. FINAL은 평서문 한 덩어리 |
| 27 | B | 5 | 맞음 |  | ㅅ만 aspirated 글자가 없다는 짚음과 sh로 넘기기. FINAL은 평서문 한 덩어리 |
| 28 | B | 5 | 맞음 |  | ㅅ만 aspirated 글자가 없다는 짚음과 sh로 넘기기. FINAL은 평서문 한 덩어리 |
| 29 | B | 5 | 맞음 |  | ㅅ만 aspirated 글자가 없다는 짚음과 sh로 넘기기. FINAL은 평서문 한 덩어리 |
| 30 | B | 5 | 맞음 |  | ㅅ만 aspirated 글자가 없다는 짚음과 sh로 넘기기. FINAL은 평서문 한 덩어리 |
| 31 | B | 5 | 맞음 |  | ㅅ만 aspirated 글자가 없다는 짚음과 sh로 넘기기. FINAL은 평서문 한 덩어리 |
| 32 | F |  |  |  | F-2 Strong = Aspirated 삭제: dwight 지시서와 outline v1(Ji 확인)에 있던 용어. Ji v3_ji_01이 지움 |
| 33 | F |  |  |  | F-3 ㅇ placeholder(Hangul-2) 연결 삭제: Ji v3_ji_01. V4-008은 이런 연결을 하라고 했는데 이번엔 Ji가 뺌, 확인 필요 |
| 34 | F |  |  |  | F-3 ㅇ placeholder(Hangul-2) 연결 삭제: Ji v3_ji_01. V4-008은 이런 연결을 하라고 했는데 이번엔 Ji가 뺌, 확인 필요 |
| 35 | B | 6 | 맞음 |  | ㅇ이 plain 아홉에 들고 받침이면 ng. FINAL은 1부에서 "doubling nothing"으로, 3부 일곱 소리로 |
| 36 | B | 6 | 맞음 |  | ㅇ이 plain 아홉에 들고 받침이면 ng. FINAL은 1부에서 "doubling nothing"으로, 3부 일곱 소리로 |
| 37 | B | 6 | 맞음 |  | ㅇ이 plain 아홉에 들고 받침이면 ng. FINAL은 1부에서 "doubling nothing"으로, 3부 일곱 소리로 |
| 38 | F |  |  |  | F-3 ㅡ placeholder(Hangul-3, stress → 스트레스) 연결 삭제: Ji v3_ji_01. 위와 같은 확인 필요 |
| 39 | F |  |  |  | F-3 ㅡ placeholder(Hangul-3, stress → 스트레스) 연결 삭제: Ji v3_ji_01. 위와 같은 확인 필요 |
| 40 | F |  |  |  | F-3 ㅡ placeholder(Hangul-3, stress → 스트레스) 연결 삭제: Ji v3_ji_01. 위와 같은 확인 필요 |
| 41 | F |  |  |  | F-3 ㅡ placeholder(Hangul-3, stress → 스트레스) 연결 삭제: Ji v3_ji_01. 위와 같은 확인 필요 |
| 42 | B | 7 | 맞음 |  | ㅅ을 영어 s와 견줌. FINAL은 hear first 뒤 "sound의 s"와 "smooth의 s"로 |
| 43 | B | 7 | 맞음 |  | ㅅ을 영어 s와 견줌. FINAL은 hear first 뒤 "sound의 s"와 "smooth의 s"로 |
| 44 | B | 7 | 맞음 |  | ㅅ을 영어 s와 견줌. FINAL은 hear first 뒤 "sound의 s"와 "smooth의 s"로 |
| 45 | B | 7 | 맞음 |  | ㅅ을 영어 s와 견줌. FINAL은 hear first 뒤 "sound의 s"와 "smooth의 s"로 |
| 46 | B | 7 | 맞음 |  | 살 쌀 듣기. FINAL은 풀이 앞에 먼저 들려줌(Ji가 순서를 바꿈) |
| 47 | B | 7 | 맞음 |  | 살 쌀 듣기. FINAL은 풀이 앞에 먼저 들려줌(Ji가 순서를 바꿈) |
| 48 | B | 7 | 맞음 |  | 살 쌀 듣기. FINAL은 풀이 앞에 먼저 들려줌(Ji가 순서를 바꿈) |
| 49 | B | 7 | 맞음 |  | 살 쌀 듣기. FINAL은 풀이 앞에 먼저 들려줌(Ji가 순서를 바꿈) |
| 50 | B | 7 | 맞음 |  | 살 쌀 듣기. FINAL은 풀이 앞에 먼저 들려줌(Ji가 순서를 바꿈) |
| 51 | B | 7 | 맞음 |  | smooth / sound 짝. FINAL은 "sounds closer to the English s, like in sound" |
| 52 | B | 7 | 맞음 |  | smooth / sound 짝. FINAL은 "sounds closer to the English s, like in sound" |
| 53 | B | 7 | 맞음 |  | smooth / sound 짝. FINAL은 "sounds closer to the English s, like in sound" |
| 54 | B | 7 | 맞음 |  | smooth / sound 짝. FINAL은 "sounds closer to the English s, like in sound" |
| 55 | B | 8 | 다름 |  | romanization 대표 예 삭제: Ji v3_ji_01(outline 수정기록 3-3) |
| 56 | B | 8 | 다름 |  | romanization 대표 예 삭제: Ji v3_ji_01(outline 수정기록 3-3) |
| 57 | B | 9 | 맞음 |  | ㅅ + ㅣ·y 모음 = sh. FINAL은 "two strokes"(Hangul-3 말)로 이어 표 화면 |
| 58 | B | 9 | 맞음 |  | ㅅ + ㅣ·y 모음 = sh. FINAL은 "two strokes"(Hangul-3 말)로 이어 표 화면 |
| 59 | B | 9 | 맞음 |  | ㅅ + ㅣ·y 모음 = sh. FINAL은 "two strokes"(Hangul-3 말)로 이어 표 화면 |
| 60 | B | 9 | 맞음 |  | ㅅ + ㅣ·y 모음 = sh. FINAL은 "two strokes"(Hangul-3 말)로 이어 표 화면 |
| 61 | B | 9 | 맞음 |  | ㅅ + ㅣ·y 모음 = sh. FINAL은 "two strokes"(Hangul-3 말)로 이어 표 화면 |
| 62 | B | 9 | 맞음 |  | ㅅ + ㅣ·y 모음 = sh. FINAL은 "two strokes"(Hangul-3 말)로 이어 표 화면 |
| 63 | B | 9 | 맞음 |  | ㅅ + ㅣ·y 모음 = sh. FINAL은 "two strokes"(Hangul-3 말)로 이어 표 화면 |
| 64 | B | 8 | 다름 |  | 시옷 이름 shi-ot 삭제: Ji v3_ji_01 |
| 65 | B | 10 | 다름 |  | 화제 전환 문장. FINAL 3부는 "cut off clean"(Hangul-2 말)으로 열고 이유를 먼저 줌 |
| 66 | B | 10 | 다름 |  | 화제 전환 문장. FINAL 3부는 "cut off clean"(Hangul-2 말)으로 열고 이유를 먼저 줌 |
| 67 | B | 10 | 맞음 |  | 일곱 소리. "in principle"은 Ji v5_ji_02가 뺌 |
| 68 | B | 11 | 맞음 |  | ㄴㄹㅁㅇ은 그대로 난다는 문장. 뒷부분이 짧아짐 |
| 69 | A |  |  |  | ㄱ ㄷ ㅂ만 남는다는 문장 |
| 70 | B | 12 | 맞음 |  | ㄱ ㅋ ㄲ → ㄱ. FINAL은 "these three all sound like 악"과 화면 |
| 71 | E | 12 | 맞음 | 맞음 | Brian이 ㄱ 그룹 예를 고치고(B1-01) ㄷ 그룹 규칙을 더함(B1-02). FINAL은 "these six"와 화면 |
| 72 | A |  |  |  | ㅂ ㅍ 그룹 소개 |
| 73 | B | 12 | 맞음 |  | ㅂ ㅍ → ㅂ. FINAL은 "these two"와 화면 |
| 74 | E | 13 | 맞음 | 맞음 | Brian이 "sound can change"로 약하게(B1-18). FINAL은 지우고 조건("when there's no other syllable after it")만 3부 끝에 둠. 후보 C에서 E로 바꿈 |
| 75 | E | 13 | 맞음 | 맞음 | "다음 레슨에서"는 FINAL Intro로 이동 |
| 76 | F |  |  |  | F-4 Dad vs 닫과 unreleased 깊이 다루기 삭제: Ji v3_ji_01. 레슨 계획은 "여기서 깊이 다룸"이었다가 Ji가 뺌(2026-12-19) |
| 77 | F |  |  |  | F-4 Dad vs 닫과 unreleased 깊이 다루기 삭제: Ji v3_ji_01. 레슨 계획은 "여기서 깊이 다룸"이었다가 Ji가 뺌(2026-12-19) |
| 78 | F |  |  |  | F-4 Dad vs 닫과 unreleased 깊이 다루기 삭제: Ji v3_ji_01. 레슨 계획은 "여기서 깊이 다룸"이었다가 Ji가 뺌(2026-12-19) |
| 79 | B | 14 | 맞음 |  | 소리가 나오기 전에 멈춘다. FINAL "resist the urge to release ... stop it before it fully comes out" |
| 80 | F |  |  |  | F-4 같은 결정(책·약·닫 영어와 대비) |
| 81 | F |  |  |  | F-4 같은 결정(책·약·닫 영어와 대비) |
| 82 | F |  |  |  | F-4 같은 결정(책·약·닫 영어와 대비) |
| 83 | F |  |  |  | F-4 같은 결정(책·약·닫 영어와 대비) |
| 84 | B | 14 | 다름 |  | "unreleased" 용어와 lesson one 언급 삭제: Ji v5_ji_02 |
| 85 | B | 14 | 맞음 |  | 긴장이 핵심. FINAL은 3부 끝에 "THIS tension is the key" |
| 86 | B | 14 | 맞음 |  | 긴장이 핵심. FINAL은 3부 끝에 "THIS tension is the key" |
| 87 | B | 14 | 맞음 |  | 긴장이 핵심. FINAL은 3부 끝에 "THIS tension is the key" |
| 88 | B | 15 | 다름 |  | 쌍자음 도입과 Hangul-2 회상. FINAL은 4부를 "The trick is..."로 바로 엶 |
| 89 | B | 15 | 다름 |  | 쌍자음 도입과 Hangul-2 회상. FINAL은 4부를 "The trick is..."로 바로 엶 |
| 90 | B | 15 | 맞음 |  | 긴장을 유지한 채 다음 소리로. FINAL 4부 첫 문장 |
| 91 | B | 15 | 맞음 |  | 긴장을 유지한 채 다음 소리로. FINAL 4부 첫 문장 |
| 92 | B | 15 | 맞음 |  | 긴장을 유지한 채 다음 소리로. FINAL 4부 첫 문장 |
| 93 | B | 16 | 다름 |  | "Let's practice with real words" 진행 안내. Ji가 v3에서 지움(V4-009과 같은 방향) |
| 94 | B | 17 | 맞음 |  | 다섯 단어(악기 닫다 압박 첫사랑 낮잠)와 받침 긴장. FINAL은 뜻과 발음 표기(아끼 다따 아빡 처싸랑)를 붙임. 순서 라벨(First, Second ...)은 뺌 |
| 95 | B | 17 | 맞음 |  | 다섯 단어(악기 닫다 압박 첫사랑 낮잠)와 받침 긴장. FINAL은 뜻과 발음 표기(아끼 다따 아빡 처싸랑)를 붙임. 순서 라벨(First, Second ...)은 뺌 |
| 96 | B | 17 | 맞음 |  | 다섯 단어(악기 닫다 압박 첫사랑 낮잠)와 받침 긴장. FINAL은 뜻과 발음 표기(아끼 다따 아빡 처싸랑)를 붙임. 순서 라벨(First, Second ...)은 뺌 |
| 97 | B | 17 | 맞음 |  | 다섯 단어(악기 닫다 압박 첫사랑 낮잠)와 받침 긴장. FINAL은 뜻과 발음 표기(아끼 다따 아빡 처싸랑)를 붙임. 순서 라벨(First, Second ...)은 뺌 |
| 98 | B | 17 | 맞음 |  | 다섯 단어(악기 닫다 압박 첫사랑 낮잠)와 받침 긴장. FINAL은 뜻과 발음 표기(아끼 다따 아빡 처싸랑)를 붙임. 순서 라벨(First, Second ...)은 뺌 |
| 99 | B | 17 | 맞음 |  | 다섯 단어(악기 닫다 압박 첫사랑 낮잠)와 받침 긴장. FINAL은 뜻과 발음 표기(아끼 다따 아빡 처싸랑)를 붙임. 순서 라벨(First, Second ...)은 뺌 |
| 100 | B | 17 | 맞음 |  | 다섯 단어(악기 닫다 압박 첫사랑 낮잠)와 받침 긴장. FINAL은 뜻과 발음 표기(아끼 다따 아빡 처싸랑)를 붙임. 순서 라벨(First, Second ...)은 뺌 |
| 101 | B | 17 | 맞음 |  | 다섯 단어(악기 닫다 압박 첫사랑 낮잠)와 받침 긴장. FINAL은 뜻과 발음 표기(아끼 다따 아빡 처싸랑)를 붙임. 순서 라벨(First, Second ...)은 뺌 |
| 102 | B | 17 | 맞음 |  | 다섯 단어(악기 닫다 압박 첫사랑 낮잠)와 받침 긴장. FINAL은 뜻과 발음 표기(아끼 다따 아빡 처싸랑)를 붙임. 순서 라벨(First, Second ...)은 뺌 |
| 103 | B | 17 | 맞음 |  | 다섯 단어(악기 닫다 압박 첫사랑 낮잠)와 받침 긴장. FINAL은 뜻과 발음 표기(아끼 다따 아빡 처싸랑)를 붙임. 순서 라벨(First, Second ...)은 뺌 |
| 104 | B | 17 | 맞음 |  | 낮잠의 ㅈ이 ㄷ으로 난다는 짚음. FINAL은 뜻 풀이를 앞에 둠 |
| 105 | B | 18 | 맞음 |  | 첫머리 쌍자음은 상상의 받침. FINAL은 "probably harder"를 인정하고 plain 글자를 괄호 받침으로 |
| 106 | B | 18 | 맞음 |  | 첫머리 쌍자음은 상상의 받침. FINAL은 "probably harder"를 인정하고 plain 글자를 괄호 받침으로 |
| 107 | B | 19 | 다름 |  | "The last piece of 한글"은 Ji v5_ji_02가 쓰지 말라고 함 |
| 108 | B | 19 | 맞음 |  | ㄽ 처리. dwight "only used in old Korean"은 사실이 과했고 메인 세션 v4_ji_edit_01이 "almost never used today"로 고침. Brian이 못 잡음(빗나감) |
| 109 | A |  |  |  | 열 개가 남는다 |
| 110 | B | 19 | 맞음 |  | 열 개가 남는다. FINAL에서 받침 자리에만 온다는 말과 함께 |
| 111 | B | 20 | 맞음 |  | dominant letter 규칙과 첫째 글자 묶음. FINAL은 "this is pronounced"와 화면 색 강조 |
| 112 | B | 20 | 맞음 |  | dominant letter 규칙과 첫째 글자 묶음. FINAL은 "this is pronounced"와 화면 색 강조 |
| 113 | B | 20 | 맞음 |  | dominant letter 규칙과 첫째 글자 묶음. FINAL은 "this is pronounced"와 화면 색 강조 |
| 114 | B | 20 | 맞음 |  | dominant letter 규칙과 첫째 글자 묶음. FINAL은 "this is pronounced"와 화면 색 강조 |
| 115 | B | 20 | 맞음 |  | dominant letter 규칙과 첫째 글자 묶음. FINAL은 "this is pronounced"와 화면 색 강조 |
| 116 | B | 20 | 맞음 |  | dominant letter 규칙과 첫째 글자 묶음. FINAL은 "this is pronounced"와 화면 색 강조 |
| 117 | B | 20 | 맞음 |  | dominant letter 규칙과 첫째 글자 묶음. FINAL은 "this is pronounced"와 화면 색 강조 |
| 118 | B | 20 | 맞음 |  | dominant letter 규칙과 첫째 글자 묶음. FINAL은 "this is pronounced"와 화면 색 강조 |
| 119 | B | 20 | 맞음 |  | dominant letter 규칙과 첫째 글자 묶음. FINAL은 "this is pronounced"와 화면 색 강조 |
| 120 | B | 20 | 맞음 |  | dominant letter 규칙과 첫째 글자 묶음. FINAL은 "this is pronounced"와 화면 색 강조 |
| 121 | B | 20 | 맞음 |  | dominant letter 규칙과 첫째 글자 묶음. FINAL은 "this is pronounced"와 화면 색 강조 |
| 122 | C | 21 | 맞음 | 맞음 | Brian이 ㄿ의 dominant letter ㅍ을 설명(B1-17). FINAL은 둘째 글자 묶음에 읊을 넣고 읍으로 |
| 123 | E | 21 | 맞음 | 다름 | 닭 줄. Brian은 닭을 ㄺ 규칙 예로 처리(B1-20). FINAL은 Ji v5_ji_02에서 닭 줄 삭제. 후보 C에서 E로 바꿈: FINAL에 대응 문장 없음 |
| 124 | E | 21 | 맞음 | 다름 | 닭 줄. Brian은 닭을 ㄺ 규칙 예로 처리(B1-20). FINAL은 Ji v5_ji_02에서 닭 줄 삭제. 후보 C에서 E로 바꿈: FINAL에 대응 문장 없음 |
| 125 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 126 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 127 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 128 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 129 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 130 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 131 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 132 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 133 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 134 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 135 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 136 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 137 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 138 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 139 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 140 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 141 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 142 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 143 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 144 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 145 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 146 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 147 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 148 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 149 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 150 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 151 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 152 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 153 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 154 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 155 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 156 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 157 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 158 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 159 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 160 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 161 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 162 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 163 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 164 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 165 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 166 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 167 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 168 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 169 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 170 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 171 | F |  |  |  | F-5 읽기 연습(실단어 20개쯤) 삭제: Ji v3_ji_01, "필요없음"(2026-12-19). outline v1(Ji 확인)과 레슨 계획에 있던 것 |
| 172 | B | 22 | 다름 |  | "That was the last piece of 한글" 쓰지 말라는 Ji v2 결정 |
| 173 | B | 22 | 맞음 |  | 배운 것 묶기. FINAL "You've now learned all nineteen consonants, all twenty-one vowels" |
| 174 | B | 22 | 다름 |  | "lesson five부터 받침을 깊이"와 "이제 읽을 수 있다". FINAL 맺음은 다음 레슨 예고와 복습 당부(Ji 메모) |
| 175 | B | 22 | 다름 |  | "lesson five부터 받침을 깊이"와 "이제 읽을 수 있다". FINAL 맺음은 다음 레슨 예고와 복습 당부(Ji 메모) |
| 176 | B | 22 | 맞음 |  | 작별 줄 유지 |
