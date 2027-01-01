# Hangul-7 temp 인덱스: 대사 v1을 만든 세션의 백업과 이어받기

Claude Code 메인 세션 2de3ff7a(2026-12-30 00:52~04시쯤)가 한 일과, 컴퓨터를 끄면 사라질 수 있는 파일의 백업이다(Ji 2026-12-30). Claude Code의 다른 세션, Codex, 다른 컴퓨터에서 이 글만 읽고 이어갈 수 있게 썼다. 레슨 제작의 기준 문서가 아니다. 기준과 부딪히면 [대사_guide_v4.md](../../../../instructions/03_draft/대사_guide_v4.md)와 [production_guide_v3.md](../../../../instructions/production_guide_v3.md)를 따른다.

## 1. 지금 상태 (2026-12-30)

- Ji가 v1을 직접 고쳐 v2([Hangul-7_draft_v2_ji_01.md](../draft/Hangul-7_draft_v2_ji_01.md))를 만들었고, 메인 세션이 검토한 뒤 Ji 승인으로 v3([Hangul-7_draft_v3_ji_edit_01.md](../draft/Hangul-7_draft_v3_ji_edit_01.md))를 썼다. **Ji가 v3를 그대로 FINAL([Hangul-7_draft_FINAL.md](../draft/Hangul-7_draft_FINAL.md))로, outline v4([Hangul-7_outline_v4.md](../outline/Hangul-7_outline_v4.md))를 확정했다(2026-12-30).**
- v1에 대한 Ji의 첫 말: "v1치고는 꽤 퀄리티가 나쁘지 않게 나왔어."
- Round 15의 두 질문은 답이 끝났고 v3와 outline v4에 들어갔다. Q2는 2026-12-30 낮에 Ji가 새로 정한 것이 앞의 "QR 빼기"를 대신한다. → 2026-12-30 저녁에 Ji가 QR 코드를 빼기로 다시 정함(FINAL, outline v5).

| 질문 | 지금 v1 | 확정(Ji OK) | 까닭 |
|---|---|---|---|
| Round 15 Q1. 이응에 aspirated 짝이 없다는 말을 뺄까 | "미음, 니은, 이응, and 리을, which don't have an aspirated or a tense version, and 히읗 is right next to them." | "Then in the middle row, you have 미음, 니은, 이응, 리을, and 히읗, which don't have a tense version." | Hangul-4 FINAL의 화면 표에 ㅎ이 ㅇ의 aspirated 자리에 있다. 이 설명은 메인 세션이 outline에 더한 것이다 |
| Round 15 Q2. 사이트 안내에서 QR 코드를 뺄까 | "you can also scan the QR codes on your screen" | QR은 두고, 폰으로 찍으면 링크를 복사해 자기에게 보내고 컴퓨터에서 열라고 안내(Round 16 Q2) | QR은 폰에서 열리는데 두 사이트는 컴퓨터에서만 된다 |

- 2026-12-30 14:28에 post-Hangul-7으로 push함(mp4 제외).

## 2. 이어서 할 일

1. (끝남) Ji의 v1 피드백: Ji가 v2에서 영어를 직접 고쳤다.
2. (끝남, 잠정) 근거가 있던 곳 가리기: [Hangul-7_draft_v2tov3_수정기록.md](../수정기록/Hangul-7_draft_v2tov3_수정기록.md) 1절. 까닭이 대부분 추정이라 Ji 확인이 필요하다.
3. (끝남) v3와 outline v4.
4. (끝남) FINAL. Numbers-1도 같은 방식으로 하기로 했지만(Ji 2026-12-30) Numbers-1 v1은 다른 방법으로 썼고, 이 흐름은 확정하지 않았다(Ji 2026-12-31). Numbers-2부터 draft v1이 잘 나올 때까지 작업 흐름을 바꾼다(Ji 2027-01-01, [261231_작업흐름_기획_handoff.md](../../../../draft_qc/261231/261231_작업흐름_기획_handoff.md)). Ji의 평가는 [과정_기록.md](../../../../instructions/05_self-improve/과정_기록.md) #103에 있다.
5. 다음 레슨은 커리큘럼 순서로 Numbers-1이다. Ji 글이 없는 첫 레슨은 Numbers-6이고, 이 방법의 진짜 확인은 거기서 된다. Hangul-7에는 Ji가 쓴 outline_ji가 있다.

