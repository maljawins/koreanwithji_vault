# OmniRoute provider 조사 정리

> 2026-12-11 조사, 같은 날 시험 결과와 combo 구성 반영. OmniRoute에 어떤 provider를 연결할지 고르기 위한 자료다.
> 기준: **무료**, **공식 창구(API key)**, **Claude Code를 돌릴 만큼의 무료 양**, **약관 문제 없음**.
> 작동 원리는 [omniroute.md](omniroute.md)에 있다.

---

## 1. 결론

| 구분 | provider |
|---|---|
| 연결되어 combo에 쓰는 곳 | NVIDIA, Groq, Cloudflare, OpenRouter, Gemini, Z.AI, Ollama(로컬) |
| 연결됐지만 쓰지 않는 곳 | Mistral(무료 API 종료), DeepSeek(무료 토큰 지급 종료, Ji가 라우팅 해제) |
| combo 구성 | 11장 |
| 확인하면 추가 가능 | xkiro, Kilo Gateway, SEA-LION, TokenHarbor, AgentRouter |
| 쓰지 않음 | 다른 회사 로그인을 빌려 쓰는 곳 전부 (Claude, ChatGPT, Codex, Cursor, Copilot, Kiro, Antigravity 등) |

---

## 2. "160+ providers"의 실제

README의 "160+"는 홍보 문구다. Ji 컴퓨터에 설치된 OmniRoute(3.8.55) 목록을 직접 세면 **407개**(폐기 6 포함)다.

| 종류 | 개수 (무료 표시) | 뜻 | 판단 |
|---|---|---|---|
| API key | 272 (106) | 회사가 공식으로 열어 둔 창구 | **여기서만 고른다** |
| OAuth | 31 (5) | 다른 회사 구독 로그인을 빌려 씀 | 제외 (3장) |
| 웹 쿠키 | 35 (8) | 웹 채팅 화면을 브라우저 로그인으로 자동 조작 | 제외. 자동 접속 금지 약관이 대부분 |
| key 없음 | 9 (4) | 다른 회사 코딩 도구의 접속을 빌려 쓰는 곳이 대부분 | 제외 |
| 내 컴퓨터(로컬) | 15 | Ollama, LM Studio처럼 내 PC에서 돌림 | 무료, 약관 문제 없음. 성능은 PC 사양에 달림 (7장) |
| 검색, 음성, 기타 | 39 | 채팅 모델이 아님 | 해당 없음 |
| 폐기 | 6 | 더 이상 안 씀 | 제외 |

---

## 3. 구독 로그인(OAuth)을 쓰지 않는 이유

OmniRoute에 연결 칸이 있다는 것은 연결할 수 있다는 뜻일 뿐이다. 써도 되는지는 각 회사 약관이 정한다.

