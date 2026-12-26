# temp 폴더 인덱스

Hangul-5의 v5, v7, FINAL을 만든 Claude 세션(f616a925-3117-4ac5-9b96-bc135bb314ba, 2026-12-26~27)이 vault 밖에 둔 자료의 백업이다(Ji 2026-12-27). 레슨 제작의 입력이 아니다.

- 백업 파일: [261227_Hangul-5_세션백업.zip](261227_Hangul-5_세션백업.zip). 두 번 누르면 열린다. 아래 표는 그 안의 파일이다.
- 정리된 내용은 [261227_Hangul-5_수정데이터.md](../self-check/261227_Hangul-5_수정데이터.md)와 [261227_Hangul-5_session_보고.md](../feedback/261227_Hangul-5_session_보고.md)에 있다. 이 백업은 그 원본이 필요할 때 연다.
- 먼저 볼 것: 대화를 다시 읽으려면 읽는용_대화.txt, 옛 판을 되찾으려면 v5_old.md, v6_backup.md, v7_mine.md.
- .py는 세션이 파일을 고치거나 셀 때 쓴 작은 프로그램이다. 다시 돌리지 않는다. 지금 파일과 맞지 않아 멈추거나 덮어쓸 수 있다.

## 1_임시작업파일

### 옛 판과 고치기 전 사본

| 파일 | 어디에 쓰였나 |
|---|---|
| v5_old.md | 20:44의 v5. "sound(s) like"를 줄이기 전 판이다. Ji가 v6에서 고친 곳만 가려내려고 되살렸다 |
| v6_snap.md | Ji가 막 복사해 만든 v6(20:47). 옛 v5와 본문이 같은지 볼 때 썼다 |
| v6_backup.md | Ji가 다 고친 v6. v7을 쓰는 바탕이었다 |
| v7_mine.md | 세션이 Ji에게 넘긴 v7의 본문. Ji가 고친 곳을 찾고, v7을 되돌릴 때 기준으로 썼다. 머리 칸은 비어 있다 |
| v7_backup.md | Ji가 v7 파일 안에서 여덟 줄을 고친 상태. FINAL을 만들기 전에 떠 두었다. 본문은 v8과 같다 |
| plan_backup.md | 레슨 계획(lesson_plan_input)을 고치기 전 사본 |
| data_v1.md | 수정 데이터의 첫 판. 검토를 받아 42행에서 48행으로 고치기 전이다 |

### 판과 기록을 쓴 것

| 파일 | 어디에 쓰였나 |
|---|---|
| tmp/fix.py | v5 초안에 곧이어 예외를 넣고 걸린 문장을 고침 |
| tmp/fix2.py | v5의 마지막 문장 고침 |
| tmp/rw.py | v5에서 되풀이되는 "sounds like" 예문을 다시 씀 |
| tmp/fin.py | v5의 마지막 한 줄과 기록을 맞춤 |
| tmp/idx.py | v5와 outline v3를 레슨 인덱스에 넣음 |
| idx6.py | v6을 레슨 인덱스에 넣음 |
| v7.py | v6에서 v7을 씀. voiceover로 바꾼 문장이 하나씩 들어 있다 |
| rec.py | v7의 화면 메모 한 문장, v6에서 v7 수정기록, 인덱스를 씀 |
| plan.py | Ji가 "응"한 레슨 계획 수정을 넣음 |
| final.py | FINAL, outline v4, 그 수정기록과 인덱스를 씀 |
| data.py | 수정 데이터의 표를 만들고, 인용문이 실제 판에 있는지 확인함 |
| data_tables.md | data.py가 만든 표. 수정 데이터 3절과 5절에 들어갔다 |
| write.py | 수정 데이터 첫 판과 세션 보고를 쓰고 outline v4의 Ji 확인을 적음 |
| write_data.py | 수정 데이터를 지금 판으로 다시 씀 |
| backup.py | 이 백업을 만듦 |

### 점검하고 센 것

| 파일 | 어디에 쓰였나 |
|---|---|
| tmp/chk.py | v5의 단어 수와 쓰지 않을 부호를 점검 |
| ear.py | v6과 v7에서 원래 단어와 바뀐 소리를 둘 다 말하는 문단을 찾음(voiceover 점검) |
| cnt.py | 판마다 FINAL에 그대로 남은 문장 수를 셈 |
| tmp/l.txt | v5를 끝낼 때의 링크 점검 결과 |
| lf.txt | FINAL을 만든 뒤의 링크 점검 결과 |
| tmp/lf.txt | 가장 나중의 링크 점검 결과 |