미뤄 둔 일(Ji가 시작하라고 할 때): spector 기획(고쳐 쓰지 않고 짚기만 함, 잠정 OK), router와 외부 API 조사(별도 세션), display_guide, 대사_guide_v3를 _archive로 옮길지, Hangul-6 outline v12 머리의 "Ji 확인 전" 문구.

## 3. 대사 v1을 만든 방법

목표는 Ji가 문장마다 한 번만 고치면 FINAL이 되는 v1이다. 옛 흐름(Dwight → Brian → ji판) 대신 시험하는 방법이다.

| 순서 | 한 일 | 쓴 파일 |
|---|---|---|
| 1 | outline에 영어를 미리 넣었다. 부분마다 핵심 대사 1~3문장, agent가 논리를 새로 짠 부분은 대사 전체. Ji가 대사가 나오기 전에 논리와 문장을 고친다 | outline v1 → v2 → [v3](../outline/Hangul-7_outline_v3.md), 수정기록 두 개 |
| 2 | 쓰는 데 필요한 자료 20가지를 파일 하나로 묶었다(332,639자). 파일을 여기저기 열지 않게 하고, 나중에 "근거가 자료 안에 있었나"를 가릴 수 있다 | [Hangul-7_묶음만들기.py](Hangul-7_묶음만들기.py) → Hangul-7_v1_쓰기_입력.txt |
| 3 | 새 agent(Opus 5.6) 하나가 묶음만 읽고 전체를 한 번에 썼다. 스스로 이어 읽기와 humanizer 점검을 했고, 다른 agent의 검토는 받지 않았다 | [Hangul-7_v1_쓰기_지시.txt](../../../../draft_qc/261230/시험자료/Hangul-7_v1_쓰기_지시.txt) |
| 4 | 메인 세션이 단어 수, 쓰지 않을 부호, 앞 레슨과 맞는지만 확인했다. 대사는 고치지 않았다 | zip의 fin.py |
| 5 | 비용을 적었다. 쓰기만 3분 1초, 892,200토큰, 약 $1.99. outline과 묶기에 든 메인 세션 몫은 들지 않았다 | [SKILL.md](../../../../../../.claude/skills/quality-cost-tracking/SKILL.md) |

이 방법을 고른 경위
- Hangul-6 4부를 다시 쓰게 한 A/B 시험에서 Ji의 지적 12건이 모두 agent가 미리 막을 수 있던 것이었다. 6건은 받은 자료 안에, 6건은 vault에만 근거가 있었다. 그래서 대사_guide_v4, humanizer, Ji 목소리 프로필, Ji가 고친 까닭을 묶음에 더했다.
- 시험의 A는 Sonnet, B는 Opus이고 Ji는 B가 그나마 낫다고 했다. 둘 다 상위 모델의 검토를 두 번 받은 결과라 모델 비교로는 쓰지 않는다. Hangul-7 v1은 검토 없이 썼다.
- 규칙과 금지 목록 늘리기, 맥락 없는 agent, 구간별 집필은 전에 버린 안이다([과정_기록.md](../../../../instructions/05_self-improve/과정_기록.md)).

## 4. 다음 레슨에 쓰기, 그리고 batch로 가는 길

Ji의 방향(2026-12-30): 이 방법을 다음 레슨에서 더 쌓아 결국 여러 레슨을 batch로 쓴다. batch의 방법은 아직 정하지 않았다.

**Numbers-2부터는 자료를 파일 하나로 묶지 않는다(Ji 2027-01-01).** 레슨 폴더의 지시서가 각 자료를 가리키고 읽을 곳과 용도를 적는다. 본보기: [270101_Numbers-2_대사_지시서.md](../../../03_Numbers/2_Sino-Korean_numbers/지시서/270101_Numbers-2_대사_지시서.md). 아래 묶음 표와 프로그램은 Hangul-7에서 한 방법의 기록이다.

**묶음에서 레슨마다 바꿀 것과 그대로 둘 것**

