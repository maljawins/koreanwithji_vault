# OmniRoute 작동 원리

> **한 줄 결론**: OmniRoute는 Ji의 컴퓨터 안에 설치하는 **AI 주문 대행 창구**다. Claude Code 같은 도구가 이 창구로 주문을 넣으면, OmniRoute가 여러 AI 회사 중 지금 받아 줄 수 있는 곳을 골라 주문을 넘긴다. 한 곳이 막히면 다음 곳으로 알아서 넘긴다.

- 읽는 시간: 약 7분
- 읽는 순서: 1 왜 → 2 무엇 → 3 어떻게 → 4 만약에 → 5 다시 한 번
- 이 문서가 가정한 Ji의 출발점: Claude Code는 매일 쓴다. 코드는 직접 쓰지 않는다. 그래서 Claude Code는 따로 설명하지 않고, 나머지 tech 용어는 모른다고 보고 설명한다.
- 설명에 쓴 비유: **배달앱**. 아래 표를 기억 안 해도 된다. 용어가 나올 때마다 괄호에 비유를 다시 붙였다.

| tech 용어 | 비유 |
|---|---|
| Claude Code 같은 코딩 도구 | 주문하는 손님 |
| OmniRoute | 내 집에 둔 배달앱 |
| provider | 식당 (AI 회사) |
| model | 메뉴 (그 회사의 AI 모델) |
| token | 글자 조각 (AI 요금을 세는 단위) |

---

## 1. 왜 필요한가 (Why)

Claude Code로 작업하다가 "사용량 한도에 도달했다"는 메시지 때문에 손을 놓고 기다린 적이 있다면, 그게 OmniRoute가 풀려는 문제다.

멈추는 이유는 하나다. 보통 Claude Code는 provider(식당) 한 곳, Anthropic에만 주문을 넣는다. 그 한 곳의 한도가 차면 작업이 멈춘다.

OmniRoute README의 "Why OmniRoute?"가 내세우는 해결은 셋이다.

| 문제 | OmniRoute의 답 |
|---|---|
| 한 provider(식당)의 한도가 차면 작업이 멈춘다 | 다음 provider(식당)로 자동으로 넘긴다 |
| provider(식당)마다 가입, 설정, 사용량 화면이 따로다 | 창구 하나, 관리 화면 하나로 모은다 |
| token(글자 조각)이 많이 나가서 돈이 든다 | 주문서를 줄여서 보내고, 싼 곳을 먼저 시도한다 |

---

## 2. 무엇인가 (What)

**배달앱이다. 단, 회사 서버가 아니라 Ji의 컴퓨터 안에서 돈다.**

```mermaid
flowchart LR
    subgraph PC["Ji의 컴퓨터 안"]
        A["Claude Code<br>(손님)"] -->|"주문"| B["OmniRoute<br>(배달앱)"]
    end
    B -->|"1순위"| C["Anthropic<br>(식당 A)"]
    B -.->|"막히면"| D["다른 AI 회사<br>(식당 B)"]
    B -.->|"또 막히면"| E["무료 AI 회사<br>(식당 C)"]
```

알아 둘 사실 셋:

1. **provider(식당)는 412곳이 등록돼 있다** (README 기준). Anthropic, OpenAI, Google 같은 큰 곳과 무료로 쓸 수 있는 곳이 섞여 있다.
2. **provider(식당) 가입은 Ji가 직접 한다.** OmniRoute가 공짜 token(글자 조각)을 주는 게 아니다. README 원문: "These are third-party free tiers, not a token grant from OmniRoute."
3. **무료, 오픈소스다.** MIT license(누구나 가져다 쓰고 고쳐도 되는 허락서).

용어 넷:

| 용어 | 비유 | 뜻 |
|---|---|---|
| endpoint | 주문 창구 주소 | 도구가 주문을 보내는 주소. OmniRoute는 `http://localhost:20128/v1` |
| API key | 회원카드 | 이 창구를 써도 되는 사람인지 확인하는 비밀 문자열 |
| combo | 단골 식당 순서표 | 어느 provider(식당)에 먼저 주문하고, 막히면 어디로 갈지 적은 목록 |
| dashboard | 관리 화면 | 브라우저로 여는 설정 화면. provider(식당) 연결, API key(회원카드) 발급, 남은 한도 확인 |