### v5_old.md를 되살릴 때 쓴 것

| 파일 | 어디에 쓰였나 |
|---|---|
| ext.py | 대화 기록에서 v5를 쓴 명령들을 꺼냄. 아래 cmd 파일이 그 결과다 |
| old.py | v5를 언제 고쳤는지 순서를 봄 |
| reb.py | cmd_113932.txt에서 v5_old.md를 만듦 |
| cmd_113932.txt | v5 첫 판을 쓴 명령. v5 전문이 들어 있다 |
| cmd_113958.txt | tmp/fix.py를 만들어 돌린 명령 |
| cmd_113959.txt | outline v2를 연 명령 |
| cmd_114000.txt | 레슨 인덱스와 앞 수정기록 둘을 연 명령 |
| cmd_114001.txt | outline 가이드를 연 명령 |
| cmd_114008.txt | tmp/chk.py를 만들어 돌린 명령 |
| cmd_114030.txt | tmp/fix2.py를 만들어 돌린 명령 |
| cmd_114037.txt | 레슨 계획의 Hangul-5 항목을 보고 outline v3의 링크를 받은 명령 |
| cmd_114153.txt | outline v3와 수정기록을 쓴 명령 |
| cmd_114215.txt | v5 주석 한 줄을 고친 명령 |

## 2_대화기록

| 파일 | 어디에 쓰였나 |
|---|---|
| 읽는용_대화.txt | Ji와 세션이 주고받은 말을 시간순으로 뽑은 것. 메모장으로 열린다. 자동 알림과 요약도 섞여 있다 |
| 대화원본.jsonl | 도구 결과까지 든 원본. 수정 데이터의 Ji 말을 여기서 옮겼다 |
| 딸린파일/subagents/model-calls/calls.jsonl.record | 대화가 길어 자동으로 요약될 때 프로그램이 남긴 기록 |

딸린파일/tool-results/ 안은 길어서 따로 저장된 읽기 결과다.

| 파일 | 어디에 쓰였나 |
|---|---|
| betty6z6l.txt | 레슨 인덱스와 v4. v5를 쓰기 전에 읽음 |
| bsx8bl173.txt | v3. v5를 쓰기 전에 읽음 |
| bunoefrt4.txt | 옛 v5와 v6의 차이. v7을 쓰기 전에 봄 |
| bvfpqbz75.txt | v6 전문. v7을 쓰기 전에 읽음 |
| ba37m19i8.txt | 레슨 계획에서 고칠 행. 레슨 계획을 고칠 때 봄 |
| bn8vnyls5.txt | 지난 셀프개선 자료와 agent 메모리. 셀프개선 기록을 제안할 때 봄 |
| btcp1ebk5.txt | 작업 로그, 보고 형식, 폴더 규칙. 세션 보고를 쓸 때 봄 |
| byk648lw9.txt | v4의 Ji 메모. 수정 데이터를 쓸 때 봄 |
| bm610eitb.txt | grilling의 질문과 Ji 답. 수정 데이터를 쓸 때 봄 |
| bfv66zagt.txt | 위 bm610eitb.txt를 다시 읽은 결과 |

## 3_고치기전사본

프로그램이 파일을 고치기 전에 자동으로 떠 둔 사본이다. 되돌릴 일이 있을 때 쓴다.

| 파일 | 무엇의 사본인가 |
|---|---|
| 9c5eec47a7eb5836@v0 | conversation_log, 12-26 19:54 |
| 5cf2df023a6e9c27@v0 | Hangul-5 레슨 인덱스, 12-26 20:41 |
| c3c6eac7ab17091f@v0 | 이름 장부, 12-26 23:56 |
| 312edada71b9b7d4@v0 | 레슨 계획, 12-27 00:02 |
| 2802deaf715e399e@v0 | Hangul-4 outline v2, 12-27 00:04 |
| f5023c329880e5b9@v0 | v8, 12-27 00:35. 머리 칸을 고치기 전이다 |
| command-copies.jsonl | 위 사본이 어느 파일의 것인지 적은 목록 |