| 묶음의 절 | 내용 | 다음 레슨에서 |
|---|---|---|
| 1~4 | 확정 outline, outline_ji, 레슨 계획 항목, outline 수정기록 | 그 레슨 것으로 바꾼다. outline_ji가 없는 레슨은 2를 뺀다 |
| 5 | 대사_guide_v4 | 그대로 |
| 6 | 한글 섹션의 romanization 표기 | 한글 섹션 뒤로는 뺀다(로마자는 한글 섹션까지만 쓴다) |
| 7~11 | 학생이 이미 들은 대사(Hangul-2~6 FINAL) | outline의 "학생이 가지고 오는 것"이 가리킨 레슨으로 바꾼다 |
| 12, 13 | Ji가 지난 대사를 고친 까닭(Hangul-5, 6 수정기록, 지적 12건) | Hangul-7의 피드백과 수정기록을 더한다 |
| 14~20 | 실례집, humanizer, 기준 네 편, Ji 목소리 프로필 | 그대로 |

- 묶음 프로그램은 vault 맨 위에서 `python -I <이 파일 경로> <저장할 txt 경로>`로 돌린다. vault 파일은 읽기만 하고, 준 경로에 txt 하나를 쓴다. 다른 레슨에 쓰려면 파일 안의 경로와 절 이름을 위 표대로 고친다.
- 지시문은 레슨 이름, outline 부분 번호, 묶음의 절 번호, 읽고 쓸 경로, "20. 프로필과 19·16번을 쓰기 바로 전에 다시 읽기" 같은 자리를 고친다. 영어라 다른 모델에도 그대로 줄 수 있다.
- 묶음은 한국어가 많아 토큰이 크다. 모델의 입력 한도와 비용을 먼저 확인한다.

**이번에 배운 것(관찰이다. 규칙으로 정하지 않았다)**
- 메인 세션이 outline에 더한 사실이 앞 레슨과 부딪혔는데(이응) Ji가 확정할 때까지 몰랐다. 더한 사실은 outline을 올리기 전에 앞 레슨 FINAL의 화면 메모까지 대 볼 만하다.
- 확정 outline의 문장도 이어 읽으면 어긋난 곳이 나왔다. v1에서 여덟 곳을 다듬었고 까닭은 v1의 주석에 있다.
- outline 피드백을 두 번 거친 뒤에 v1이 나왔다. 대사 수정이 줄었는지는 Ji의 v1 피드백으로 센다.

**batch 전에 정할 것(제안)**: 여러 레슨을 한 번에 쓰면 앞 레슨의 FINAL이 아직 없어서 "학생이 이미 들은 것" 칸이 빈다. 확정 outline으로 대신할지, 이어지는 레슨은 나눠 쓸지 정해야 한다. 한 레슨의 같은 실수가 묶음 전체에 퍼지는 것도 막아야 한다.

## 5. 이 폴더의 파일

| 파일 | 무엇인가 |
|---|---|
| Hangul-7_temp_index.md | 이 글 |
| [Hangul-7_묶음만들기.py](Hangul-7_묶음만들기.py) | 쓰기 입력 묶음을 만든 프로그램. 다음 레슨에 고쳐 쓸 것 |
| [Hangul-7_읽는용_대화.txt](Hangul-7_읽는용_대화.txt) | Ji와 세션이 주고받은 말을 시간순으로 뽑은 것. 자동 알림, 스킬 본문, agent 보고, 자동 요약도 섞여 있다 |
| [261230_Hangul-7_세션백업.zip](261230_Hangul-7_세션백업.zip) | 임시 파일과 대화 원본 전체. 아래 6절이 그 안의 파일이다 |

vault에 이미 있어 여기 다시 두지 않은 것: 쓰기 입력과 지시, A/B 시험의 입력과 결과([시험자료/](../../../../draft_qc/261230/시험자료/)), 방법을 정한 과정([261230_v1퀄리티_grilling_handoff.md](../../../../draft_qc/261230/261230_v1퀄리티_grilling_handoff.md), [261230_대사_guide_v4_검토.md](../../../../draft_qc/261230/261230_대사_guide_v4_검토.md)), 그날의 일([conversation_log.md](../../../../../../01_inbox/conversation_log/conversation_log.md)의 2026-12-30 항목).

## 6. zip 안의 파일

.py는 파일을 고치거나 셀 때 한 번 쓴 작은 프로그램이다. **다시 돌리지 않는다.** 지금 파일과 맞지 않아 멈추거나 덮어쓸 수 있다. 다시 쓸 것은 5절에 따로 꺼내 둔 묶음만들기 하나다.

### 1_임시작업파일/scratchpad: 대사 v1과 outline

