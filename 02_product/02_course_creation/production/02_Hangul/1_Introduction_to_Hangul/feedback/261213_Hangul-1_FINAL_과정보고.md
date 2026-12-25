---
입력:
  - 그 세션 transcript(시각과 도구 호출 순서)
  - "[261213_Hangul-1_v9_ji_edit_01_작업기록.md](261213_Hangul-1_v9_ji_edit_01_작업기록.md)"
  - "[261213_Hangul-1_ji_01_grilling.md](../../../../instructions/05_self-improve/261224_brian-memory_before_audit/grilling/261213_Hangul-1_ji_01_grilling.md)"
  - "[conversation_log.md 2026-12-13 항목](../../../../../../01_inbox/conversation_log/conversation_log.md)"
---
# Hangul-1 ji판 → FINAL 과정 보고

- 쓴 이: 메인 세션, 2026-12-13 21:44
- 읽는 이: Ji
- 기억으로 메운 곳은 없다. 다만 advisor 호출은 transcript 도구 목록에 시각이 남지 않아서, 앞뒤 작업으로 자리를 잡았다.

---

## 0. 결론

- Ji의 ji판(Ji 1차)에서 FINAL까지 **Ji 수정 3번과 메인 세션 완성 3번**이 오갔고, 마지막에 원어민 검토 7곳과 Ji 답 2곳으로 끝났다. 걸린 시간은 2026-12-13 17:57 ~ 21:32, 약 3.5시간이다.
- **"총동원" 지시(18:36)가 갈림길이었다.** 그 전에는 가이드 셋과 기준 대사 두 편만 보고 Ji 메모를 "번역"하려 했다. 지시 뒤에는 같은 내용을 Ji가 다른 자리에서 어떻게 말했는지(Ji_draft, outline_ji, raw)를 먼저 찾고, 고칠 문장마다 Ji 자신의 옛 표현으로 되돌리는 쪽으로 바뀌었다.
- **약점도 그 자리에서 나왔다.** 자료를 다 읽기 전에 쓰기 시작해서 1부 문장을 끊었다가 되돌렸다. 단어 수도 확인 안 한 숫자를 적었다. 둘 다 advisor 점검 뒤에 고쳤다.
- Ji 판정과 맞대 보면 메인 세션 완성본의 예측 적중은 약 69%였다(맞음 5, 부분 1, 틀림 2).

---

## 1. 전체 흐름

```mermaid
flowchart TD
    subgraph PRE["앞선 맥락 (12-08 ~ 12-13 오후)"]
        A1["outline v1 (12-08) → v2 Ji 확인 (12-09)"]
        A2["메인 세션 draft v1 session (12-09)"]
        A3["12-12 session v1을 _archive로, Brian/dwight 체계로 새로 씀<br/>dwight v1·v2, Brian v1·v2, Brian 수정본"]
        A4["12-13 오후 Brian 호출 2, Brian 자료 임시 인덱스"]
        A1 --> A2 --> A3 --> A4
    end

    A4 --> B0["Ji가 session v1을 다시 꺼내 직접 고침<br/>= ji판 (Ji 1차, 한국어 메모 포함)"]

    B0 --> G["17:57 grilling 요청<br/>목적: Brian 보고 냉철 분석의 재료 + Brian에게 넘길 데이터"]
    G --> G1["Round 1~4 (17:58~18:30)<br/>정답지로 쓰기, 원본 보존, 닫 vs dad,<br/>전 판은 Ji가 열라고 할 때만 + 레슨 폴더 인덱스,<br/>인사는 Ji 지정 레슨만, ji_edit 먼저 → outline"]
    G1 --> C1["18:31 Ji: 메인 세션 완성본으로 Brian과 퀄리티 경쟁"]
    C1 --> C2["18:34 Ji: 판단 기록 남겨<br/>(대사 주석 + 셀프 피드백 파일)"]
    C2 --> X["18:36 Ji: vault 모든 자료와 맥락 파악,<br/>힘껏 총동원, 최대 퀄리티. 다시 접근"]
    X --> X1["18:39 Ji: 읽은 자료로 무엇을 개선할 수 있는지도"]
    X1 --> X2["18:40 Ji: 개선 대상은 자료가 아니라 대사 퀄리티"]
    X2 --> W1["18:42 완성본 작성<br/>18:45 작업기록 작성"]
    W1 --> R1["advisor 점검 → 보강 (18:47~18:50)"]
    R1 --> S1["18:50 Ji에게 보고"]

    S1 --> J2["19:46 Ji 2차 (v10_ji_02)<br/>Ji 1차 + 완성본 문장 골라 가져옴"]
    J2 --> W2["19:50 v2 완성본<br/>Ji 한국어 6부 메모를 영어로, 문법만"]
    W2 --> J3["20:09~20:15 Ji 3차 (v12_ji_03)"]
    J3 --> N["20:11 원어민 검토 (파일 안 고침)<br/>꼭 고칠 3, 선택 4, 주석 정리"]
    N --> F["20:15 Ji: 전부 고치고 최종본 확정<br/>→ Hangul-1_draft_FINAL.md"]
    F --> F2["21:32 Ji 답: Both 약 문장, ㅇ 화면 no sound<br/>remind 반영: outline v3, 레슨 계획, 가이드, 인덱스"]

    style X fill:#ffe9a8,stroke:#c99a00,stroke-width:3px
    style F fill:#cfeccf,stroke:#3a8a3a,stroke-width:2px
```