`localhost`는 "이 컴퓨터 자신"이라는 뜻이다. 그래서 endpoint(주문 창구 주소)가 인터넷 어딘가가 아니라 Ji의 컴퓨터 안을 가리킨다.

---

## 3. 어떻게 작동하는가 (How)

### 3-1. 주문 한 건이 지나가는 길

```mermaid
flowchart TD
    S1["1. 주문<br>Claude Code가 창구 주소로 요청을 보냄"] --> S2{"2. 회원카드 확인<br>API key가 맞나?"}
    S2 -->|"아니오"| X["거절"]
    S2 -->|"예"| S3["3. 식당 고르기<br>auto 또는 combo 규칙으로"]
    S3 --> S4["4. 주문서 줄이기<br>압축이 켜져 있을 때만"]
    S4 --> S5["5. 식당에 전달<br>대화 내용이 이 식당으로 감"]
    S5 --> Q{"성공?"}
    Q -->|"예"| R["답을 Claude Code에 돌려줌"]
    Q -->|"아니오<br>한도 초과, 고장, 거절"| S3
```

1. **주문**: Claude Code가 OmniRoute의 endpoint(주문 창구 주소)로 요청을 보낸다. 요청에는 OmniRoute API key(회원카드)가 붙어 있다.
2. **식당 고르기**: 요청의 model(메뉴) 칸에 `auto` 또는 Ji가 만든 combo(단골 식당 순서표) 이름이 적혀 있다. OmniRoute는 그 규칙대로 첫 provider(식당)를 고른다.
3. **주문서 줄이기**: compression(주문서 요약)이 켜져 있으면 보내기 전에 주문서를 줄인다. 코드, 인터넷 주소, 정해진 형식의 데이터는 건드리지 않는다고 README에 적혀 있다.
4. **전달**: 고른 provider(식당)에 주문을 넘긴다. 이때 **Ji의 대화 내용이 그 provider(식당)로 간다.**
5. **실패하면 다음 식당, 성공하면 답 돌려주기**: 한도 초과, 고장, 거절이면 2번으로 돌아가 다음 provider(식당)를 고른다. 성공하면 답을 Claude Code에 돌려준다.

5번의 "답 돌려주기" 경로는 README에 따로 설명된 곳을 찾지 못했다. 답에 OmniRoute가 붙이는 표시(`X-OmniRoute-Compression`)가 있어서 답도 OmniRoute를 거쳐 돌아온다고 판단했다(추정).

### 3-2. 식당 고르는 규칙

두 가지 방법이 있다.

- **`auto`로 맡기기**: OmniRoute가 연결된 provider(식당)들로 즉석 combo(단골 식당 순서표)를 만들고, 16가지 기준으로 점수를 매겨 고른다. 기준 예: 남은 한도, provider(식당) 상태, 가격, 속도.
- **combo(단골 식당 순서표)를 직접 만들기**: 이름, provider(식당) 목록, 고르는 규칙을 정한다. 규칙은 22가지다. 대표 셋:

| 규칙 이름 | 하는 일 |
|---|---|
| `fill-first` | 첫 provider(식당)의 한도를 다 쓰거나 고장 날 때까지 거기만 쓴다 |
| `priority` | Ji가 정한 순서대로 시도한다 |
| `cost-optimized` | 메뉴판 가격이 싼 곳부터 시도한다. 실제 요금은 다를 수 있다고 README가 밝힌다 |

### 3-3. 막혔을 때 넘어가는 순서

README의 그림은 4단으로 내려간다.

```mermaid
flowchart LR
    T1["Tier 1<br>구독 요금제<br>(월정액 회원)"] -->|"한도 차면"| T2["Tier 2<br>API key 결제<br>(쓴 만큼 냄)"]
    T2 -->|"막히면"| T3["Tier 3<br>싼 곳"]
    T3 -->|"막히면"| T4["Tier 4<br>무료"]
```

이미 돈을 낸 구독부터 쓰고, 그다음 쓴 만큼 내는 결제, 그다음 싼 곳, 마지막에 무료로 내려간다.

### 3-4. 고장 대처 3단

어디가 막혔느냐에 따라 막는 범위가 다르다. 메뉴 하나가 막혔다고 식당 전체를 버리지 않는다.

