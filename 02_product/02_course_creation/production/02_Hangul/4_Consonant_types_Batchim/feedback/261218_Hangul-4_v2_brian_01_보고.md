---
입력:
  - "[261218_Hangul-4_v1_dwight_01_대사_지시서.md](../지시서/261218_Hangul-4_v1_dwight_01_대사_지시서.md)"
  - "[outline v1](../outline/Hangul-4_outline_v1.md)"
  - "[dwight판](../draft/Hangul-4_draft_v1_dwight_01.md)"
---
# Hangul-4 Consonant types & Batchim: v2_brian_01 보고

- 레슨: Hangul-4 Consonant types & Batchim (KWJ-L0007)
- 판: v1_dwight_01 → v2_brian_01 (같은 v1 안에서 메인 최종 대조 반영)
- 날짜: 2026-12-18
- 상태: Brian 수정 완료, Ji 확인 전

---

## 0. 결론과 Ji가 할 일

**Brian 수정본 v1을 검토해 주세요.** dwight판에서 사실 오류 5건, 핵심 규칙 누락 2건, 범위 구분 누락 2건, 표현 문제 4건 등 총 15곳을 고쳤고, 메인 최종 대조에서 추가로 6곳(ㅎ 누락, ㄿ dominant letter, 받침 범위 단언, 실제 단어 재구성, 닭 규칙, ㅣ 중복)을 더해 **총 21곳**을 수정했습니다. 예측 목록과 수정 의도는 아래와 주석에 달려 있습니다.

---

## 1. 의도와 어디서 이뤄졌나

outline 부분마다 한 줄.

- **3-1 Intro**: 받침의 중요성(문법 prerequisite)과 범위 열기 → Intro 첫머리에서 세 레슨의 미룬 약속을 한 문장으로 모으고, 화창하다→화창한 날 예로 문법 연결을 보임. **B1-09 수정**: "sound change rule 전체는 안 다루되 쌍자음 발음 요령으로 미리 보인다"는 범위 구분을 대사에 명시.
- **3-2 자음 세 종류**: Plain 9 / Aspirated 5 / Tense 5와 네 짝 시각화, ㅅ의 sh 예고, Strong=Aspirated 명시, ㅇ·ㅡ placeholder 연결. **B1-16 수정**: Aspirated에 ㅎ 추가(전체 19개), ㅎ의 자음 분류와 뒤 음절에서의 sound change 역할 구분. **B1-15 수정**: "just" 제거. **B1-21 수정**: ㅣ 중복 제거.
- **3-3 ㅅ·ㅆ**: Think "Smooth" / "Sound", 살 vs 쌀, sh 예고, 시옷 shi-ot, romanization 한계. (수정 없음 — 검증된 비유 패턴).
- **3-4 받침 7소리**: **B1-01, 02, 03, 18 수정**. ㄱ 그룹 예시 오류(앚/앛/앝 → 악/앜/앆), ㄷ 그룹 규칙·예시 누락 추가, ㅂ 그룹 문장 구조 수정, "sound changes" 과잉 단언을 "can change"로 수정.
- **3-5 쌍자음 발음**: 받침 긴장 유지→다음 소리로, "THIS is the key", 다섯 실단어, imaginary batchim. **B1-04 수정**: 이 현상이 다음 레슨의 consonant assimilation임을 주석으로 명시(범위 구분).
- **3-6 겹받침**: 10개, dominant letter 규칙, 닭을 ㄺ 규칙 예로 처리. **B1-11, 17, 20 수정**: ㄿ dominant letter는 ㅍ(ㄹ 탈락 후 ㅍ→ㅂ), 닭을 second dominant 그룹 안에 포함.
- **3-7 읽기 연습**: 22개 실단어로 재구성. **B1-05~08, 19 수정**: [강] ㅋ→ㅇ 받침 오류, [삭] 등 실제 단어 아닌 항목 제거, raw Miss Vicky와 Ji_draft 기반 22개 실단어로 전면 재구성.
- **3-8 맺음**: "As for..." + "now that you know..." 약속 닫기 패턴. (수정 없음 — 검증된 패턴).

---

## 2. 파일 경로와 분량

