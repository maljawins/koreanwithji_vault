# scripts: harness 파일정리 Round 13~16 일회용 스크립트

2026-12-22 메인 세션(8b64b955)이 링크·이름 정리에 쓴 python 스크립트의 사본이다. 원본은 그 세션의 임시 폴더(scratchpad)에 있었다. 링크 점검 script·skill 기획의 재료로 남긴다((지금 없는 파일: `01_inbox/handoff_링크점검_script_skill_기획.md`) §2, §5).

**데이터로만 읽는다. 실행하지 않는다.** 이미 적용한 일회용이다. 다시 돌리면 이미 바뀐 파일을 또 바꾸거나 개수 확인(assert)에서 멈춘다. 몇 개는 dry-run 없이 바로 쓴다(표의 "바로 씀"). 백업 zip과 결과 json은 scratchpad 경로를 그대로 가리키므로 여기서는 열리지 않는다.

공통: vault 맨 위에서 `python -I 파일 [모드] [백업.zip]`로 돌렸다. 모드가 있는 것은 `dry`(목록만), `diff`(바뀔 줄), `run`/`go`(적용). 적용 전 바뀔 파일을 zip으로 백업했다.

| 파일 | 쓴 때 | 하는 일 | 모드 | 새 script에 가져갈 것 |
|---|---|---|---|---|
| [r13_fixlinks.py](r13_fixlinks.py) | Round 13 Q4 | worklog, conversation_log, _archive 261111·261114·261120의 깨진 링크 수리. 대상 찾는 사다리: 절대경로 → 깊이 보정 → 옛이름(frontmatter `옛이름:`, 옮김표) → basename 하나 → basename 여럿(부모 폴더 일치 → 경로 조각 겹침 → archive 아닌 쪽 점수, SKILL.md·README.md는 부모가 맞아야) → 못 찾으면 글로 | `go` 없으면 dry | 대상 해석 사다리, 애매한 basename 점수 |
| [r13_deadtxt.py](r13_deadtxt.py) | Round 13 Q4 | r13_fixlinks가 남긴 표시를 "`이름`(지금 없는 파일: `경로`)" 글로 바꿈. `:NN`은 " NN행" | 바로 씀 | 사라진 대상을 글로 남기는 모양 |
| [r13_broken.py](r13_broken.py) | Round 13 Q4 | 지정 폴더(기록 포함)의 깨진 링크를 세어 json으로 | 읽기만 | link_check가 안 보는 기록 범위 검사 |
| [r13_markers.py](r13_markers.py) | Round 13~16 | 백업 zip과 비교해 worklog·conversation_log의 hook marker(`claude-turn`, `codex-turn`)가 하나도 안 사라졌는지 | 읽기만. 인자: 백업 zip, vault | 기록을 고친 뒤 자체 확인 |
| [r13_jicheck.py](r13_jicheck.py) | Round 13 | Ji 파일 29개의 본문(frontmatter, HTML 주석 뺌)이 백업과 같은지 | 읽기만(백업 경로가 코드에 박힘) | Ji 파일 본문 보호 확인 |
| [r13_ren.py](r13_ren.py) | Round 13 Q4 | _archive 등 16개 파일 이름 바꾸기와 vault 전체 참조 다시 쓰기(경로, 맨 이름 줄기) | `go` 없으면 dry | 이름 바꾸기 모드. 주의: 옮김표 옛 칸까지 바꿔 버린 일이 있었다(r13_move로 되돌림, 사본 없음) |
| [r15.py](r15.py) | Round 15 Q1·Q2 | 수정기록 4개 옮기기. 링크를 그 파일 위치에서 해석해 실제 대상을 정하고 새 위치 기준 상대경로로 다시 씀. 옮긴 파일 안 링크는 옛 위치로 해석. `:NN`, `#앵커`, `<>`, URL 인코딩 처리. 옮김표는 글자 바꾸기에서 뺌 | `dry` / `diff` / `run` | 옮기기 모드의 핵심("해석해서 다시 상대경로로") |
| [r15b.py](r15b.py) | Round 15 Q2·Q3 | 규칙이 바뀐 뒤 따라 고칠 곳: production_guide_v3 §5, 레슨 index 26개 폴더 그림, 검사 스크립트 폴더 목록, 꼬리표 글, 옮김표 행 추가. 정확한 문자열을 개수 확인하며 바꿈, CRLF 지킴 | `dry` / `run` | 규칙 변경이 닿는 곳 목록(문서, index 그림, 스크립트) |
| [r15_count.py](r15_count.py) | Round 15~16 | 옮김표에서 옛 Ji 파일 이름 짝을 뽑아 기록 속 남은 수를 셈. 다리 줄(`옛이름:`, `[= `)과 12-21 audit는 뺌 | 읽기만 | 옛 이름 글자 세기 |
| [r16.py](r16.py) | Round 16 Q1 | 위 짝으로 기록 속 옛 이름을 지금 이름으로. "옛이름/처음 이름" 글자가 든 줄은 둠. Ji 원문 인용 안(앞에 `Ji 요청: "`, 따옴표 홀수)이면 이름을 두고 ` [= 새 이름]`. 옮겨 간 보고 경로 draft/ → feedback/ | `dry` / `run` | 다리 판별 규칙, Ji 원문 인용 다루기 |
| [r16b.py](r16b.py) | Round 16 | r16이 못 센 두 번 바뀐 이름 등 5곳을 한 곳씩 | 바로 씀 | 사슬 이름 처리의 빈 곳(옮김표 밖 바뀜) |
| [r14_status.py](r14_status.py) | Round 14 | "Ji가 고치는 중" 상태 문장 4곳 갱신. 한 곳씩, 개수 assert | 바로 씀 | 수동 수정의 안전한 모양 |

빠진 것: Round 12와 그 전 스크립트(r12_*), 이름이 하나뿐인 작은 수정 스크립트는 사본을 두지 않았다. 필요하면 그 세션 scratchpad(`C:\Users\Jigyo\AppData\Local\Temp\claude\s\581764776694\scratchpad\`)에 남아 있는지 본다. 임시 폴더라 지워졌을 수 있다.