---

## 2. 핵심: "총동원" 지시를 받고 어떻게 일했나

### 2-1. 지시 직전과 직후의 차이

| | 지시 전 (18:31~18:35) | 지시 뒤 (18:36~18:50) |
|---|---|---|
| 읽은 것 | 가이드 셋(production_guide_v3, 대사_guide_v3, revision_guide_v1), grilling 결정, Ji 원본, 기준 대사 1-1 FINAL, 1-2 v9 ji판, 실례집 앞부분, humanizer | 위에 더해 Ji 판단의 원자료(outline v2, 레슨 계획, outline_ji, Ji_draft, Miss Vicky raw, Hangul-2 outline_ji), Brian 호출 1 보고, dwight 보고 둘, v4_dwight_03와 v7_brian_04의 대사 |
| 일하는 방식 | Ji 메모를 영어로 옮기고, 걸리는 영어를 가이드 기준으로 고친다 | 고칠 자리마다 "Ji가 이 내용을 다른 데서 뭐라고 했나"를 먼저 찾는다. 있으면 Ji의 옛 말로 되돌리고, 없으면 그때 가이드로 고친다 |
| 판단 근거 | 가이드 원칙 | Ji의 말 > 사실 > Brian·dwight가 이미 짚은 문제 > 가이드 원칙 |
| 기록 | 없음 | 대사 문단마다 의도/근거/완성 주석, 별도 작업기록(판단표, 자료별 기여, 예측) |

### 2-2. 지시 뒤 작업 순서 (transcript 순서 그대로)

```mermaid
flowchart TD
    X["18:36 총동원 지시"] --> P1

    subgraph P1["1단계: Ji 판단의 원자료 (18:37)"]
        direction TB
        r1["outline v2<br/>Ji가 바꾼 논리 9곳의 기준선"]
        r2["레슨 계획 Hangul-1 항목<br/>레슨 사이 약속, Romanization 규칙"]
        r3["raw 폴더 목록 → outline_ji 전체"]
        r4["Ji_draft 1~60행<br/>Ji 본래 단어 찾기"]
        r5["Miss Vicky raw 20~40행<br/>unreleased 정의, 약/yag"]
        r6["Hangul 전체 outline_ji에서 dad grep<br/>Hangul-2의 Ji 말 발견"]
        r1 --> r2 --> r3 --> r4 --> r5 --> r6
    end

    P1 --> P2

    subgraph P2["2단계: Brian·dwight가 이미 본 것 (18:37~18:40)"]
        direction TB
        b1["Brian 호출 1 보고<br/>Ji가 '둔다'고 한 문장, 글자 이름 문제"]
        b2["dwight 보고 v1·v2<br/>판단 근거가 자리마다 있음"]
        b3["dwight v2, Brian v2 대사를<br/>스크립트로 대사만 뽑아 대조"]
        b1 --> b2 --> b3
    end

    I1["18:39 Ji: 읽은 자료로 개선점까지"] -.-> P2
    I2["18:40 Ji: 개선 대상은 대사 퀄리티"] -.-> W

    P2 --> W["3단계: 쓰기 (18:42~18:45)<br/>완성본 → 단어 수 스크립트 → 작업기록"]
    W --> AD["advisor 점검<br/>읽기 빈칸은 규칙 위반, P1 확신도 모순,<br/>'겹침 없음' 주장 미확인"]
    AD --> P4

    subgraph P4["4단계: 보강 (18:47~18:50)"]
        direction TB
        f1["대사_guide_v3 기준부 1~107행 확인<br/>(108행~은 작성 기록)"]
        f2["안 읽었던 기준 대사 2-1 conti v2"]
        f3["실례집 300~427행<br/>§6-1 Ji는 관계를 한 문장에 담는다"]
        f4["1부를 Ji 한 문장 구조로 되돌림<br/>they, as 두 낱말만 고침"]
        f5["레슨 계획 Hangul-3 대조<br/>one vowel sound 충돌 없음, romanization 추정 표시"]
        f6["완성본 vs dwight v2·Brian v2 문장 겹침 스크립트<br/>같은 문장 5개 중 1개가 Brian v2 유래, 주석에 밝힘"]
        f1 --> f2 --> f3 --> f4 --> f5 --> f6
    end

    P4 --> RP["18:50 보고<br/>완성본 + 작업기록, Q1·Q2"]

    style X fill:#ffe9a8,stroke:#c99a00,stroke-width:3px
    style AD fill:#f8d7d7,stroke:#b33
```