| 항목 | 내용 |
|---|---|
| dwight판 | [02_product/02_course_creation/production/02_Hangul/4_Consonant_types_Batchim/draft/Hangul-4_draft_v1_dwight_01.md](../draft/Hangul-4_draft_v1_dwight_01.md) |
| Brian판 | [02_product/02_course_creation/production/02_Hangul/4_Consonant_types_Batchim/draft/Hangul-4_draft_v2_brian_01.md](../draft/Hangul-4_draft_v2_brian_01.md) |
| 예측 목록 | [02_product/02_course_creation/production/02_Hangul/4_Consonant_types_Batchim/self-check/261218_Hangul-4_v1_dwight_01_예측.md](../self-check/261218_Hangul-4_v1_dwight_01_예측.md) |
| dwight 단어 수 | **1,542단어** (HTML 주석·제목·화면 메모·독립 마크업 줄 제외, 공백 기준) |
| Brian 단어 수 | **1,699단어** (같은 방식) |
| 150wpm 기준 | dwight 약 10.3분, Brian 약 11.3분 |

**계산 방식**: `re.sub(r'<!--.*?-->','',text,flags=re.S)`로 HTML 주석 제거 → `#`, `>`, `---`로 시작하는 줄 제외 → 나머지 본문을 `split()`으로 공백 기준 셈. 두 판 모두 같은 스크립트로 측정.

---

## 3. 연 것

실제로 연 파일과 부분.

- 지시서: [02_product/02_course_creation/production/02_Hangul/4_Consonant_types_Batchim/지시서/261218_Hangul-4_v1_dwight_01_대사_지시서.md](../지시서/261218_Hangul-4_v1_dwight_01_대사_지시서.md) 전체
- outline: [02_product/02_course_creation/production/02_Hangul/4_Consonant_types_Batchim/outline/Hangul-4_outline_v1.md](../outline/Hangul-4_outline_v1.md) 전체
- 레슨 계획: [production/lesson_plan_input.md](../../../lesson_plan_input.md) Hangul-4 항목 + 코스 공통 표
- 기준 네 편: Hangul-1·2·3 FINAL 전체
- Ji 목소리 프로필 전체, 실례집 §11-4, v4 재료(V4-006~011), display_guide [확정] 절
- raw: Hangul-02_types_of_consonants_ji_draft, Hangul-04_compound_받침_ji_draft, 표준 발음법 제8~11항, Go Billy #7, Go Billy FAQ ㅅ/ㅆ, Miss Vicky 받침·겹받침 영상
- 연관 레슨: Hangul-1·2·3 FINAL
- brian_guide, dwight_guide, production_guide_v3, revision_guide_v1, self_check_system_v1, 대사_guide_v3, ji-script-writing
- Brian 메모리: MEMORY.md, [decisions.md](../../../../instructions/05_self-improve/decisions.md), [baseline.md](../../../../instructions/05_self-improve/261224_brian-memory_before_audit/baseline/baseline.md)

---

## 4. Ji_draft에서 가져온 말과 비유 (Brian 수정과 관련)

| 대사 자리 | 가져온 말/비유 | 출처 |
|---|---|---|
| Part 1, Aspirated 5개(ㅋ ㅌ ㅍ ㅊ ㅎ) | 자음 세 종류 분류 | raw Hangul-02_types_of_consonants_ji_draft 30~34행 |
| Part 3, 악/앜/앆 = 악 | 표준 발음법 제9항 ㄱ 그룹 예시 | outline 3-4, 표준 발음법 |
| Part 3, 앋/앗/았/앚/앛/앝 = 앋 | 표준 발음법 제9항 ㄷ 그룹 예시 | outline 3-4, 표준 발음법 |
| Part 3, 압/앞 = 압 | 표준 발음법 제9항 ㅂ 그룹 예시 | outline 3-4, 표준 발음법 |
| Part 4, 악기→아끼 등 다섯 실단어 | 쌍자음 발음 핵심(받침 긴장 유지→다음 소리로) | raw Hangul-02_types_of_consonants_ji_draft 4-2 |
| Part 5, 읊(읍) 한 단어, ㄿ = ㄹ+ㅍ | ㄿ은 읊 한 단어만, ㄹ 탈락 후 ㅍ→ㅂ | Hangul-04_compound_받침_ji_draft, 표준 발음법 제11항 |
| Part 5, 닭(닥) | ㄺ = ㄹ+ㄱ, ㄹ 탈락, ㄱ dominant | 표준 발음법 제11항, Miss Vicky 겹받침 27~35행 |
| Part 6, 22개 실단어 | 책, 부엌, 밖, 옷, 낮, 꽃, 앞, 밥, 물, 선물, 잼, 한국 등 | raw Miss Vicky Part#1 23~59행, Ji_draft |