| 파일 | 어디에 쓰였나 |
|---|---|
| Hangul-7_v1_bundle.txt | 대사 v1을 쓴 agent가 실제로 읽은 묶음. 시험자료의 쓰기 입력과 같은 파일 |
| bundle.py | 그 묶음을 만든 프로그램. 5절의 묶음만들기와 같다 |
| count_h7.py | v1을 쓴 agent가 단어 수와 쓰지 않을 부호를 셈 |
| fin.py, fin2.py | 메인 세션이 v1을 점검하고, 지시와 입력을 시험자료에 저장하고, 레슨 인덱스에 draft 행을 넣음 |
| fix7.py | outline v1의 문장을 다듬음 |
| v2fix.py | outline v2의 두 문장을 다듬고 인덱스에 v2를 넣음 |
| v3.py | outline v2에서 v3와 수정기록을 씀. 모음 배열이 들어간 자리가 다 보인다 |
| st.py, lk.txt | outline v3 확정을 레슨 계획과 인덱스에 적고 raw 링크를 바로잡음. lk.txt는 그 링크 글자 |
| pdf.py | 자판 자료 PDF의 글을 뽑으려던 것. 이 컴퓨터에서는 돌지 않아 pdftotext로 대신했다 |
| backup.py, sec_scan.py, who.py, fh.py | 이 백업을 만들고, 비밀 정보가 있는지, 어느 파일이 이 세션 것인지 확인함 |

### 1_임시작업파일/scratchpad: 제목 변경 (memorize → practice)

| 파일 | 어디에 쓰였나 |
|---|---|
| title_backup/ | 고치기 전 사본. 커리큘럼 V8, 01_Ji_Draft_index, Raw_files_new, 레슨 계획, Hangul-1 outline v3, 이름 장부, conversation_log, 옛 이름의 production 폴더와 raw 폴더. 되돌릴 일이 있으면 여기서 꺼낸다 |
| m1.zip, m2.zip, m3.zip | 이름 바꾸기 도구가 남긴 백업. 차례로 production 폴더, 인덱스 파일, raw 폴더 |
| xl.py | 엑셀 전체에서 옛 제목이 있는 칸을 찾음 |
| x.py, y.py, tmp.xlsx | 엑셀 세 개의 해당 칸만 고치고 백업과 대조함. tmp.xlsx는 중간 파일 |
| m.py | 레슨 계획과 Hangul-1 outline v3의 레슨 이름을 고침 |
| g.txt | 옛 제목이 남은 파일 목록 |

### 1_임시작업파일/scratchpad: A/B 시험과 방법 정하기

| 파일 | 어디에 쓰였나 |
|---|---|
| test/w_opus, test/w_sonnet | Hangul-6 4부 등을 다시 쓰게 한 쓰기 시험. bundle.md가 입력, out.md가 결과(opus가 B, sonnet이 A) |
| test/s_opus, test/s_sonnet | Hangul-6 v5에서 고칠 문장을 짚게 한 시험. bundle.md가 입력, out.json이 결과. spector 재료 |
| Hangul-6_4부_비교_AB.md | Ji가 줄마다 피드백을 준 비교표의 처음 사본. Ji 피드백이 든 것은 시험자료 폴더에 있다 |
| sec.py, sec2.py | Hangul-6 판마다 FINAL에 남은 문장을 부분별로 셈 |
| orig.py | Hangul-6 FINAL 문장이 Ji의 outline_ji에서 온 비율을 봄 |
| spot.py | 짚기 시험이 Ji가 실제로 고친 문장을 얼마나 맞혔는지 셈 |
| wr.py, _t/ | 쓰기 시험 결과를 FINAL과 견줌. _t는 중간 파일 |
| tok.py | 시험 넷의 토큰과 비용을 셈 |
| win.py, win2.py, lim.py | Pro 한도에 걸린 때까지 쓴 양을 이 컴퓨터 기록으로 셈. win2.py가 바로잡은 판 |

### 1_임시작업파일/scratchpad: 기준 문서와 기록 고치기

| 파일 | 어디에 쓰였나 |
|---|---|
| apply.py | 대사_guide_v3를 가리키던 문서들의 링크를 v4로 바꿈 |
| three.py | v4와 어긋나던 세 곳(ji-script-writing, production_guide_v3, v4 재료)을 고침 |
| log.py, find.py | conversation_log에 적음, 비교 파일을 누가 옮겼는지 대화 기록에서 찾음 |
| links.txt, l2.txt, l3.txt, l4.txt, l5.txt | 그때그때의 링크 점검 결과. 순서대로 v4 전환 뒤, outline v1 뒤, v2 뒤 둘, 제목 변경 뒤 |