### 2-3. 자료가 대사의 어느 판단이 됐나

```mermaid
flowchart LR
    subgraph SRC["자료"]
        s1["Ji_draft (raw)"]
        s2["Hangul-2 outline_ji"]
        s3["Miss Vicky (raw)"]
        s4["Amira Slide 53"]
        s5["실례집"]
        s6["Brian 호출 1 보고"]
        s7["dwight 보고"]
        s8["1-1, 1-2, 2-1 대사"]
        s9["역사 사실"]
        s10["레슨 계획"]
    end

    subgraph DEC["완성본의 판단"]
        d1["spell → write,<br/>can really help 살림"]
        d2["닫: kind of drag out<br/>ㄹ: actually neither"]
        d3["unreleased = 내뱉기 직전에 멈춤,<br/>yag 예"]
        d4["Chrome 비유 화면 메모 되살림"]
        d5["neither ... doesn't 이중 부정 제거,<br/>1부 한 문장 구조로 되돌림"]
        d6["Ji가 둔다고 한 문장은 안 고침,<br/>글자 이름을 말로 안 읽음"]
        d7["at least one과 받침 충돌,<br/>toy/오이 대비 축 둘"]
        d8["끝인사, Summary 묶기,<br/>레슨 번호를 말로"]
        d9["1446 created → introduced"]
        d10["Romanization은 Hangul에서만,<br/>ㅇ 무음은 말하지 않음"]
    end

    s1 --> d1
    s2 --> d2
    s3 --> d3
    s4 --> d4
    s5 --> d5
    s6 --> d6
    s7 --> d7
    s8 --> d8
    s9 --> d9
    s10 --> d10
```

### 2-4. 총동원에서 일부러 안 연 것