---

## 5. Ji에게 올릴 것

### 5-1. [강]과 [삭] 받침 오류 및 실제 단어 재구성 확인

**자리**: Part 6 읽기 연습

**문제**: dwight판이 `[강] — ㅋ batchim`과 `[삭] — ㅅ batchim`으로 적었으나, 강은 ㄱ+ㅏ+ㅇ(받침 ㅇ), 삭은 ㅅ+ㅏ+ㄱ(받침 ㄱ)입니다. 또한 [각], [삭], [압], [읽], [아끼] 등은 독립 단어가 아니거나 어간만 있는 항목입니다.

**Brian 수정**: [강]은 ㅇ 받침(ng sound)으로 고쳤고, [삭] 등 실제 단어가 아닌 항목을 빼고 raw Miss Vicky와 Ji_draft에 나온 실제 단어로 **22개 항목·23개 단어**를 재구성했습니다(살/쌀이 한 쌍으로 두 단어).

**추측한 답**: Ji도 같은 오류를 보실 것이므로 수정에 동의하실 것입니다.

### 5-2. Part 4 쌍자음 발음과 sound change rule 범위 구분 방식

**자리**: Part 4(다섯 실단어 연습)

**문제**: dwight판은 악기→아끼, 닫다→다따 등을 쌍자음 발음 요령으로만 보이고, 이것이 다음 레슨의 consonant assimilation임을 명시하지 않았습니다. Intro에서는 "sound change rule은 안 다룬다"고 해서 모순이 생깁니다.

**Brian 수정**: Intro에 "쌍자음 발음 요령으로 미리 보인다"는 문구를 추가하고, Part 4에 주석으로 "이 현상은 다음 레슨에서 consonant assimilation으로 다룹니다"를 달았습니다. Part 3에서는 "sound changes"를 "can change"로 바꿔 과잉 단언을 없앴습니다.

**추측한 답**: 대사 본문에 "이것은 다음 레슨에서 consonant assimilation이라고 부릅니다" 한 줄을 넣는 쪽을 추천합니다. 학생이 "이건 sound change 아닌가?" 하고 헷갈릴 수 있어서입니다.

### 5-3. 닭을 예외가 아닌 ㄺ 규칙 예로 처리

**자리**: Part 5 겹받침

**문제**: dwight판은 닭을 "exception"으로 반복 제시했으나, ㄺ는 second letter dominant(ㄱ)이고 닭[닥]은 그 규칙의 예다. outline 3-6도 '닭 예외'라고 잘못 적은 충돌이 있습니다.

**Brian 수정**: 닭을 second dominant 그룹 안에 넣어 ㄺ 규칙의 예로 처리했습니다. outline v1 3-6 '닭 예외' 문구가 dominant 규칙과 충돌하므로, 새 outline 판에서 수정할 안으로 올립니다.

**추측한 답**: Ji가 outline을 고치실 때 '닭 예외'를 '닭(ㄺ second dominant 예)'로 바꾸시면 대사와 맞습니다.

---

## 6. 엘람 승인 요청

없음. 정해진 길 밖의 자료를 열지 않았습니다.

---

## 7. 가이드에서 걸린 곳

### 7-1. V4-007 렌즈 빔이 한 레슨에 8건

**문제**: B1-01, 02, 04, 05, 06, 08, 11, 12 등 8건이 V4-007 빔(설명 기능이 비어 학생이 왜, 어디에, 무엇을 놓침)에 해당합니다.

**조치**: 별도 4MAT·CLEAR 스킬 재검토를 제안합니다(V4-007 올림 조건: 한 레슨 빔 2건 이상). dwight가 규칙을 알고도 빠뜨리는 패턴이 반복되므로, 스킬로 만들어 쓰기 전에 강제할지, 지금처럼 셀프 점검 때만 볼지 정해 주세요.

### 7-2. dwight 보고 "셀프 검토에서 고친 곳 0건"과 실제 오류

**문제**: dwight 보고 §8에서 "셀프 점검에서 고친 곳 수: 0"이라고 했으나, Brian 검토에서 21곳을 고쳤습니다.

**조치**: dwight 셀프 점검이 대사를 읽는 수준이 아니라 규칙 체크리스트 수준에 머물렀을 가능성이 있습니다. ji-script-writing §5-1 "대사만 이어 읽기"가 실제로 작동했는지 확인할 필요가 있습니다.

### 7-3. outline 3-6 '닭 예외' 문구가 dominant 규칙과 충돌