### 1_임시작업파일/tmp와 명령결과

| 파일 | 어디에 쓰였나 |
|---|---|
| tmp/ed.py, ed2.py, ed3.py, ed4.py | outline_guide, humanizer, 실례집, 평가 기준, v4 검토 문서를 고침 |
| tmp/v4.py | 대사_guide_v3에서 v4를 만듦 |
| tmp/canoften.py, co.txt | Ji가 고치며 없앤 can과 often을 판마다 찾음. co.txt가 결과이고 humanizer §9 문구의 근거 |
| tmp/humanizer_bak.md | 고치기 전 humanizer |
| tmp/lf.txt, lf2.txt, lf3.txt | v4를 쓰는 동안의 링크 점검 결과 |
| tmp/ledger_record_backup.zip | 이름 장부의 고치기 전 사본 |
| tmp/x.py | 엑셀에서 옛 제목 칸을 찾은 첫 프로그램 |
| 명령결과/ | 뒤에서 돌린 명령의 출력. b969c6ouy는 짚기 시험의 채점, bsxr9gr93은 제목 변경 뒤 엑셀 대조와 링크 점검, 나머지는 짧은 상태 확인 |

### 2_대화기록

| 파일 | 무엇인가 |
|---|---|
| 대화원본.jsonl | 도구 결과까지 든 원본. 이 백업을 만들 때까지의 기록이다. Ji 이메일은 가렸다 |
| 딸린파일/subagents/agent-aac29861….jsonl | **대사 v1을 쓴 agent의 기록** |
| 딸린파일/subagents/agent-aa8e5248…, a2da0ad7… | A/B 쓰기 시험(opus, sonnet) |
| 딸린파일/subagents/agent-a9acf891…, ac0d3086… | A/B 짚기 시험(opus, sonnet) |
| 딸린파일/subagents/agent-a678073b…, aa60a4bd… | 한국어 자판의 논리를 설명한 웹 자료 조사 |
| 딸린파일/subagents/agent-a47c4c52… | 타자 연습 사이트 두 곳이 열리는지 확인 |
| 딸린파일/subagents/agent-a41859dd…, a66efeca… | can과 often 남발의 웹 조사 |
| 딸린파일/subagents/agent-ab2e687b… | API 단가와 Pro 한도 조사 |
| 딸린파일/subagents/model-calls/ | 대화가 길어 자동으로 요약될 때 프로그램이 남긴 기록 |
| 딸린파일/tool-results/webfetch-1798569134743… .pdf | **outline v3의 자판 배열 설명이 온 자료**(Miles Reid, The Korean Hangeul keyboard) |
| 딸린파일/tool-results/webfetch-1798569050564… .pdf | 세벌식 자판 논문(김국). 열어 봤지만 outline에 쓰지 않음 |
| 딸린파일/tool-results/webfetch-1798564459781… .pdf | 간결한 영어 글쓰기 자료. can과 often 조사 때 봄 |
| 딸린파일/tool-results/ 나머지 .txt | 길어서 따로 저장된 읽기 결과. 대사_guide_v4, humanizer, production_guide_v3, Ji 목소리 프로필, Hangul-5·6 수정기록 등 vault 문서의 그때 사본 |

meta.json은 agent마다 이름과 모델을 적은 짧은 파일이다.

### 3_고치기전사본

프로그램이 vault 파일을 고치기 전에 자동으로 떠 둔 사본이다. 파일 이름이 부호라서, 어느 파일의 사본인지는 같은 폴더의 command-copies.jsonl에서 `backupFileName`으로 찾는다. CLAUDE.md, 가이드, 스킬, 레슨 계획, 실례집 등이 들어 있다.

### 4_앞세션_1229

이 세션이 만든 것이 아니다. 2026-12-29에 Hangul-5 FINAL과 Hangul-6 v9를 만들 때 생긴 임시 파일로 보인다(파일 이름과 시각으로 한 추정). 같이 사라질 수 있어 담아 두었다. 파일마다의 쓰임은 확인하지 않았다. 결과물은 Hangul-5와 6의 레슨 폴더에 있다.
