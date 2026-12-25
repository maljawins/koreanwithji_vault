# harness 총plan

> **이 문서**: 대사 작성 harness audit의 계획과 실행 현황을 한 곳에서 보는 지도다. 어느 세션(Claude Code, Codex, Brian, dwight)이든 audit 일을 하기 전에 이것부터 연다. Ji도 이것 하나로 어디까지 왔는지 본다.
> **마지막 갱신**: 2026-12-24 12:22, 메인 세션. 숫자는 그때 직접 셈(lesson-link-fix 조사, `link_check`).
> **갱신 규칙**(제안, Ji 확인 전): audit 상태를 바꾼 turn 끝에 "지금 여기"와 [§2 상태표](<harness_총plan_261224.md#2. 전체 지도>)를 고치고 갱신 줄을 바꾼다.

## 지금 여기

- **한 줄**: Track A(파일 체계) 5단계 중 4개 끝. Track B(링크 체계) 9단계 중 7개 끝, 8단계는 "§N"·백틱 변환만 남음. 살아 있는 문서의 깨진 링크는 0.
- **가장 큰 위험**: 12-14 뒤로 git 커밋이 없다. 고친 5천여 곳을 되돌릴 길이 scratchpad(임시 폴더) 백업뿐이다.
- **다음 할 일 하나**: Ji가 [§6 질문 1](<harness_총plan_261224.md#6. Ji가 정할 것>)(커밋)에 답한다. 약 1분.

---

## 0. 이 계획이 덮는 범위

handoff의 "체계 audit 및 streamline: 대사 작성 harness" 큰 작업을 이렇게 읽었다(handoff §1(지금 없는 파일: `01_inbox/handoff_링크점검_script_skill_기획.md`)). 다르면 Ji가 고친다.

| 묶음 | 무엇 | 자세한 계획 |
|---|---|---|
| Track A (항목 1) | 대사 harness 파일·폴더 정리, 실행 1~5단계 | [harness_파일체계안_261224.html](<harness_파일체계안_261224.html>) |
| Track B | 링크·이름 추적 체계, 1~9단계. A 4단계에서 커짐 | [link-fix-system_261224.html](<link-fix-system_261224.html>) |
| 항목 2 | 작성log 스킬(frontmatter로 작성log.xlsx 다시 만들기) | 아직 없음 |
| 항목 3 | spector(셀프 개선) | 아직 없음 |
| 레슨 제작 | audit 동안 레슨을 멈출지 | 이 문서 [§5](<harness_총plan_261224.md#5. 항목 2·3과 레슨 제작>) |

## 1. 왜: 판별 기준 넷

작업 하나가 맞는지는 이 넷으로 가린다. 전부 Ji가 정했다.

1. **한 표시 한 뜻**: 한 이름은 한 뜻만 가진다(Round 15 Q3).
2. **처음부터 지금 양식이었던 것처럼**: 옛 이름을 다리 표기로 버티지 않는다. 기록과 _archive까지 맞춘다(Round 12 Q7, Round 13 Q4).
3. **agent가 길을 잃지 않는다**: 어느 세션이 어느 문서를 읽든 링크를 따라 바로 그 파일, 그 절에 닿는다(Ji 2026-12-23).
4. **땜질 금지**: 새 표기나 짐작을 만들지 않는다. 정한 규칙(장부, 링크 방식, CLAUDE.md §5)으로만 고치고, 안 풀리면 Ji에게 묻는다(Ji 2026-12-24).

## 2. 전체 지도

```mermaid
flowchart LR
  subgraph A["Track A 파일 체계"]
    A1["1 체계안 확정<br/>끝남"] --> A2["2 옮기기·보관<br/>끝남"] --> A3["3 지난 draft 이름<br/>끝남"] --> A4["4 링크·이름 맞춤<br/>끝남"] --> A5["5 세 환경 확인<br/>시작 안 함"]
  end
  subgraph B["Track B 링크·이름 체계"]
    B1["1~2 규칙·계획<br/>끝남"] --> B3["3 script·시험<br/>끝남"] --> B4["4 장부<br/>끝남"] --> B5["5 turn 끝 감지<br/>끝남"] --> B6["6 되채우기<br/>끝남"] --> B7["7 문서 맞추기<br/>끝남"] --> B8["8 기존 링크 변환<br/>진행 중"] --> B9["9 SKILL 갱신<br/>시작 안 함"]
  end
  subgraph CD["큰 작업의 나머지"]
    C["항목 2 작성log 스킬<br/>시작 안 함"]
    D["항목 3 spector<br/>시작 안 함"]
  end
  A4 -. "땜질로는 또 깨짐" .-> B1
  B9 --> C
  B9 --> D
  G["git 커밋<br/>12-14 뒤 없음"]
  classDef done fill:#e6f4ea,stroke:#2e8b57,color:#1f2328
  classDef prog fill:#fff4e5,stroke:#d9822b,stroke-width:3px,color:#1f2328
  classDef todo fill:#ffffff,stroke:#8c959f,stroke-dasharray:5 4,color:#59636e
  classDef risk fill:#fde8ef,stroke:#c2185b,color:#1f2328
  class A1,A2,A3,A4,B1,B3,B4,B5,B6,B7 done
  class B8 prog
  class A5,B9,C,D todo
  class G risk
```

| Track | 단계 | 상태 | 언제 / 남은 것 |
|---|---|---|---|
| A | 1~4 | 끝남 | 12-21 22:53 ~ 12-22 01:35, 후속 Round 10~16은 12-22 18:35까지 |
| A | 5 세 환경 확인 | 시작 안 함 | [§3](<harness_총plan_261224.md#3. Track A 파일 체계>) |
| B | 1~7 | 끝남 | 12-23 12:59 ~ 12-24 00:08 |
| B | 8 기존 링크 변환 | 진행 중 | 1~5묶음 끝(12-24 12:03, 5,013곳). 남은 것: "§N", 백틱 |
| B | 9 SKILL 갱신 | 시작 안 함 | [§4](<harness_총plan_261224.md#4. Track B 링크·이름 체계>) |
| 항목 2·3 | | 시작 안 함 | [§5](<harness_총plan_261224.md#5. 항목 2·3과 레슨 제작>) |

## 3. Track A 파일 체계

- **지금 모습**: 한 레슨 = 레슨 폴더 하나(지시서/, draft/, feedback/, self-check/, 수정기록/ 등). 판 이름 `{L}_draft_v{N}_{담당}_{NN}.md`. 규칙의 정본은 [production_guide_v3 §5](<../02_course_creation/instructions/production_guide_v3.md#5. 판, 폴더, 파일>), 그림과 12-21판에서 바뀐 것은 [harness_파일체계안_261224.html](<harness_파일체계안_261224.html>).
- **남은 일, 5단계 세 환경 확인**(약 30분, 추정):
  1. Claude: link_check 0이면 끝(지금 0).
  2. Codex: Ji가 Codex를 켜서 바뀐 hook(turn 끝 `detect`)을 `/hooks`에서 다시 승인하고, `--codex` hook이 도는지, `.codex/agents/*.toml`이 가리키는 경로가 있는지 본다.
  3. Omni: Claude와 같은 `.claude`를 써서 Claude 확인으로 갈음(12-21 계획).
- **잠정으로 둔 것**: Brian 메모리에 있던 grilling·raw·reports·baseline·16_handoff는 spector 기획 재료로 [261224_brian-memory_before_audit/](<../02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/>)에 옮겼다(Ji 12-24). `05_self-improve/data/`는 아직 안 만듦.

## 4. Track B 링크·이름 체계

- **하는 일**: 파일을 옮기는 순간 맥락을 장부에 적고, 링크는 그 기록으로만 고친다. 2026-12-25 저녁부터 기준은 VS Code와 파일 그 자체다(Ji): agent는 옮기기 명령, Ji는 VS Code 링크 자동 갱신, 그 밖은 turn 끝 감지. 그 전(이 절의 아래 줄들, 12-24)에는 obsidian-cli로 옮겨 Obsidian이 링크를 같이 고치게 했다. 지금 계획은 [link-fix-system_261224.html](<link-fix-system_261224.html>) 10~13단계.
- **이루는 것**: 링크 한 모양([CLAUDE.md §5](<../../CLAUDE.md#5. 문서 작성 원칙 (Single Source of Truth)>)), obsidian-cli 8개 명령 우선, [이름_장부.md](<../../_vault_setup/이름_장부.md>)(290행), turn 끝 `detect`, [lesson-link-fix](<../../.claude/skills/lesson-link-fix/SKILL.md>)(조사 → diff → Ji "응" → run → 자체 확인 7가지). 자세한 것은 [link-fix-system_261224.html](<link-fix-system_261224.html>).
- **숫자**(2026-12-24 12:17 셈): 깨진 링크 2, 새 모양 아님 6(둘 다 지울 02_product/lessons 안), 앵커 깨짐 0, 옛 이름 흔적 0, 장부에 없는 옛 이름 0, 사람이 가름 3(Brian 셈, spector 때). link_check 깨진 링크 0, "옛 경로가 남은 곳" 1.
- **8단계 남은 것**(12:1x 셈, 대략):
  1. 링크 뒤에 글자로 붙은 "§N" 512곳(살아 있는 문서 434)을 앵커 링크로.
  2. 실제 파일을 가리키는 백틱 경로 315곳(89개 파일)을 링크로.
- **9단계**: lesson-link-fix SKILL에 경우 1(Obsidian 안에서 옮김)·경우 2(밖에서 옮김) 절차, 새 조사 칸 뜻, 8단계에서 생긴 도구 규칙(link-fix-system_261224 6절)을 적는다. 숨김 폴더 밖 파일을 `move`가 obsidian-cli로 옮기게 할지도 이때 정한다. (12-25 저녁 VS Code 기준 전환으로 이 단계는 link-fix-system_261224의 11·12단계로 바뀜: obsidian-cli 대신 옮기기 명령 하나.)

## 5. 항목 2·3과 레슨 제작

```mermaid
flowchart LR
  W1["지시서<br/>메인 세션"] --> W2["V1<br/>dwight"] --> W3["V2<br/>brian 수정"] --> W4["ji판 ⇄ ji_edit판<br/>Ji · Ji+세션"] --> W5["FINAL<br/>Ji 확정"]
  W2 -. "Ji 맘에 안 들면 재작성" .-> W2
  W3 -. "Ji 맘에 안 들면 재작성" .-> W3
  W5 -.-> S["spector<br/>항목 3, 기획 전"]
  classDef todo fill:#ffffff,stroke:#8c959f,stroke-dasharray:5 4,color:#59636e
  class S todo
```

- **레슨 제작**: harness 계획의 "4단계가 끝날 때까지 레슨 작업은 쉰다"는 12-22 01:35에 조건이 찼다. 레슨을 막는 링크 문제는 없다고 본다(추정, 근거: link_check 0, 규칙 문장이 새 폴더를 가리킴). Hangul-5는 `Hangul-5_draft_v1_dwight_01.md`까지 있고, 다음은 Brian V2다.
- **항목 2 작성log 스킬**(시작 안 함): frontmatter가 원본이고 [작성log.xlsx](<../02_course_creation/작성log.xlsx>)는 모은 표다. xlsx를 frontmatter로 다시 만드는 스크립트가 이 일이다(Round 9 Q3).
- **항목 3 spector**(시작 안 함): 셀프체크 데이터 자리와 분류, 보관 폴더 [261224_brian-memory_before_audit/](<../02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/>)(옛 Brian 메모리와, 2026-12-24 손보기 전 Brian·dwight 문서 원문 [brian_dwight_문서_261224/](<../02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/brian_dwight_문서_261224/>)), `05_self-improve/` 재정리, self_check B2 자리(잠정, Round 13 Q7), 옛 파일 안 Ji 결정 쓰임(잠정, Round 14 Q1), 사람이 가름 3.

## 6. Ji가 정할 것

번호는 이름표다. "응"이면 추천대로 간다.

1. **지금까지 audit 작업을 커밋할까?** (이미 올라감, [12-24_audit진행현황.html](<12-24_audit진행현황.html>) 질문 1)
   - 의도: 되돌릴 길을 scratchpad가 아니라 git에 둔다. `.gitattributes`와 이름_장부.md는 git이 아예 모른다.
   - 추천: 응. 바뀐 파일을 묶음별(audit, 그 밖)로 먼저 보이고 Ji 확인 뒤 `pre-hangul-3` 브랜치에 커밋.
2. **12-21판 두 파일을 지울 때 장부에 무엇으로 적을까?** (새로 올림)
   - 의도: 지운 뒤에도 그 파일을 가리키던 글이 길을 잃지 않게 한다. 장부의 "지움"은 "대체본 없음"이라는 뜻이라 맞지 않는다.
   - 추천: 두 파일 모두 "합침 → harness_파일체계안_261224.html". 그러면 lesson-link-fix가 장부 사슬로 기록 속 링크를 새 파일로 고친다. 지우기는 obsidian-cli로, 그 뒤 조사 → diff → "응".
   - 가리키는 곳(2026-12-24 12:20 검색): 살아 있는 문서 handoff 42행(지금 없는 파일: `01_inbox/handoff_링크점검_script_skill_기획.md`), [12-24_audit진행현황.html](<12-24_audit진행현황.html>) 99·361행(다른 세션이 관리). 기록 [_archive/_archive.md](<../../_archive/_archive.md>) 9행, [옮김표.md](<../../_archive/261221_harness정리/옮김표.md>) 3행, conversation_log 여러 항목, grilling 기록 29행(링크 아닌 글자). link-fix-system HTML들은 가리키지 않는다.
3. **상태의 정본을 이 문서 하나로 할까?** (새로 올림)
   - 의도: 지금 진행 상태가 세 곳(이 문서, 12-24_audit진행현황.html, link-fix-system_261224.html)에 있어 하나만 고치면 서로 어긋난다(261223의 "다음: 7단계"처럼).
   - 추천: 응. 진행현황 HTML과 link-fix-system_261224는 날짜 박힌 사진으로 두고, 머리에 "지금 상태는 harness_총plan" 한 줄을 단다.
4. **새 세션이 이 문서를 찾게 입구에 한 줄 둘까?** (새로 올림)
   - 의도: 새 세션은 conversation_log 마지막 1~2항목만 읽어 이 문서를 모를 수 있다. CLAUDE.md는 200줄 상한이다.
   - 추천: [01_inbox/01_inbox.md](<../../01_inbox/01_inbox.md>)에 "harness audit 진행 중: harness_총plan_261224.md부터" 한 줄.
5. **grilling 기록에서 뜻이 뒤집힌 글자 두 줄을 고칠까?** (새로 올림, Hard Stop 5로 찾음)
   - 의도: 한 표시 한 뜻. 4단계 일괄 바꾸기 때 [grilling 기록](<../02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/grilling/261221_harness_파일정리_grilling.md>) Round 2 Q1(24행)과 Round 3 Q1(37행)의 "ji_edit(Ji+세션 공동)"이 "ji판(Ji+세션 공동)"으로 바뀌었다. 지금 정의(glossary §2)에서 ji판은 Ji 혼자다. Round 5 Q3(60행) "옛 ji판은 지금의 _ji"도 원래 "옛 ji_edit"이었을 것이다(추정, 같은 일괄 바꾸기).
   - 추천: 응. 세 곳을 원래 뜻대로 "ji_edit"으로 고친다(새 파일 두 개는 이 글자를 옮기지 않았다).

**다른 문서에서 이미 답을 기다리는 것**
- link_check "옛 경로가 남은 곳" 1(261212_brian_dwight_계획.md의 옛 dwight/reports 경로)을 어떻게 둘지: [link-fix-system_261224.html](<link-fix-system_261224.html>) 6절. 12:12에 다른 세션이 "KEPT로 두면 0" 추천을 정정해(link_check는 KEPT를 읽지 않음) 다시 물었다.
- "§N"·백틱 변환 순서, 레슨 제작 재개 시점: 12-24_audit진행현황.html 질문 3·4.

## 7. 위험과 확인 못 한 것

1. **커밋 없음**: 위 질문 1.
2. **확인 못 한 것**: `history:restore` 뒤 링크, Obsidian 앱이 꺼졌을 때 obsidian-cli 출력, 출처표.py 전체 실행, Codex의 `detect` hook 승인. A 5단계에서 같이 본다.
3. **obsidian-cli는 원본 스킬**: 원본으로 업데이트하면 "이 vault에서" 블록이 사라질 수 있다. 규칙 정본은 CLAUDE.md §5에 남는다.
4. **세션 둘이 같은 audit을 동시에**: 2026-12-24 낮에 두 세션이 같은 폴더 문서를 고쳤다. 한 세션이 끝낸 일을 다른 세션이 모르고 숫자가 어긋날 수 있다. 질문 3과 이 문서의 갱신 규칙이 막는다.
5. **lesson-link-fix.py 689줄**(계획 250): 다음에 고칠 때 읽는 비용이 크다. 9단계 뒤 줄일지 따로 정한다.

## 8. 문서 지도

```mermaid
flowchart TD
  P["harness_총plan<br/>상태와 지도"] --> F["파일체계안_261224<br/>Track A 그림, 바뀐 것"]
  P --> L["link-fix-system_261224<br/>Track B 계획과 결과"]
  F --> G5["production_guide_v3 5절<br/>이름·폴더 규칙 정본"]
  L --> C5["CLAUDE.md 5절<br/>링크·옮기기 규칙 정본"]
  L --> K["lesson-link-fix<br/>SKILL과 script"]
  K --> LD["이름_장부<br/>옮김의 유일한 기록"]
  P --> R["grilling 기록 Round 1~16<br/>결정의 근거"]
  P --> CL["conversation_log<br/>turn마다 한 일"]
  P -.-> SN["12-24_audit진행현황<br/>12-24 사진"]
```

| 알고 싶은 것 | 열 문서 |
|---|---|
| 지금 어디까지, 다음 할 일 | 이 문서 |
| 레슨 폴더와 판 이름이 어떻게 생겼나 | [harness_파일체계안_261224.html](<harness_파일체계안_261224.html>), 규칙은 [production_guide_v3 §5](<../02_course_creation/instructions/production_guide_v3.md#5. 판, 폴더, 파일>) |
| 링크를 어떻게 쓰고, 파일을 어떻게 옮기나 | [CLAUDE.md §5](<../../CLAUDE.md#5. 문서 작성 원칙 (Single Source of Truth)>), [lesson-link-fix SKILL](<../../.claude/skills/lesson-link-fix/SKILL.md>) |
| 옛 이름이 지금 어디 있나 | [이름_장부.md](<../../_vault_setup/이름_장부.md>), 또는 vault 맨 위에서 `python -I .claude/scripts/lesson-link-fix.py where 이름` |
| 옛 기록의 "dwight v1" 같은 말이 어느 판인가 | [harness_파일체계안_261224.html](<harness_파일체계안_261224.html>) 부록 A |
| Ji가 왜 그렇게 정했나 | [grilling 기록](<../02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/grilling/261221_harness_파일정리_grilling.md>), [conversation_log](<../../01_inbox/conversation_log/conversation_log.md>) 2026-12-21 21:04부터 |

## 9. 이 문서 고치는 법

- 고치는 곳은 "지금 여기", §2 상태표, §6 질문 목록, 맨 위 갱신 줄이다. 끝난 단계의 자세한 결과는 그 Track의 계획 문서에 적고, 여기에는 한 줄만 둔다.
- 이름·폴더·링크 규칙은 여기 적지 않는다. 정본(production_guide_v3 §5, CLAUDE.md §5)을 가리킨다.
- 숫자는 고칠 때마다 다시 센다. 다른 문서에서 베끼지 않는다.