**문제**: outline v1 3-6이 '닭(Chicken) 예외: ㄹ 소리가 완전히 묵음'이라고 적었으나, ㄺ는 second letter dominant(ㄱ)이고 닭[닥]은 그 규칙의 예입니다.

**조치**: 대사에서는 닭을 second dominant 그룹 안에 넣어 규칙 예로 처리했습니다. **새 outline 판에서 '닭 예외'를 '닭(ㄺ second dominant 예)'로 수정할 안을 올립니다.**

---

## 8. 셀프 검토

ji-script-writing §5 순서로 확인.

1. **대사만 이어 읽기**: 주석과 화면 메모를 가리고 처음 듣는 학생처럼 읽음. B1-01(앚→악), B1-05(ㅋ→ㅇ), B1-06(삭 제거), B1-16(ㅎ 추가), B1-17(ㄿ ㅍ dominant) 등 사실 오류가 읽으면서 바로 걸림.
2. **프로필 대조**: Ji 목소리에서 벗어난 자리 없음. 관계 문장 한 문장에 담김, "I"=Ji 판단, "you"=학생 조걜문.
3. **실례집 §11-4 잣대**: 여는 말(물음과 범위 열기), 설명(예 먼저→규칙→이름), 헷갈림 답, 비유(Think Smooth/Sound), 맺음(약속 닫기) 모두 부합.
4. **v4 재료 판별 질문**: V4-006(물음과 범위 열기) 통과, V4-007(빔 8건 발견, 덧댐 없음), V4-008(placeholder 연결) 통과, V4-009(불필요한 안내 없음) 통과, V4-010(필요한 안내 남김) 통과, V4-011(kind of 등 사용 안 함) 통과.
5. **humanizer**: em dash 50(한국어 예시 구분자로 남김), en dash 0, curly quote 0, 명령·질문 최소, 진행 안내 0, 로마자 재설명 0.

셀프 점검에서 고친 곳 수: 21곳(B1-01~21).
가장 큰 것: B1-16(Aspirated ㅎ 누락으로 전체 18개가 됨), B1-17(ㄿ dominant letter ㅂ→ㅍ), B1-19(실제 단어가 아닌 항목들을 22개 실단어로 재구성).

---

## 9. 본질 점검 ([CLAUDE.md §6-5](<../../../../../../CLAUDE.md#6. 작업 원칙>))

본질 점검: 문제 = 이 보고가 Ji에게 v2_brian_01 판을 전달하고 Ji 확인을 받게 하는 것. 핵심 전제 = dwight판의 사실 오류와 규칙 누락을 최소 수정으로 고치면 Ji가 받아들일 것이다. 출처 = brian_guide B1, 대사_guide_v3 §0, outline 3-4~3-7, 레슨 계획 Hangul-4, raw Ji_draft, 표준 발음법. 따진 결과 = 그대로 적용. 21곳 모두 근거가 명확하고, 최고 예 옮김 없음, 무리한 의미 변경 없음.

---

## 10. 고친 곳 목록 (B1-NN)

