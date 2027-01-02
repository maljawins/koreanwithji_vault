# production_guide v3

상태: 잠정 확정(작업 방식 잠정 확정 grilling, Ji 2027-01-01). Numbers-4부터 이 순서로 만들고, 레슨마다 Ji가 "응"한 것만 바꿔 점진적으로 개선한다. 2027-01-02에 지금 쓰는 순서만 남기고 다시 썼다(파일 체계 재구성 계획, Ji 승인). 그 전 판은 git 커밋 a8fb3de8에, 바꾼 경위는 [과정_기록.md](05_self-improve/과정_기록.md)에 있다.
대상: 레슨을 만드는 세션.

---

## 0. 이 문서가 하는 일

**목표**(Ji 2026-12-01, 2026-12-05): Agent의 reasoning과 설계 능력을 살려 작업의 자율성을 높이되, Ji가 원하는 퀄리티의 레슨이 나오게 해서 레슨 제작이 효율적으로 돌아가게 한다. Ji의 검수에는 Ji만 판단할 수 있는 것만 남긴다. 이 체계의 가이드는 모두 이 목표를 위해 있다.

- 강의 하나가 만들어지는 전체 지도다. 지금 어느 step인지, 어느 가이드를 따르는지, 어디서 Ji 확인을 받는지, 수정이 나오면 어디로 돌아가는지 알려 준다. step 안에서 어떻게 하는지는 각 가이드가 맡는다.
- step이 끝났는지는 파일을 채웠는지가 아니라 그 step의 목적이 이뤄졌는지로 판단한다([CLAUDE.md §6](<../../../CLAUDE.md#6. 작업 원칙>)).

**가이드**

| 가이드 | 맡는 일 | 누가 읽나 |
|---|---|---|
| [input_guide](01_input/input_guide.md) | step 0. 레슨 계획을 만드는 법 (초안 2026-12-04, Ji 확인 전) | 레슨 계획을 만드는 세션만 |
| [outline_guide_v3](02_outline/outline_guide_v3.md) | step 1. 레슨 논리와 흐름, Ji가 고른 설명 수단, 학생 위치, 범위 | outline을 쓰는 세션 |
| [지시서_틀](03_draft/지시서_틀.md) | step 3. v1을 맡기는 지시서의 모양 | v1을 맡기는 세션 |
| [대사_guide_v4](03_draft/대사_guide_v4.md) | step 3. 무엇이 좋은 대사인가. 쓰기 전에 읽는 것(실례집, Ji 목소리 프로필, 기준 네 편)도 이 가이드 §3이 정한다 | v1을 쓰는 agent, Ji의 수정을 반영하는 세션 |
| [revision_guide_v2](04_revision/revision_guide_v2.md) | Ji의 수정을 반영하는 법, 수정기록, FINAL 뒤에 할 일 | Ji의 수정을 반영하는 세션 |
| [display_guide](06_display/display_guide.md) | 화면 메모와 conti의 화면 지시 (작성 전. 맥락 절의 [확정]만 따르고, 정해지지 않은 것은 Ji에게 묻는다) | conti를 쓰는 세션 |

**읽는 것**: 세션은 이 문서와 그 step의 가이드를 읽는다. 대화가 요약된 뒤에는 그 step의 가이드를 다시 읽는다. 레슨 내용의 기본 입력은 레슨 계획([production/lesson_plan_input.md](../production/lesson_plan_input.md))이다. 레슨 계획이 가리키는 출처(Curriculum Map, outline_ji, raw 등)와 앞선 레슨의 Ji 확인을 받은 산출물은 그 step 가이드가 정한 때 연다. v1을 쓰는 agent는 이 문서를 읽지 않는다. 지시서와 거기 적힌 자료만 읽는다.

**정해진 길 밖의 자료**(Ji 2026-12-05, 2026-12-22): 아래는 열람 사유를 붙여 Ji 승인을 받고 연다(모양은 §3). 막는 이유는 결과물 퀄리티의 오염이다: 같은 종류의 옛 산출물에 끌려감, 옛 방식을 지시로 읽음, 바뀐 Ji 결정을 지금 결정으로 읽음, 한 자리의 수정을 규칙으로 일반화함.
- [_archive/](../../../_archive/)의 옛 판과 작업 과정, lesson_topic_agent 시트.
- **전 판**: 같은 레슨의 판 가운데 지금 작업하는 판의 입력이 아닌 판. 지금 쓰는 입력은 바탕이 되는 ji판이나 직전 ji_edit판이다. 전 판은 Ji가 열라고 할 때만 열고, 열 때는 레슨 폴더 인덱스(§5)로 그 판이 어떤 맥락에서 나왔는지 알고 읽는다.
- `outline/old-outline/`과 `draft/old-draft/`(production 체계 전에 만든 옛 작업물)는 제작 과정에서 읽지 않는다. `display/`(영상 편집 때 붙일 영상·이미지)는 입력이 아니다.
- `outline/outline_ji/`(Ji가 직접 쓴 outline)는 outline을 쓸 때 연다. 대사 agent에게는 길 밖이다(Ji의 선택은 outline에 옮겨 온다).
- 판별 질문: 내가 이 자료로 내리려는 판단에 이 자료를 쓰라고 가이드나 레슨 계획이 정해 두었는가?

---

## 1. 흐름

```
step 0 레슨 계획: 레벨마다 한 번, 그 레벨 제작 전 → Ji 확인

레슨마다 (레슨 하나에 새 세션 하나)
step 1 outline (세션) ................ Ji 확인을 기다리지 않는다
step 3 지시서 (세션) → v1 (새 agent)
       → Ji 첫 번째: ji판
       → 세션이 다시 씀: ji_edit판
       → Ji 두 번째: 확정 → FINAL      모자라면 ji판과 ji_edit판을 되풀이
       → 맞추기 (세션): outline 새 판, 레슨 계획, 실례집 → Ji "응" 한 번
step 4 conti → Ji 확인 = 최종 conti
```

step 2는 없다. 번호는 다른 문서가 가리키고 있어 그대로 둔다.

합격선: Ji가 이미 말한 지적이 또 나온 수 0, Ji가 손대는 판 2번.

---

## 2. step

**step 0 레슨 계획 (레벨 단위)**
- 하는 일: 그 레벨 제작 전에 레슨마다 Ji가 이미 내린 판단을 출처와 함께 레슨 계획에 모으고 Ji 확인을 받는다.
- 목적과 판별 질문: [input_guide.md §1](<01_input/input_guide.md#1. 목적과 판별 질문>)
- Ji 확인은 그 레벨 레슨을 묶어서 한 번이다. Ji가 아무것도 쓰지 않은 레슨도 칸을 다 채워 확인받는다.
- 입력: Ji의 판단이 있는 출처(어느 것을 어떻게 읽는지는 input_guide). 실제 폴더와 파일이 index 엑셀보다 우선한다([CLAUDE.md §10](<../../../CLAUDE.md#10. Known Gotchas>)). raw는 읽기 전용이다.
- 산출물: [lesson_plan_input.md](../production/lesson_plan_input.md)의 그 레벨 레슨 항목. 레슨 폴더에는 input 파일을 두지 않는다.

**step 1 outline**
- 하는 일: 레슨 계획과 raw로 한국어로 논리만 정리한다. 영어 대사는 넣지 않는다. 쓰는 법은 outline_guide_v3다.
- 레슨 폴더 인덱스가 있으면 그것부터 읽는다.
- Ji 확인을 기다리지 않고 바로 v1로 간다. 쓰기 전에 Ji에게 묻는 것은 자료끼리 서로 다른 말을 하거나 내용이 한 레슨에 다 들어가지 않을 때뿐이다.
- 산출물: `outline/`의 outline 판.
- 왜: Numbers-1·2의 첫 ji판에서 Ji가 처음 말한 11건 가운데 9건은 Ji가 확인한 outline에 이미 있었다. Ji의 판단은 이어진 대사를 읽을 때 나온다(추정, [과정_기록.md](05_self-improve/과정_기록.md) #106).

**step 3 영어 대사 + 화면 메모**
- 목적과 판별 질문: [대사_guide_v4.md §0](<03_draft/대사_guide_v4.md#0. 완료 기준>)·[§1](<03_draft/대사_guide_v4.md#1. 대사의 자리와 목적>)
1. **v1**: 세션이 [지시서_틀](03_draft/지시서_틀.md)로 지시서를 쓰고, 새 Opus agent에게 그 경로를 준다. agent는 레슨 전체를 한 번에 쓴다. 쓰는 순서와 앞 내용을 언제 다시 짚을지는 agent가 레슨의 흐름을 보고 정한다. 위트는 Ji가 넣는다.
   - 세션은 v1을 Ji에게 낼 때 agent가 Ji의 말이나 자료의 근거 없이 고른 것 가운데 큰 것 3~5개를 짚는다. outline의 Ji 보고(outline_guide_v3 §6)도 같이 올린다.
2. **Ji 첫 번째(ji판)**: 세션이 v1을 복사해 다음 판 번호의 ji판으로 저장하고, frontmatter 입력에 v1을 링크한다. Ji는 끝까지 읽고 한국어 메모를 단다. 문장만 걸리면 바로 영어를 고친다.
3. **다시 쓰기(ji_edit판)**: 세션이 레슨 전체를 다시 읽고, 메모로 흐름이 바뀌는 문단을 통째로 다시 쓴다. 걸리지 않은 문단은 그대로 둔다. 쓰는 법과 수정기록은 [revision_guide_v2 §1](<04_revision/revision_guide_v2.md#1. Ji의 수정을 반영할 때>)·[§2](<04_revision/revision_guide_v2.md#2. 수정기록>)다. 다른 레슨으로 넘기는 결정은 나온 그 자리에서 레슨 계획 갱신안으로 올린다.
4. **Ji 두 번째**: Ji가 영어를 한 번 고치고 확정하면 `{L}_draft_FINAL.md`로 저장하고, 레슨 계획 상태 칸(§3)과 레슨 폴더 인덱스 행(§5)을 적는다. 모자라면 3과 4를 되풀이한다.
5. **맞추기**: FINAL 뒤 한 번. outline 새 판, 레슨 계획 갱신안, 실례집에 올릴 줄([revision_guide_v2 §3](<04_revision/revision_guide_v2.md#3. FINAL 뒤>)).
- Ji에게 보여 준 판의 본문은 고치지 않는다. 다음 판은 새 파일로 만든다. frontmatter와 주석의 링크는 고칠 수 있다.
- 비용 기록: 판(v1, ji판, ji_edit판, FINAL)이 저장될 때마다 바로 [quality-cost-tracking](../../../.claude/skills/quality-cost-tracking/SKILL.md) 스킬의 `record`를 돌린다. 새 agent가 쓴 판도 부른 세션이 돌린다(Ji 2026-12-26).
- 화면 메모는 대사를 쓰면서 같이 단다. 말과 화면을 가르는 판단은 흐름을 쓰는 쪽만 제대로 할 수 있다(Ji 2026-12-08).
- 전에 쓰던 Dwight → Brian 흐름은 지금 쓰지 않는다(Ji 2026-12-30). 내용은 [dwight_guide](../../../.claude/agent-memory/dwight/dwight_guide.md)와 [brian_guide](../../../.claude/agent-memory/brian/brian_guide.md)에 있다.

**step 4 conti**
- 목적: 확정된 대사의 화면 메모를 제작용 화면 지시로 바꿔 영상 도구로 바로 만들 수 있게 한다. BEAT의 문구와 타이밍은 대사 단어에 묶이므로 대사가 확정된 뒤에 쓴다.
- 판별 질문(잠정): 영상을 만드는 쪽이 이 conti만 보고 무엇을 언제 띄울지 되묻지 않아도 되는가? 화면과 대사가 같은 것을 두 번 말하지 않는가?
- 입력: 확정된 draft와 그 안의 화면 메모, outline의 Ji가 고른 화면 재료
- 산출물: `conti/`의 conti 판. 판이 저장될 때마다 바로 quality-cost-tracking의 `record`를 돌린다. Ji가 확인한 판이 최종 conti다.

---

## 3. Ji 확인과 셀프 검토

- **Ji 확인 자리는 셋이다**(Ji 2027-01-01): 레슨 계획(step 0, 레벨마다 한 번), 영어 대사(v1이 그 레슨의 첫 확인 자리), conti 끝. outline은 FINAL에 맞춘 판을 레슨 계획 갱신안과 같이 확인받는다.
- **Ji 확인을 받으면 적는다**: 레슨 계획의 그 레슨 상태 칸에 Ji 확인을 받은 산출물(outline, 영어 대사, conti)과 판을 적는다. 다른 레슨의 세션이 이 칸을 보고 Ji 확인을 받은 산출물을 찾는다. 적는 모양은 레슨 계획 머리 "고칠 때"에 있다.
- **Ji에게 올리는 것**(Ji 2026-12-05): 근거로 답이 하나로 좁혀지지 않고 틀리면 결과물이 달라지는 판단, 그리고 Ji가 이미 정한 것을 바꾸는 판단. 나머지는 Agent가 추측해 정한다([CLAUDE.md §1-1](<../../../CLAUDE.md#1-1. 레슨 제작>)).
  - 판별 질문: 이 판단의 답을 가이드, 레슨 계획(과 그것이 가리킨 자료), Ji 확인을 받은 산출물(레슨 계획 상태 칸에 Ji 확인으로 적힌 판), ji_intention 가운데 무엇으로 댈 수 있는가? 댈 수 없어 내 일반 지식이나 감으로 정하는데, 틀리면 결과물이 달라지는가?
  - 정확도가 Ji의 수고보다 앞선다. 애매하면 올린다.
  - 올릴 때는 문제를 정확히 쓴다: 어느 자리에서 무엇이 걸렸는지, 왜 근거로 좁혀지지 않는지, 어느 쪽이냐에 따라 결과물이 어떻게 달라지는지, 추측한 답과 그 이유. Ji의 "응"을 받으려고 문제를 줄이거나 덮지 않는다. 정확한 보고가 정확한 피드백을 받고, 그것이 결과물의 퀄리티를 만든다.
  - Agent가 안다고 착각하기 쉬운 자리: 한국어의 실제 쓰임, Ji의 경험·원어민 감각·반박할 통념, Ji의 개념이나 용어 체계. 목록이 아니라 판별 질문이 자주 걸리는 예다.
  - 같은 질문이 레슨마다 되풀이되면 정해진 길(가이드, 레슨 계획)로 만들자고 제안한다.
- **올리는 때**(Ji 2026-12-05): 쓰기 전 한 번, 쓴 뒤 한 번이다. 정해진 입력을 다 읽은 뒤, 답에 따라 그 step의 뼈대가 달라지는 질문만 열람 승인 요청과 같이 묶어 쓰기 전에 올린다. outline에서는 §2 step 1의 두 경우뿐이다. 틀린 추측 위에 판 하나를 통째로 쓰지 않기 위해서다. 나머지는 step 끝 Ji 보고에 올린다(outline의 것은 v1 보고에 같이 올린다). 쓰기 전에 올릴 것이 없으면 바로 쓴다.
- **열람 승인 요청은 Ji에게 올리는 것과 따로다**(Ji 2026-12-05): 정해진 길 밖의 자료(§0 읽는 것)가 필요하면, 정해진 입력을 다 읽은 뒤 쓰기 전에 한 번에 묶어 요청한다. 네 줄로 쓴다: 자료 / 내리려는 판단 / 정해진 길로 안 되는 이유 / 가져올 것과 가져오지 않을 것. 쓰는 도중에 필요해지면 멈추지 않고 그 자료 없이 쓰고, step 끝 보고에 요청과 그 자료로 달라질 수 있는 것을 붙인다. Ji가 "응"하고 같은 요청이 또 나올 만하면 정해진 길(가이드, 레슨 계획 가운데 하나)로 만들자고 제안한다. 요청이 드물어야 Ji의 부담이 늘지 않는다(§0 목표).
- **셀프 검토**: 산출물을 Ji에게 내기 전에 그 step의 가이드대로 됐는지 마지막으로 한 번 확인한다(outline은 outline_guide_v3 §7, v1은 지시서 §4, ji_edit판은 revision_guide_v2 §1의 7). 고친 것은 같은 판 안에서 고친다. 따로 둔 검토 agent나 셀프 체크 절차는 없다.

---

## 4. 수정 고리

Ji의 수정과 피드백은 revision_guide_v2로 다룬다. 무엇이 좋은 논리인지는 outline_guide_v3, 좋은 대사인지는 대사_guide_v4, 화면은 display_guide가 정한다.

**되돌아가는 길**
- **대사에서 Ji가 논리를 바꿨을 때**: ji_edit판에 바로 반영한다. outline은 그때 고치지 않고 FINAL 뒤에 한 번 맞춘다. 그 전까지 이 레슨 논리의 정본은 가장 새 ji판이나 ji_edit판이고, outline보다 앞선다.
  - outline을 맞추는 이유: 다음 레슨은 이 outline을 보고 학생이 무엇을 배웠는지 안다. 바뀐 논리를 담지 않으면 다음 작업이 옛 논리를 기준으로 돌아 Ji가 새로 짠 논리를 되돌린다.
- **outline 판에 Ji가 준 피드백**: 그 outline의 수정기록을 거쳐 다음 판으로 간다.
- **conti에서 Ji가 화면을 고쳤을 때**: revision_guide_v2 §4로 가른다. Ji가 고른 화면 재료가 바뀌면 outline 새 판에도 맞춘다.
- **레슨 계획에 닿는 수정**: revision_guide_v2 §5.

---

## 5. 판, 폴더, 파일

**판**
- 판은 Ji에게 보여 준 한 번이다. 보여 준 판은 고치지 않고 다음 번호로 간다.
- 번호는 outline, draft, conti에서 각각 매긴다. draft와 conti는 판 번호 v{N}을 누가 썼든 레슨 안에서 1씩 올리고, 담당마다 순번 {NN}을 따로 매긴다. 환경·모델을 바꿔도 이름은 같은 규칙이고, 환경·모델은 frontmatter에 적는다. FINAL은 Ji가 확정한 마지막 판의 사본이다.
- outline은 레슨마다 파일 하나다. 모양은 outline_guide_v3 §5가 정한다. outline의 다음 판은 FINAL 뒤에 한 번 만들거나, Ji가 그 outline 판에 피드백을 줬을 때 만든다.
- 다음 판은 `수정기록/{L}_{산출물}_vNtovN+1_수정기록.md`를 남기며 만든다. 칸은 revision_guide_v2 §2다.
- Ji가 직접 고치는 ji판과 메인 세션과 함께 만든 ji_edit판은 draft에만 있다.

**파일명** (Ji 2026-12-17, 2026-12-21 바꿈: harness 파일정리 grilling Round 1~6)

| 산출물 | 이름 |
|---|---|
| draft | `{L}_draft_v{N}_{담당}_{NN}.md`, 확정본 `{L}_draft_FINAL.md` |
| conti | `{L}_conti_v{N}_{담당}_{NN}.md`. 담당은 잠정으로 `display`다. 정확한 이름은 display_guide를 만들 때 정한다(Ji 2026-12-26) |
| outline | `{L}_outline_v{N}.md` |
| 수정기록 | `수정기록/{L}_{산출물}_vNtovN+1_수정기록.md`. ji판에서 Ji가 바꾼 대사를 모은 것은 `{L}_draft_v{N}_to_ji_{NN}_수정기록.md`(예: 1-2, harness 파일정리 grilling Round 15 Q1) |
| Ji가 직접 쓴 outline | `outline/outline_ji/{L}_outline_ji.md` |
| 옛 작업물(production 체계 전) | `outline/old-outline/{L}_old-outline_{NN}.md`, `draft/old-draft/{L}_old-draft_{NN}.md`. 옛 conti도 old-draft다(화면 지시가 완성되지 않았다). 새 결과물은 v1부터 센다(Ji 2026-12-22) |
| 판 하나에 대한 기록(지시서, 보고, 작업기록) | `{YYMMDD}_{L}_v{N}_{담당}_{NN}_{종류}.md` |
| 레슨 전체에 대한 기록(맥락 등) | `{YYMMDD}_{L}_{종류}[_{n}].md` |

담당: `dwight`(새 agent가 쓴 v1), `ji`(Ji가 직접 고친 ji판), `ji_edit`(Ji의 메모를 받아 세션이 다시 쓴 판), `brian`(Brian판. 지금은 쓰지 않는다). 뜻은 [glossary §2](<../glossary.md#2. 작업 용어>). 예: `v1_dwight_01` → `v2_ji_01` → `v3_ji_edit_01` → `v4_ji_02` → `FINAL`. 옛 이름과 지금 이름의 대응은 [이름_장부.md](../../../_vault_setup/이름_장부.md).

**frontmatter** (Ji 2026-12-22, harness 파일정리 grilling Round 7·9): 레슨 산출물 맨 위 YAML. 원본은 frontmatter이고 [작성log.xlsx](../작성log.xlsx)는 그것을 모은 표다.
- draft, conti: 작성log 칸(날짜, 작성담당, 환경, effort, 모델, 시작시간, 완료시간, 토큰소모량, 토큰소모금액), 입력, 메모. 작성log 칸은 손으로 적지 않고 [quality-cost-tracking](../../../.claude/skills/quality-cost-tracking/SKILL.md) 스킬이 채운다(칸마다의 뜻도 그 스킬에 있다). Ji가 넣는 칸(점수, 토큰소모율)은 작성log.xlsx에만 둔다. 환경은 agent가 claude/codex로 적고, omni는 Ji가 말할 때 적는다.
- 그 밖의 산출물(outline, 지시서, 보고 등): 입력만.
- 입력은 그 파일이 나온 파일들의 링크 목록이다(계보). 링크 글자는 lesson-link-fix `link` 명령이 내준 글자를 쓴다([CLAUDE.md §5](<../../../CLAUDE.md#5. 문서 작성 원칙 (Single Source of Truth)>)). 예: `- "[Hangul-1_draft_v12_ji_03.md (Ji 3차)](Hangul-1_draft_v12_ji_03.md)"`. 판을 복사하면 입력을 실제로 복사한 파일의 링크로 고친다. 확인 못 한 입력은 "확인 못 함"으로 적는다.

**폴더**: 2026-12-02부터 생기는 작업물은 [02_product/02_course_creation/production/](../production/) 아래에 둔다. 레벨·레슨 폴더 이름은 raw([02_product/01_raw/01_by_level_lesson/](../../01_raw/01_by_level_lesson/))와 같게 한다. 레슨 폴더는 그 레슨 작업을 시작할 때 만든다.
```
production/
├─ lesson_plan_input.md   레슨 계획(모든 레벨, step 0)
├─ 02_Hangul/               레벨 자료(Ji_romanization.md, 레벨 영상)도 레벨 폴더 바로 아래
└─ Level_1/
   └─ {레슨 폴더}/
      ├─ {레슨 폴더}.md   레슨 폴더 인덱스
      ├─ outline/     {L}_outline_v1.md, {L}_outline_v2.md ...
      │  ├─ outline_ji/    {L}_outline_ji.md   Ji가 직접 쓴 outline
      │  └─ old-outline/   {L}_old-outline_01.md ...   옛 outline. 제작에서 읽지 않는다
      ├─ draft/       {L}_draft_v1_dwight_01.md, {L}_draft_v2_ji_01.md, {L}_draft_v3_ji_edit_01.md, {L}_draft_FINAL.md ...
      │  └─ old-draft/     {L}_old-draft_01.md ...   옛 draft와 conti. 제작에서 읽지 않는다
      ├─ display/     영상 편집 때 붙일 영상·이미지. 입력이 아니다
      ├─ 수정기록/    {L}_outline_v1tov2_수정기록.md ...   다음 판을 만들 때 거치는 기록. outline/·draft/에는 판만 둔다(Ji 2026-12-22, Round 15 Q2)
      ├─ 지시서/      {YYMMDD}_{L}_v1_dwight_01_대사_지시서.md   메인 세션이 씀
      ├─ feedback/    옛 dwight·Brian 보고. 지금 v1 agent는 파일을 만들지 않고 세션에 직접 보고한다
      ├─ self-check/  Hangul-1~4의 옛 셀프 체크 기록. 새로 만들지 않는다
      └─ conti/       {L}_conti_v1_display_01.md ...
```
- 1-2의 레슨 제목은 "Showing Respect"로 바뀌었고, raw·production 폴더 이름은 모두 `2_Showing_Respect`다(2026-12-05 통일). worklog, conversation_log, 옛 문서에 남은 옛 이름 "Intro to Politeness Level"(`2_Intro_to_Politeness_Level`)은 같은 레슨이다.

**파일**
- 남기는 것: 레슨 폴더 인덱스, outline, draft(ji판과 ji_edit판 포함), conti, 수정기록, 지시서, 보고(feedback/), outline_ji, 옛 작업물(old-outline/, old-draft/), 첨부(display/).
- 레슨 폴더 인덱스(Ji 2026-12-13): 레슨 폴더 루트의 `{레슨 폴더 이름}.md`. `outline/`, `draft/`, `수정기록/`은 파일마다 한 행, 여섯 칸: 파일 / 누가 언제 / 기준과 입력 / Ji 확인 / 지금 쓰임 / 읽을 때 알아야 할 것. `지시서/`, `feedback/`, `self-check/`, `conti/`, `display/`는 폴더 한 줄로 가리킨다(harness 파일정리 grilling Round 5 Q4). 인덱스 맨 위에 그 레슨 폴더의 구조를 적고, `outline_ji/`, `old-outline/`, `old-draft/`의 파일도 한 행씩 둔다. old-* 행의 지금 쓰임 칸은 "제작에서 읽지 않음"이고, 읽을 때 알아야 할 것 칸에 log에서 찾은 맥락을 적는다(Ji 2026-12-22, Round 12). 파일을 만들거나 Ji 확인을 받은 Agent가 그 행을 더하거나 고친다. 판끼리 맥락 없이 섞어 읽지 않게 하고, Ji가 전 판을 열라고 할 때 고르게 돕는다(§0 전 판).
- 두지 않는 것: approach. Ji의 결정은 그 결정이 바꾼 산출물에 반영되고(레슨 핵심 같은 것은 outline, 문장 결정은 draft), 경위는 conversation_log에 남는다. 작성_prompt, handoff, 작성 계획은 레슨 폴더에 두지 않는다(필요하면 01_inbox).

---

## 6. ji_intention과 근거표

- **ji_intention**: 가이드의 원칙과 실례집으로 Ji의 의도에 관한 판단이 서지 않거나 둘로 갈릴 때 필요한 항목만 연다([CLAUDE.md §1-1](<../../../CLAUDE.md#1-1. 레슨 제작>) 2번). outline은 [ji_intention.md §1](<05_self-improve/ji_intention.md#1. 논리 흐름 (outline)>), 대사는 §1과 §2, 작업 방식은 §3이다.
- **근거표**([ji_intention_근거표.md](05_self-improve/ji_intention_근거표.md)): 더 늘리지 않는다. Ji가 말한 이유는 실례집 한 곳에 쌓는다(revision_guide_v2 §3, Ji 2027-01-02).

---

## 7. 여러 레슨을 만들 때

- GOLDEN SAMPLE은 다른 레슨보다 먼저 만든다. 그때 이전 산출물을 쓰는 법과 학생 위치는 미정이다.
- 레슨은 커리큘럼 순서대로 만든다. 학생 위치가 앞 레슨부터 차례로 쌓이게 하기 위해서다. 학생 위치를 잡는 법은 outline_guide_v3 §4 2)를 따른다.