Anthropic 공식 문서([Claude Code legal and compliance](https://code.claude.com/docs/en/legal-and-compliance))의 내용:
- 구독 로그인은 Claude Code와 Anthropic 자체 앱용이다.
- 다른 도구가 Claude 로그인 정보를 보관하거나 중간에서 대신 쓰는 것을 허락하지 않는다.
- 다른 도구에서 Claude를 쓰려면 API key(별도 결제)를 써야 한다.
- 미리 알리지 않고 제재할 수 있다.

OmniRoute의 `claude` 칸은 로그인 정보를 OmniRoute가 보관하고 대신 요청하는 방식이라 금지에 해당한다.
Google 로그인을 빌려 쓰는 Antigravity(`agy`)도 OmniRoute 공식 문서가 직접 "피함(avoid)"으로 표시했다.

---

## 4. 무료 API key 106곳을 거른 과정

**거름 1. 공식 문서가 무료를 확인한 곳만: 50곳.**
나머지 약 50곳은 공식 문서에 설명이 없는 중계업체라 무료 여부와 약관을 확인할 수 없다.

**거름 2. 끝났거나 한 번만 주는 곳.**
- 무료 종료: Mistral, Nara, Navy, Gitlawb, Hugging Face, Together, Chutes, Kluster, Ollama Cloud 등 (대부분 2026-11 정리)
- 한 번만 줌: DeepSeek, LongCat, BytePlus, Scaleway, Vertex(카드 필요), Cerebras(카드 필요), AI21(피함) 등

**거름 3. Claude Code를 돌릴 만큼의 양인가.**
실측(2026-12-11 Ji의 테스트 세션): 요청 36번에 227만 토큰, **요청 한 번에 평균 약 6.3만 토큰**.
Claude Code는 질문할 때마다 CLAUDE.md와 지금까지의 대화를 통째로 다시 보내기 때문이다.

| 무료 양 | Claude Code 요청 횟수 | 해당 provider |
|---|---|---|
| 한 달 100만~700만 토큰 | 한 달 20~110번. 하루도 못 버팀 | Plugsky, Zylo, Requesty, Routeway, Meldport, Septor, Kenari, Cohere, SambaNova 등 약 20곳 |
| 한 달 1,500만~2,400만 토큰 | 한 달 240~380번 | Groq, Cloudflare, xkiro |
| 한도 없음 또는 매일 다시 채워짐 | 넉넉함 | NVIDIA(하루 1만 번), Gemini, Z.AI |
| 한 번 500만 토큰 | 약 80번 | DeepSeek (30일). 2026-12-11 가입 때 지급되지 않음(5장) |

---

## 5. 2026-12-11 추가한 provider

| provider | OmniRoute id | 가입 | 결과 | 약관 |
|---|---|---|---|---|
| Gemini | `gemini` | aistudio.google.com | 무료로 쓰는 것: 3.8 Flash, 3.7 Flash, 3.1 Flash Lite. 짧은 답에도 45~85초로 느리고 가끔 과부하(503). 2.5 Flash와 4 Argon은 신규 사용자 불가, 3.1 Pro는 요청하면 OmniRoute가 다른 모델로 바꿔 답함(무료 아님 추정) | 주의 (사업용 개발자 대상) |
| Z.AI | `zai` | z.ai/model-api | 무료 GLM 4.7 Flash는 Z.AI 서버 과부하(529)로 아직 시험 못 함. GLM 5.3 Flash는 무료인지 미확인. GLM 5.3, 5.2, 4.7 등은 유료 | ok |
| DeepSeek | `deepseek` | platform.deepseek.com | 무료 토큰을 더 이상 주지 않음(잔액 부족 402). Ji가 라우팅 해제 | 주의 |

**Z.AI 주의**
- OmniRoute 목록에서 `zai`를 고른다. `glm`(GLM Coding)과 `glm-cn`은 유료 코딩 구독용이다.
- 유료 모델에 요청이 가서 "잔액 부족"을 받으면, OmniRoute가 Z.AI 연결 전체를 "할당량 소진"으로 잠근다. 그러면 무료 Flash까지 막힌다. 대시보드에는 "내일 리셋 또는 충전"으로 보인다.
- 잠금 푸는 법: 연결을 한 번 껐다 켠다(`omniroute providers edit zai --inactive`, 그다음 `--active`).
- 그래서 combo에는 Z.AI의 Flash 모델만 넣는다.

---

## 6. 처음부터 연결돼 있던 provider

| provider | 무료로 쓰는 모델 (2026-12-11 시험 통과) | 메모 |
|---|---|---|
| NVIDIA | Kimi K3.1 Pro, Nemotron 3 Ultra, Nemotron 3.5 Super, Nemotron 3.5 Lightning, Nemotron 3 Nano Omni, Step 5 Preview, Laguna XS 2.1 | 약관상 시제품·평가용만 허용. 하루 1만 번, 분당 40번. Gemma 4 31B, GPT-OSS 20B 등 4개는 2026-11 서비스 종료 |
| Groq | GPT-OSS 120B, GPT-OSS 20B, Qwen 3.8 27B, ALLaM 2 7B | 짧은 답만 됨. Claude Code 요청은 실패(12장) |
| Cloudflare | GLM 4.7 Flash, Gemma 4 26B, Mistral Small 3.1, Llama 3.3 70B, Qwen 2.5 Coder 32B, Mistral 7B | 한 달 약 2,300만 토큰. Llama, Qwen Coder, Mistral 7B는 문맥이 짧음 |
| OpenRouter | Nemotron 3 Ultra, Nemotron 3.5 Super, Nemotron 3.5 Lightning, Gemma 4 26B, Flint 1.1 (모두 `:free`) | 하루 50번. 다른 `:free` 5개는 목록에 없음 |
| Mistral | 없음 | 2026-11-23 무료 API 종료. combo에서 뺌 |
| Ollama (로컬) | 7장 | 2026-12-11 추가 |

---

## 7. 로컬 Ollama 모델 (Ji PC)

PC 사양: Intel i9-13900HX, RAM 32GB, NVIDIA RTX 4060 Laptop (그래픽 메모리 8GB).
OmniRoute 연결: `ollama-local`, 주소 `http://localhost:11434`.

| 모델 | 크기 | 도구 사용 | subagent 시험 | 판단 |
|---|---|---|---|---|
| gemma4:latest | 8.0B | 됨 | 통과 (17~23초) | combo에 넣음 |
| qwen3:latest | 8.2B | 됨 | 통과 (129초) | combo에 넣음 |
| mistral:latest | 7.2B | 됨 | **실패**. 파일을 안 읽고 답을 지어냄 | 제외 |
| granite4:latest | 3.4B | 됨 | **실패**. 답을 지어냄 | 제외 |
| gemma3:latest | 4.3B | **안 됨** | **실패**. 도구 오류 | 제외 |
| Phi3:latest | 3.8B | **안 됨** | 시험 안 함 (짧은 답도 메모리 부족) | 제외 |

- 도구 사용: Claude Code가 파일을 읽고 고치려면 모델이 "도구 호출"을 할 줄 알아야 한다. `ollama show`의 Capabilities 항목으로 확인했다.
- subagent 시험: OmniRoute에 연결한 별도 Claude Code가 subagent를 이 모델로 불러, 파일 하나를 읽고 그 안의 단어를 맞히게 했다.
- 답을 지어내는 모델은 combo에 넣지 않는다. 넣으면 가짜 결과가 나온다.
- 능력으로는 haiku급이지만, Ji 결정(2026-12-11)으로 세 combo 모두의 끝에 넣었다. 인터넷이 끊기거나 모든 무료 provider가 막혔을 때의 마지막 예비다.

---

## 8. 확인하면 추가할 수 있는 곳

| provider | 무료 양 | 좋은 점 | 걸리는 점 |
|---|---|---|---|
| xkiro | 한 달 약 1,500만, 모델 38개 | 양과 모델 수 | Kiro(피함)를 거쳐 가는 곳일 수 있음(추정) |
| Kilo Gateway | 한도 없음 | key 없이도 됨 | 위탁 업체가 요청을 기록하고 서비스 개선에 쓸 수 있다고 명시 |
| SEA-LION (`sealion`) | 한도 없음 | 약관 ok | 동남아 언어 특화, 영어 대사 품질 미지수(추정) |
| TokenHarbor | 한도 없음 | | 모델 2개, 정체 확인 필요 |
| AgentRouter | 매일 출석 $25 크레딧 | Claude Opus 5 점수 0.953 | 공개 약관 없는 중계업체. Claude 중계 자체가 3장 문제와 닿음 |
| Vertex AI | 체험 $300 한 번 | Gemini 4 Argon (0.97, 진짜 opus급) | Google Cloud 결제 정보(카드) 등록 필요. 유료 결정 보류 중 |

---

## 9. 쓰지 않는 곳 (순위가 높아도)

| provider | 순위 1위 모델 | 이유 |
|---|---|---|
| Antigravity CLI (`agy`) | Gemini 4 Carbon High | Google 로그인 빌려 쓰기, 공식 문서 "피함" |
| Devin CLI, Codex app server, Auggie, Z Code, MiniMax Code | Claude Opus 5, GPT-5.5 등 | key 없이 다른 회사 코딩 도구 접속을 빌려 씀, 공식 문서에 설명 없음 |
| Kiro, DuckDuckGo web, NLP Cloud, iFlytek, t3-web | | 공식 문서 "피함" |
| Qoder | Kimi K3 | IDE 전용, 공개 API 아님 |
| Cohere, SparkDesk | | 상업 사용 금지 |
| Logfare | Kimi K3, DeepSeek V4 Pro, GLM 5.2 | 모든 요청을 연구용으로 기록 |

---

## 10. 순위 점수 읽는 법

OmniRoute 대시보드의 Free Provider Rankings(Costs 메뉴)는 Arena 점수로 provider를 줄 세운다. 점수 범위는 0.4~0.98이다.
점수는 그 provider가 가진 **가장 좋은 모델**의 점수다. 무료 모델 점수가 아니다.
예: Gemini는 0.98로 1위지만 그 모델(Gemini 4 Carbon)은 유료이고, 무료로는 Flash만 받는다.

---

## 11. combo 구성 (2026-12-11, Ji 확정)

전략은 모두 priority다. 1번부터 시도하고 실패하면 다음 번호로 넘어간다.
등급은 모델 크기, 세대, Arena 점수, 시험 결과로 나눴다(추정).

**vault-opus (7개)**: 대형 최신 모델. 여러 단계 추론, 긴 문서, 도구를 이어 쓰는 작업. 메인 세션, Brian.

| 순서 | 모델 | provider |
|---|---|---|
| 1 | Kimi K3.1 Pro | NVIDIA |
| 2 | GLM 5.3 Flash (무료 여부 미확인) | Z.AI |
| 3 | Nemotron 3 Ultra 550B | NVIDIA |
| 4 | Nemotron 3 Ultra 550B `:free` | OpenRouter |
| 5 | Step 5 Preview | NVIDIA |
| 6 | gemma4 | Ollama 로컬 |
| 7 | qwen3 | Ollama 로컬 |

**vault-sonnet (11개)**: 1,000억 안팎이거나 최신 Flash. 품질과 속도의 균형. 문서 작업, 수정 반영, 조사 정리.

| 순서 | 모델 | provider |
|---|---|---|
| 1 | Gemini 3.8 Flash | Gemini |
| 2 | Nemotron 3.5 Super 120B | NVIDIA |
| 3 | Gemini 3.7 Flash | Gemini |
| 4 | GPT-OSS 120B | Groq |
| 5 | Nemotron 3.5 Super `:free` | OpenRouter |
| 6 | Qwen 3.8 27B | Groq |
| 7 | Gemma 4 26B | Cloudflare |
| 8 | Gemma 4 26B `:free` | OpenRouter |
| 9 | Flint 1.1 `:free` | OpenRouter |
| 10 | gemma4 | Ollama 로컬 |
| 11 | qwen3 | Ollama 로컬 |

**vault-haiku (15개)**: 소형이거나 옛 세대. 빠른 짧은 답, 파일 찾기, 요약, 기록.

| 순서 | 모델 | provider | subagent 시간 |
|---|---|---|---|
| 1 | Gemini 3.1 Flash Lite | Gemini | 40초 |
| 2 | GLM 4.7 Flash | Cloudflare | 22~40초 |
| 3 | GLM 4.7 Flash | Z.AI | 과부하로 시험 못 함 |
| 4 | Nemotron 3.5 Lightning | NVIDIA | 4초 |
| 5 | Nemotron 3 Nano Omni | NVIDIA | 4초 |
| 6 | Nemotron 3.5 Lightning `:free` | OpenRouter | 8초 |
| 7 | Mistral Small 3.1 24B | Cloudflare | 7초 |
| 8 | Laguna XS 2.1 | NVIDIA | 9초 |
| 9 | Llama 3.3 70B | Cloudflare | 49초 |
| 10 | Qwen 2.5 Coder 32B | Cloudflare | 77초 |
| 11 | gemma4 | Ollama 로컬 | 23초 |
| 12 | qwen3 | Ollama 로컬 | 129초 |
| 13 | GPT-OSS 20B | Groq | 실패 (12장) |
| 14 | ALLaM 2 7B | Groq | 실패 (12장) |
| 15 | Mistral 7B | Cloudflare | 실패 (12장) |

combo 확인(짧은 요청 1회): vault-opus는 Kimi K3.1 Pro가 5.6초, vault-sonnet은 1순위 Gemini를 건너뛰고 Nemotron 3.5 Super가 3.1초, vault-haiku는 Gemini 3.1 Flash Lite가 3.4초에 답했다.

빠진 모델과 이유:
- DeepSeek 전부: 무료 토큰 없음.
- Z.AI 유료 모델: 넣으면 Z.AI 연결 전체가 잠긴다(5장).
- Gemini Pro와 4 계열: 무료 아님.
- 서비스가 끝났거나 목록에 없는 모델: NVIDIA 4개, Groq 2개, OpenRouter 5개.
- Ollama mistral, granite4, gemma3, Phi3: 7장.

---

## 12. 실패 이유와 결정

| 모델 | 실패 이유 | 결정 |
|---|---|---|
| ALLaM 2 7B (Groq) | Groq 서버가 답 길이를 4096 토큰으로 제한한다. Claude Code는 더 길게 요청한다 | Groq 규칙이라 올릴 수 없다. Claude Code 쪽 상한(`CLAUDE_CODE_MAX_OUTPUT_TOKENS`)을 4096으로 낮추면 모든 모델의 답이 잘리므로 **그대로 둔다** (Ji 2026-12-11) |
| GPT-OSS 20B (Groq) | 요청이 너무 크다(413). Groq 무료판의 분당 토큰 한도로 추정 | 무료로는 해결 안 됨. combo 뒤쪽에 둔다. 실패해도 1초 안에 다음 순위로 넘어간다 |
| GPT-OSS 120B, Qwen 3.8 (Groq) | 짧은 답만 시험했다. Claude Code 요청은 같은 413이 날 가능성이 높다(추정) | sonnet 4번, 6번에 둔다 |
| Mistral 7B (Cloudflare) | 요청 약 1만 9,700 토큰이 모델 상한 1만 5천을 넘는다 | haiku 맨 끝 |

Claude Code 요청의 크기(실측): subagent 요청도 약 2만 토큰이다. 기본 지시문과 도구 설명서가 붙기 때문이다. 메인 세션은 평균 약 6.3만 토큰이다(4장).

---

## 출처

- Ji의 OmniRoute 3.8.55: `omniroute providers available --json`, `/api/free-provider-rankings` (2026-12-11 조회)
- [OmniRoute FREE_TIERS.md](https://github.com/cheaper-inference/omniroute/blob/main/docs/reference/FREE_TIERS.md) (2026-11-24 갱신, provider 표 2026-12-04)
- [OmniRoute FREE-TIERS-GUIDE.md](https://github.com/cheaper-inference/omniroute/blob/main/docs/getting-started/FREE-TIERS-GUIDE.md)
- [OmniRoute wiki: Free Provider Rankings](https://github.com/cheaper-inference/OmniRoute/wiki/Free-Provider-Rankings)
- [Claude Code legal and compliance](https://code.claude.com/docs/en/legal-and-compliance)
- 요청당 토큰 실측: 2026-12-11 Claude Code 테스트 세션 기록