| ID | 자리 | 전 | 후 | 기준 | 원인 | 확신 | Ji가 받을까 |
|---|---|---|---|---|---|---|---|
| B1-01 | Part 3, ㄱ 그룹 | 앚, 앛, 앝 — sound like 앋 | 악, 앜, 앆 — sound like 악 | outline 3-4, 표준 발음법 제9항 | 실행 | 높음 | 예 |
| B1-02 | Part 3, ㄷ 그룹 | (누락) | ㄷ ㅌ ㅅ ㅆ ㅈ ㅊ → ㄷ, 앋~앝 = 앋 | outline 3-4, 표준 발음법 제9항 | 기준 빈 곳 | 높음 | 예 |
| B1-03 | Part 3, ㅂ 그룹 | 앞 both sound like 압 | 압 and 앞 — both sound like 압 | 대사_guide_v3 §1-1 1 | 실행 | 중간 | 예 |
| B1-04 | Part 4, 범위 구분 | (명시 없음) | 주석으로 consonant assimilation 명시 | 레슨 계획 레슨 사이 | 기준 빈 곳 | 높음 | 예 |
| B1-05 | Part 6, [강] | ㅋ batchim | ㅇ batchim, ng sound | 한글 음절 구조 | 실행 | 높음 | 예 |
| B1-06 | Part 6, [삭] | ㅅ batchim, sounds like ㄷ | (삭제 — 실제 단어 아님) | outline 3-7 | 실행 | 높음 | 예 |
| B1-07 | Part 6, [앞] | Sounds like ㅂ. Sounds like 압. | Sounds like ㅂ, so 앞 becomes 압. | 대사_guide_v3 §1-1 3 | 실행 | 높음 | 예 |
| B1-08 | Part 6, [옷] | ㅅ batchim. Sounds like ㄷ. | ㅅ batchim. Sounds like ㄷ, so 옷 becomes 옫. | 표준 발음법 제9항 | 실행 | 높음 | 예 |
| B1-09 | Intro, sound change | any sound change... belong to next lesson | preview double consonants as pronunciation technique | 레슨 계획 레슨 사이 | 기준 빈 곳 | 높음 | 예 |
| B1-10 | Part 3, 범위 안내 | (변경 없음) | V4-010 안내로 남김 | V4-010 | — | 높음 | 예(변경 없음) |
| B1-11 | Part 5, 읍 | 읍 sounds like 읍 | 읍 — ㄿ compound. Second letter ㅍ dominant. ㅍ→ㅂ. | 표준 발음법 제11항 | 실행 | 높음 | 예 |
| B1-12 | Part 5, 닭 | 닭 — an exception | (B1-20으로 대체) | — | — | — | — |
| B1-13 | Part 6, [닭] | Compound batchim exception | (B1-20으로 대체) | — | — | — | — |
| B1-14 | Part 6, 읊 | (누락) | (B1-19로 대체 — 22개 실단어에 포함 안 함) | — | — | — | — |
| B1-15 | Part 2, Strong/Aspirated | "just two names" | "two names" | 대사_guide_v3 §1-1 3 | 실행 | 중간 | 예 |
| B1-16 | Part 1, Aspirated | 4개(ㅋ ㅌ ㅍ ㅊ) | 5개(ㅋ ㅌ ㅍ ㅊ ㅎ) + ㅎ 역할 구분 | raw Ji_draft 30~34행 | 실행 | 높음 | 예 |
| B1-17 | Part 5, ㄿ | Second letter ㅂ dominant | Second letter ㅍ dominant, ㅍ→ㅂ | 표준 발음법 제11항 | 실행 | 높음 | 예 |
| B1-18 | Part 3, 범위 | "the sound changes" | "the sound can change" | 대사_guide_v3 §1-1 1 | 기준 빈 곳 | 높음 | 예 |
| B1-19 | Part 6, 읽기 연습 | [각], [삭], [압], [읽], [아끼] 등 | 22개 실단어로 재구성 | outline 3-7, raw Miss Vicky | 실행 | 높음 | 예 |
| B1-20 | Part 5, 닭 | exception | ㄺ second dominant 그룹 예 | 표준 발음법 제11항 | 실행 | 높음 | 예 |
| B1-21 | Part 2, ㅅ sh | ㅑ ㅕ ㅛ ㅠ ㅣ | ㅑ ㅕ ㅛ ㅠ (ㅣ 중복 제거) | 대사_guide_v3 §1-1 1 | 실행 | 높음 | 예 |

---

## 11. dwight 결과물 평가 (Brian 판정, Ji 판정 전)

### 11-1. dwight가 잘한 곳

- **Think "Smooth" / "Sound" 비유**: Ji_draft와 Go Billy에서 온 검증된 패턴. 실례집 §11-4 Calibrate 잣대에 부합. V4-001(중복) 해당 안 됨 — 새 정보(원리)를 줌.
- **"THIS is the key" 대문자 강조**: Ji_draft 원문을 정확히 살림. humanizer 금지 패턴이 아니라 Ji 말투 특징.
- **맺음 패턴**: "As for..." + "now that you know..." 검증된 패턴 준수.
- **V4-006, 008, 009, 010, 011**: 대부분의 v4 시험 중 원리를 지킴.
- **20개 실단어 선정 시도**: outline 3-7에 구체 목록이 없어 Agent 몫인데, 다섯 쌍자음 예와 쌍자음 시작 단어를 포함하려 한 점은 좋음. 다만 실제 단어가 아닌 항목이 섞여 있어 Brian이 재구성.

### 11-2. dwight가 빗나간 곳