- ji_intention: 가이드로 판단이 갈린 자리가 없어서 안 열었다([CLAUDE.md §1-1](<../../../../../../CLAUDE.md#1-1. 레슨 제작>) 2).
- Hangul-1 관련 worklog와 옛 conversation_log: 레슨 제작 세션은 직전 1~2개만 읽는다([CLAUDE.md §1-1](<../../../../../../CLAUDE.md#1-1. 레슨 제작>) 1).
- v2_dwight_02, v3_brian_01 대사, Brian 호출 2 html, 판정사례표 본문: 비교에는 v2 판들로 충분하다고 봤다. 판정사례표의 "틀림" 자리는 읽었어야 했다(작업기록 §7-6).

---

## 3. 총동원의 결과: Ji가 받은 것과 되돌린 것

Ji 2차(19:46)는 Ji 1차 파일에서 출발해 완성본 문장을 골라 가져왔다. 작업기록 §6 예측과 맞댄 결과다.

```mermaid
pie title 완성본 예측 적중 (Ji 2차 기준)
    "맞음 (P1, P2, P5, P6, P8)" : 5
    "부분 (P4)" : 1
    "틀림 (P3, P7)" : 2
```

| 결과 | 자리 | 무엇을 배웠나 |
|---|---|---|
| 받음 | 이중 부정 제거("neither one really captures"), "as they were" → "because Chinese characters", "will definitely really help" → "can really help"(Ji_draft에서 찾은 Ji의 옛 말) | 논리 오류와 Ji 자신의 옛 표현은 Ji가 그대로 받는다 |
| 안 받음 | although ... but 중복 | Ji 2차는 그대로 뒀다. v11_ji_edit_02에서 문법 오류로 다시 고쳤다 |
| 되돌림 | ㄱ 이름을 말로 읽지 않기(P3) | Ji는 화면에 글자가 있으면 이름을 읽어도 된다고 본다. 근거가 Brian 보고와 가이드였지 Ji의 말이 아니었다 |
| 되돌림 | 1446 "introduced"(P7) | Ji는 2차에서 "created in 1446"으로 두고, 3차에서 직접 1443으로 바꿨다. 사실을 고치는 방향은 맞았지만 고치는 방법은 Ji가 골랐다 |
| 되돌림 | 쉼표 정리 두 번 | Ji의 쉼표는 문법이 아니라 말할 때 쉬는 자리다 |
| 늦게 받음 | spell → write | Ji 2·3차에서는 spell을 뒀고, FINAL 원어민 검토에서 받았다 |

---

## 4. 총동원 뒤 단계 (Ji 2차 → FINAL)

```mermaid
sequenceDiagram
    participant Ji
    participant M as 메인 세션
    Ji->>M: 19:46 Ji 2차 (v10_ji_02)
    M->>M: Ji 1차·완성본과 diff, Ji가 안 받은 문장 확인
    M->>Ji: 19:50 v2 완성본 (Ji 한국어 메모 영어로, 문법만, Ji 문장은 다시 안 고침)
    Ji->>M: 20:09 Ji 3차 (v12_ji_03), 원어민 입장 검토 요청
    M->>M: 대사_guide 기준 원어민 귀로 문장마다 점검
    M->>Ji: 20:11 꼭 고칠 3, 선택 4, 주석 정리 (파일 안 고침)
    Ji->>Ji: 20:15 Summary에서 starting 지움
    Ji->>M: 20:15 전부 고치고 최종본 확정
    M->>M: v3 다시 읽음, 빈칸을 beginning으로, 7곳 반영, 단어 수 스크립트
    M->>Ji: FINAL (996단어) + 남은 것 3개
    Ji->>M: 21:32 Both 약 OK, ㅇ은 화면만, Brian은 다시 접근
    M->>Ji: FINAL 994단어, outline v3, 레슨 계획, 가이드, 인덱스
```

v11_ji_edit_02부터 일하는 방식을 바꿨다. Ji가 완성본에서 받지 않고 자기 문장으로 둔 곳은 다시 고치지 않았다. 고친 것은 Ji가 한국어로 쓴 자리, 문법 오류, 화면 메모 형식뿐이다. 1차 완성본에서 Ji가 되돌린 패턴(쉼표, 글자 이름, 끊은 문장)을 반복하지 않으려고 그렇게 했다.

---

## 5. 돌아보면

**총동원에서 잘 된 것**
- Ji가 쓴 말을 Ji의 다른 기록에서 끌어와 고쳐서, 내 말로 바꾼 자리가 적었다. Ji 2차가 가져간 "can really help"가 그 예다(Ji_draft 23행).
- 사실(1446), 논리(이중 부정)를 잡았다. 학생이 모르는 글자 이름(ㄱ, ㄷ, ㄹ) 문제도 짚었지만, ㄱ은 Ji가 되돌렸다.
- 자리마다 전 문장과 이유를 주석으로 남겨, Ji가 골라 가져가거나 되돌리기 쉬웠다.

**총동원에서 잘못된 것**
- 순서. 자료를 다 읽기 전에 썼다. 2-1 conti와 실례집 뒷부분을 쓴 뒤에 읽고 1부를 되돌렸다. 대사_guide_v3 §3이 정한 순서를 어겼다.
- 확인 안 한 숫자. 첫 머리에 단어 수 1,083을 적었는데 스크립트로 세 보니 999였다.
- 비교 대상의 영향. v4_dwight_03, v7_brian_04를 쓰기 전에 읽어서, 완성본 한 문장이 v7_brian_04와 글자까지 같다. 퀄리티 경쟁이라면 이건 공정성 문제다. 주석에 밝혔다.
- Ji 목소리 표본을 먼저 만들지 않았다. 고칠 자리가 생길 때마다 Ji_draft를 찾아 들어갔다(작업기록 §7-2).

**다음에 총동원하라고 하면 이렇게 한다**
1. 쓰기 전에 다 읽는다: 기준 대사 세 편, 실례집 전체, 판정사례표의 "틀림" 자리.
2. Ji의 같은 주제 발화(Ji_draft, outline_ji, yt_md)를 레슨 전체 분량으로 먼저 읽어 목소리 표본을 만든다.
3. 비교 대상(다른 agent의 판)은 쓰고 난 뒤에 읽는다. 경쟁이면 더 그렇다.
4. Ji 문장은 끊지 않는다. 걸리는 낱말(지시어, 접속사)만 고친다. 쉼표는 Ji의 쉬는 자리다.
5. 숫자와 인용은 적기 전에 스크립트와 파일로 확인한다.