| 무엇이 막혔나 | 비유 | OmniRoute가 하는 일 |
|---|---|---|
| provider(식당) 전체 | 식당이 문을 닫음 | **circuit breaker**(영업중지 표지판): 8번(로그인 방식 연결) 또는 12번(API key 연결) 연속 고장이면 그 provider(식당)를 건너뛴다. 60초나 30초 뒤 한 번 찔러 보고 다시 연다 |
| API key(회원카드) 하나 | 그 카드만 한도 초과 | **cooldown**(잠깐 쉬게 하기): 그 연결만 3~5초부터 점점 길게 쉬게 한다. 같은 provider(식당)의 다른 카드는 계속 쓴다 |
| model(메뉴) 하나 | 그 메뉴만 거절 | **model lockout**(그 메뉴만 품절 처리): 그 연결에서 그 메뉴만 막는다. 다른 메뉴는 계속 쓴다 |

정지, 만료, 잔액 없음은 자동으로 풀리지 않는다. Ji가 직접 고쳐야 한다.

### 3-5. 주문서 줄이기 (compression)

- 줄이는 엔진(도구) 13개가 순서대로 돈다. 기본 조합은 RTK(도구 실행 결과에서 필요 없는 줄 거르기) → Caveman(문장을 짧게 바꾸기)이다.
- README의 예: 69 token(글자 조각) 문장을 19 token(글자 조각)으로 줄였다. README 표현은 "같은 답, 72% 감소".
- 미리 정한 단계별 절약률(README가 스스로 잰 숫자): Lite 약 15%, Standard 약 30%, Aggressive 약 50%, Ultra 약 75%, Stacked 78~95%.

---

## 4. 만약에 (What if): Ji가 판단할 때 볼 것

### 4-1. 쓰면 vs 안 쓰면

| | OmniRoute를 쓰면 | 지금처럼 안 쓰면 |
|---|---|---|
| 한도가 찼을 때 | 다른 provider(식당)로 넘어가 작업이 이어진다 | 한도가 풀릴 때까지 기다린다 |
| 대화 내용이 가는 곳 | 그때 고른 provider(식당). 여러 회사로 나뉠 수 있다 | Anthropic 한 곳 |
| 답의 품질 | provider(식당)와 model(메뉴)이 바뀌면 답의 수준도 바뀐다(추정) | 늘 같은 model(메뉴) |
| 관리할 것 | OmniRoute 설치, provider(식당)별 가입, API key(회원카드) | 없음 |
| 비용 | 무료 provider(식당)를 섞으면 줄어들 수 있다 | 지금 요금 그대로 |

### 4-2. 따져 볼 위험 다섯

1. **무료 숫자의 함정**: README 제목의 "약 11.7B token(글자 조각)/월"은 끝난 행사까지 catalog(목록)의 모든 줄을 더한 값이다. 같은 한도를 한 번씩만 세면 약 111M/월이다(README 각주, 목록 점검일 2026-12-04). 실제로 기대할 숫자는 뒤쪽이다.
2. **대화 내용이 가는 곳**: 대화는 그때 고른 provider(식당)로 간다. README 원문: "Each provider sets its own limits, availability and terms." 즉 데이터를 어떻게 다루는지는 provider(식당)마다 다르다. 내가 읽은 README 범위에는 OmniRoute가 그걸 보증한다는 문구가 없었다.
3. **약관 문제**: README는 `tos: avoid`(약관상 피하라) 표시가 붙은 provider(식당), 예를 들어 Kiro를 자동 선택에서 뺀다고 적는다. 또 "AI 차단"을 푸는 우회 기능(3단 proxy, TLS stealth)을 장점으로 내세운다. 일부 경로는 AI 회사 약관과 부딪힐 수 있다는 신호로 읽힌다(추정, 법적 판단 아님).
4. **Claude Code에 연결하는 방식이 둘이다.**
   - `omniroute run claude`: 실행할 때만 연결한다. 파일에 아무것도 안 쓴다(README).
   - `omniroute configure claude`: `~/.claude/settings.json`(Claude Code의 전체 설정 파일, 모든 프로젝트에 적용)을 고친다. 되돌리려면 그 파일을 다시 고쳐야 한다.
5. **압축 품질**: 절약률과 "정확도 손실 없음"은 OmniRoute가 스스로 잰 결과다. 문장을 짧게 바꾸는 엔진은 섬세한 지시문의 뉘앙스도 줄일 수 있다(추정).

---

## 5. 다시 한 번 (정리)