| 자리 | 빗나간 내용 | 원인(예측) |
|---|---|---|
| Part 1, Aspirated | ㅎ 누락으로 전체 18개 | 실행(raw Ji_draft에 5개 명시) |
| Part 3, ㄱ 그룹 예시 | ㄷ 그룹 글자를 ㄱ 그룹에 배치 | 실행(outline 3-4에 명시) |
| Part 3, ㄷ 그룹 규칙 | 통째로 누락 | 기준 빈 곳(outline에 명시돼 있는데 대사에 안 들어감) |
| Part 3, 범위 | "sound changes" 과잉 단언 | 기준 빈 곳(Part 4와 충돌) |
| Part 4, 범위 구분 | sound change rule과 쌍자음 발음 구분 안 함 | 기준 빈 곳(레슨 계획에 명시) |
| Part 5, ㄿ | "Second letter ㅂ dominant" (ㅂ은 소리 결과) | 실행(dominant letter는 ㅍ) |
| Part 5, 닭 | exception으로 반복 제시 | 실행(ㄺ second dominant 규칙 예) |
| Part 6, [강]/[삭] | 받침 분류를 첫소리로 착각 | 실행(글자 구성을 보지 않음) |
| Part 6, 실제 단어 | [각], [삭], [압], [읽], [아끼] 등 독립 단어 아님 | 실행(outline 3-7 "실제 단어") |
| Part 6, 템플릿 | "Sounds like X" 반복으로 새 정보 없음 | 실행(규칙을 템플릿처럼 적용) |
| 셀프 검토 | 0건 고쳤다고 보고했으나 21곳 오류 | 셀프 검토가 형식적이었을 가능성 |

### 11-3. dwight가 받은 기준과 실제 판단의 괴리

dwight 보고 §8에서 "v4 재료와 지난 레슨 피드백을 반영했다"고 했으나, **raw Ji_draft에 명시된 Aspirated 5개(ㅎ 포함), outline 3-4의 ㄷ 그룹 규칙, outline 3-7의 "실제 단어" 요구가 빠진 것은** 받은 기준을 실행하지 못한 것입니다. dwight_guide §3-2에 outline과 raw를 읽는다고 돼 있으나, 읽기에서 대사로 옮기는 과정에서 누락된 것으로 보입니다.

---

## 12. 가이드·지시서 개선 제안

### 12-1. V4-007 렌즈 빔이 반복됨 → 별도 스킬 재검토

**제안**: 한 레슨에 빔이 2건 이상 나오는 것이 Hangul-2(2건), Hangul-3(확인 필요), Hangul-4(8건)로 반복되고 있습니다. 별도 4MAT·CLEAR 스킬을 만들어 쓰기 전에 강제할지, 지금처럼 셀프 점검 때만 볼지 정해 주세요.

### 12-2. dwight 셀프 검토에 "대사만 이어 읽기" 강제 장치

**제안**: dwight가 셀프 검토에서 "대사만 이어 읽기"를 실제로 했는지 확인할 수 있도록, 보고 §8에 "대사만 이어 읽고 발견한 문제 목록"을 구체적으로 적게 하는 것은 어떨까요. "없음"이라고 쓰려면 실제로 읽었는지 재확인하게 됩니다.

### 12-3. outline → 대사 전환 시 누락 방지

**제안**: outline의 "주는 것" 목록에 있는 규칙이 대사에 모두 들어갔는지 확인하는 단계를 dwight 셀프 검토에 추가하면 어떨까요. 예: "outline 3-4에 ㄱ/ㄷ/ㅂ 세 그룹이 있는가? 대사에 세 그룹이 모두 있는가? outline 3-7이 '실제 단어'라고 했는가? 대사의 읽기 연습이 실제 단어인가?"

### 12-4. raw Ji_draft의 자음 분류를 대사에 반영하는 절차

**제안**: raw Ji_draft에 "Aspirated 5개(ㅋ ㅌ ㅍ ㅊ ㅎ)"가 명시돼 있으나 dwight가 4개로 쓴 것처럼, raw에 있는 기본 사실을 대사에 옮길 때 누락하는 경우가 있습니다. 지시서 칸 2 "입력"에 raw 파일과 함께 "이 레슨에서 반드시 포함할 기본 사실(예: 자음 19개 = Plain 9 + Aspirated 5 + Tense 5)"을 한 줄로 적어 주는 것은 어떨까요.

---

## 13. 다음 단계

Ji가 Brian판을 검토하고 ji판을 내리면, 가단계(ji판) → 나단계(Ji와 메인 세션) → 다단계(FINAL)로 진행합니다. FINAL이 나오면 출처표.py를 돌려 판정 안을 쓰고, B2~B4로 이어집니다.

---

**보고 끝.**