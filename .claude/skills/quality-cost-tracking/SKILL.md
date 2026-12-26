---
name: quality-cost-tracking
description: Korean With Ji 레슨의 draft와 conti 판마다 든 시간, 토큰, 금액, 모델을 실제 기록에서 세어 판 머리 칸(frontmatter)과 작성log.xlsx에 적는다. draft나 conti를 쓰거나 고치라는 지시를 받으면(세션이 dwight·Brian을 대행하거나, subagent를 부르거나, API로 받아 오거나, Ji와 같이 ji_edit·FINAL을 만들거나) Ji가 말하지 않아도 이 스킬을 같이 열고, 판이 저장될 때마다 바로 record를 돌린다. Ji가 "작성log 채워", "작성log", "비용", "토큰 얼마", "quality-cost-tracking"을 말할 때도 쓴다. 대사 내용의 기준은 담지 않는다.
---

# quality-cost-tracking: 판마다 퀄리티와 비용을 나란히

목적: Ji가 [작성log.xlsx](../../../02_product/02_course_creation/작성log.xlsx)에서 판마다 점수와 비용을 나란히 보고, 다음 판을 누구에게 어떤 모델과 effort로 맡길지 정하게 하는 것. 그래서 모든 행을 같은 기준으로 센다. 값을 손으로 세거나 어림해 적지 않는다.

## 할 일 하나: 판을 저장하면 바로 `record`

vault 맨 위에서 돌린다. 보고를 쓰기 전에, 판 하나마다 한 번이다.

| 누가 쓴 판 | 명령 (`P` = `.venv/Scripts/python.exe -I .claude/scripts/quality-cost-tracking.py`) |
|---|---|
| 이 세션(dwight·Brian 대행, ji_edit, conti) | `P record 판이름` |
| 이 세션이 부른 subagent | subagent가 끝나면 바로 `P record 판이름 --agent ID`. Claude Code는 Agent 도구가 돌려준 ID, Codex는 역할 이름 |
| API key로 불러 받아 온 글 | `P record 판이름 --usage 사용량.json` |
| Ji가 혼자 고친 판(`_ji_{NN}`) | 사본을 만들 때 `P record 판이름` |
| FINAL | 세션이 문장을 손봤으면 `--by 세션`, Ji가 고르거나 혼자 고쳤으면 `--by Ji` |

- 판을 또 고쳐 저장했으면 `record`를 또 돌린다. 여러 지시에 걸쳐 고친 판은 그 지시들만 더해진다. 고친 것 없이 두 번 돌려도 값은 같다.
- 한 지시에서 판을 둘 쓰면 첫 판을 저장하고 바로 `record`한 뒤 둘째 판을 쓴다. 그때가 두 판의 경계다.
- 판 하나를 여러 지시에 걸쳐 준비했으면(앞 지시에서 자료를 읽고 이번에 씀) `--from HH:MM`으로 첫 지시의 시각을 준다.
- **완료 시각, 소요시간, 토큰, 금액은 여기서 끝나지 않는다.** 답이 끝날 때 Stop hook([vault_logging.py](../../hooks/vault_logging.py))이 마지막 답까지 더해 확정하고 "작성log에 적음"을 한 줄로 알린다. 그래서 보고에 이 값을 확정된 값처럼 쓰지 않는다.
- Codex는 이 명령을 sandbox 밖에서 돌린다(승인 요청). sandbox 안에서는 vault의 `.venv`가 돌지 않는다.
- subagent(dwight, Brian)는 `record`를 돌리지 않는다. 자기 토큰을 셀 수 없다. 부른 세션이 돌린다.

`--usage` 파일은 부른 것마다 하나씩이다. `usage`는 API가 돌려준 그대로 둔다(OpenAI, Anthropic, Gemini 모양을 읽는다).

```json
[{"model": "gpt-6.2-sol", "start": "2026-12-27T10:00:00+09:00", "end": "2026-12-27T10:01:10+09:00", "usage": {"prompt_tokens": 12000, "completion_tokens": 900, "total_tokens": 12900}}]
```

## 칸마다 들어가는 값 (Ji 2026-12-26)