- **왜**: Claude Code가 provider(식당) 한 곳에만 기대면, 그 한도가 찰 때 작업이 멈춘다.
- **무엇**: OmniRoute는 Ji의 컴퓨터 안에 두는 배달앱이다. 주문 창구 하나로 provider(식당) 412곳에 연결된다.
- **어떻게**: 주문 → API key(회원카드) 확인 → 규칙으로 provider(식당) 고르기 → 주문서 줄이기 → 전달 → 막히면 다음 provider(식당).
- **만약에**: 작업은 안 멈추지만, 대화 내용이 여러 회사로 갈 수 있고, 무료 숫자는 실제로 약 111M/월이며, 일부 경로는 약관 문제가 있을 수 있다.

**다음 할 일 (2분)**: 4-1 표 한 장만 보고, 써 볼지 말지 Ji 생각을 한 줄로 적는다.

---

<sub>출처: [cheaper-inference/omniroute](https://github.com/cheaper-inference/omniroute) README(main branch, 2026-12-11 읽음). 숫자는 README 기준이고, release/v3.8.56 branch의 GitHub 첫 화면은 provider 423곳으로 다르게 적혀 있다. 숫자는 날마다 바뀐다고 README가 밝힌다. docs 폴더의 세부 문서는 읽지 않았다. 설명 구성: 4MAT([05_teaching/4MAT/](../05_teaching/4MAT/))의 Why → What → How → What if 순서와 CLEAR([05_teaching/CLEAR/](../05_teaching/CLEAR/))의 Calibrate(출발점), Link(배달앱 비유), Envision(그림), Abstraction(한 줄 결론), Repeat(5절).</sub>


## 6. 스위치: OmniRoute 끄고 켜기

```mermaid
flowchart LR
    J["Ji<br>바탕화면 아이콘 클릭"] --> S["스위치 프로그램<br>(화면 뒤 일꾼)"]
    S --> H["스위치 화면<br>(브라우저)"]
    H -->|"버튼 1"| O["OmniRoute 켜기/끄기"]
    H -->|"버튼 2"| C["vault 연결 설정<br>두 줄 넣기/빼기"]
```

**쓰는 법**
1. 바탕화면의 **OmniRoute 스위치** 아이콘을 누른다. 브라우저에 스위치 화면이 열린다.
2. 맨 위 표에서 노란 줄이 지금 상태다. 빨간 줄이면 위험한 상태(OmniRoute 꺼짐 + 연결 켜짐)다.
3. 버튼을 누르면 켜지고, 한 번 더 누르면 꺼진다.
   - **OmniRoute 프로그램**: 배달앱 자체를 켜고 끈다. 켜는 데 최대 1분.
   - **연결 설정**: vault의 Claude Code가 OmniRoute로 주문을 보내게 한다. 바꾼 뒤에는 VS Code를 완전히 닫았다가 다시 연다(Claude Code는 설정을 시작할 때 한 번만 읽는다).
4. 다 쓰면 **스위치 프로그램 닫기**를 누른다. OmniRoute와 연결 설정은 그 상태 그대로 남는다.

Claude Code가 응답하지 않으면: 스위치를 열고 OmniRoute 프로그램을 켜거나, 연결 설정을 끄고 VS Code를 다시 시작한다. 스위치는 Claude Code와 따로 돌아서 이때도 열린다.

**파일 위치** (vault 밖, GitHub 백업에 섞이지 않게)

| 파일 | 하는 일 |
|---|---|
| `C:\tools\omniroute\switch\server.js` | 스위치 프로그램(화면 뒤 일꾼). 주소 `http://127.0.0.1:20199`, 이 컴퓨터에서만 열린다 |
| `C:\tools\omniroute\switch\index.html` | 스위치 화면 |
| `C:\tools\omniroute\switch\launch.vbs` | 바탕화면 아이콘이 여는 실행기. 검은 창 없이 켠다 |
| `C:\tools\omniroute\switch\key.txt` | OmniRoute API key(회원카드) 보관. 처음 연결을 켤 때 화면에서 넣으면 생긴다 |
| `C:\tools\omniroute\switch\backup\` | 연결 설정을 바꾸기 전 `settings.local.json` 사본. 최근 20개 |

연결 설정이 고치는 곳은 vault의 [.claude/settings.local.json](../.claude/settings.local.json)의 `env` 안 두 줄(`ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN`)뿐이다. 그 파일의 다른 내용(권한, 플러그인)은 그대로 둔다.