머리 칸이 원본이고 시트는 그것을 모은 표다. 머리 칸의 이름은 [production_guide_v3.md §5](<../../../02_product/02_course_creation/instructions/production_guide_v3.md#5. 판, 폴더, 파일>)에 있다.

| 칸 | 값 |
|---|---|
| A 날짜 | 작업을 시작한 날 |
| B 파일 | `.md`를 뺀 판 이름. 누르면 VS Code로 열린다 |
| C 작성담당 | 실제로 쓴 쪽: `세션`, `subagent`, `api`, `Ji` |
| D 담당파트 | 맡은 역할: `dwight`, `brian`, `Ji`, conti는 `display`(잠정). 세션이 dwight를 대행하면 `세션` / `dwight` |
| E 버전 | `v{N}`, FINAL은 `최종` |
| F 환경 | `claude`, `codex`. **omni는 Ji가 적는다**: omni로 보이면 비우고 알린다 |
| G effort | low, medium, high, extra high, max |
| H 모델 | 그 작업에 쓰인 모델 전부. `token단가` 시트의 모델 칸(A) 글자를 그대로 쓴다(Ji 2026-12-26). 둘 이상이면 줄을 바꾸고, 글을 쓴 모델이 먼저, 도중에 물어본 모델이 다음이다 |
| J 시작 | Ji가 시킨 때. subagent는 세션이 부른 때 |
| K 완료 | 그 지시의 답이 끝난 때 |
| L 소요 | 실제로 일한 시간. Ji 답을 기다린 시간은 뺀다 |
| M 토큰 | J부터 K까지 쓴 토큰 전부 |
| N 금액 | 같은 파일 `token단가` 시트의 모델별 정가로 계산한 달러(Ji 2026-12-26). omni로 쓴 판도 무료로 썼든 아니든 똑같이 센다. 시트에 없는 모델이면 비운다 |
| **I 점수, O·P 소모율** | **Ji만 적는다. agent는 건드리지 않는다.** Codex는 그 작업이 쓴 %를 알림 줄에 낸다 |

- `subagent` 행에는 그 subagent 몫만 든다. 세션이 지시서를 쓰고 보고한 몫은 안 든다.
- `세션` 행에는 그 세션이 부른 보조 agent(찾기 등) 몫도 든다. 자기 행이 있는 dwight·Brian은 뺀다.
- `api` 행은 F, G를 비운다. OmniRoute로 켠 세션이 쓴 판은 `api`가 아니라 `세션`이나 `subagent`다.
- `Ji` 행은 A~E만 채운다.

## 막혔을 때

- **"Excel에서 열려 있다"**: 머리 칸에는 적혔다. Ji에게 한 줄로 알린다. Excel을 닫은 뒤 다음 `record`나 `P sync`가 시트에 넣는다.
- **Ji가 "작성log 채워"**: `P sync`. 덜 센 판을 마저 세고, 시트에 없는 판을 넣는다.
- **turn 끝에 hook이 "안 적은 판"으로 막음**: 이 세션이나 그 subagent가 쓴 판이면 `record`를 돌린다. 읽기만 한 판이면 그대로 끝낸다.
- **"멈춤: …"**: 아무것도 적지 않았다. 까닭을 읽고 옵션을 붙이거나 Ji에게 알린다. 머리 칸이나 시트를 손으로 채워 넘기지 않는다.
- **"공식 단가가 표에 없음"**: 공식 문서(https://platform.claude.com/docs/en/about-claude/pricing.md , https://developers.openai.com/api/docs/pricing , https://ai.google.dev/gemini-api/docs/pricing)에서 값을 확인해, 작성log.xlsx의 `token단가` 시트에 더할 줄을 Ji에게 보인다. Ji가 넣거나 "응"하면 넣고, 그 판의 `record`를 다시 돌리면 금액이 채워진다. 단가는 그 시트 한 곳에만 있고 script에는 없다. 짐작해 넣지 않는다. 만든 회사의 공식 단가를 찾지 못한 모델(Nemotron)은 그 모델을 파는 회사의 공식 단가를 쓰고 출처 칸에 적는다. API 이름 칸에는 `/` 앞의 회사 이름을 뺀 것을 적는다.
- **단가가 바뀜**: 옛 줄을 고치지 않고 새 줄을 더해 `적용 시작` 칸에 바뀌는 날을 적는다. script는 그 요청을 한 날의 단가로 센다.

[quality-cost-tracking.py](../../scripts/quality-cost-tracking.py)를 고치면 `P self-test`를 돌린다. 시험용 토큰 숫자는 [시험자료.json](시험자료.json)이다.

## 한계

- Claude Code는 대화 자동 요약에 쓴 토큰을 남기지 않는다. 그런 판은 머리 칸 메모에 `[자동 요약 N번의 토큰은 빠짐]`이 붙는다.
- 권한 승인 창에서 Ji를 기다린 시간은 기록에서 구별되지 않아 소요시간에 든다.
- 단가 시트를 고쳐도 이미 끝난 판의 금액은 그대로다.
- 대화 기록 파일에 안 남는 작은 요청이 있어, Claude 판은 실제보다 조금 적게 나올 수 있다(2026-12-26 시험에서 0.2~0.5%).
- 판을 쓰는 지시에 딴 일을 같이 시키면 그 비용도 그 판에 든다.
- Claude 기록에는 5시간·주간 %가 없다. Ji가 화면에서 본다.
