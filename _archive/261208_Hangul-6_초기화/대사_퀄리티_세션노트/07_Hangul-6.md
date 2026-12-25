# 07. Hangul-6 기록 분석 노트

작성: 기록 분석 subagent (2026-12-08). 대상: Hangul-6 레슨 계획, outline1 v1~v8, outline2 v1~v4, outline v1~v4, draft v1~v3, 관련 log.
출처 등급: [Ji 원문] Ji가 직접 쓴 글 / [로그 요약] worklog·conversation_log·수정기록의 Agent 요약 / [Agent 해석] Agent 문장과 이 노트의 해석.
경로는 vault 루트 기준, `파일:줄`.

## 1. 흐름 (시간순)

1. **12-04 outline1 v1~v8, outline2 v1~v4 (메인 세션 Agent).** Ji 피드백을 받아 판을 올렸다. outline1 v8과 outline2 v4는 12-04 Ji 확인. 언어는 13:28~13:38에 정했다: 1차 한국어, 2차는 한국어 서술에 영어 용어로 시험. `00_daily_worklog/261204_log/261204_log.md:81~149`(항목 머리 줄), 특히 `:102`, `:110`.
2. **12-05 Ji 취지.** Hangul-6은 가이드를 만들려고 특별히 피드백을 준 레슨이고, 가이드의 취지는 Ji가 outline 1차만 입력해도 되게 하는 것 [로그 요약]. `01_inbox/conversation_log/conversation_log.md:156`. 같은 날 대사 작업을 가이드 작성과 병행한다는 언급 `:90`.
3. **12-06 10:32 draft v1 (메인 세션 Agent, 모델 기록 없음).** 입력은 outline2 v4만. 대사_guide_v2는 아직 없었다. 톤 기준은 1-1_draft_v7_FINAL, 판단 기준은 대사_guide_v1과 ji_intention §2, humanizer 1회. `conversation_log.md:186~189`, `draft/Hangul-6_draft_v1.md:9~12`.
4. **12-07 12:22 영어 통합 outline v1.** 2차가 한국어라 대사가 나빴는지 시험하려고 outline을 영어로 옮겼다. 내용은 더하거나 다듬지 않았다. `conversation_log.md:194~199`.
5. **12-07 12:31~12:36 draft v2 (subagent Sonnet, 맥락 없음).** 입력은 영어 outline 사본(시험 표시 뺌), 1-1 v7, 대사_guide_v1, ji_intention §2, humanizer. 대사_guide_v2는 열지 않게 했다. `conversation_log.md:202~216`.
6. **12-07 12:37~12:39 작성 보고서.** 같은 subagent의 접근 보고서. 메인 Opus가 쓴 진단 5가지를 앞에 붙였다. `draft/Hangul-6_draft_v2_작성보고.md`, `conversation_log.md:219~227`.
7. **12-07 13:33 메인 진단.** v1·v2의 원인 A~H와 지적 안 된 문제 6개. 나중에 `draft/대사퀄리티_진단_261207.md`로 옮겨짐 `:230~235`. 이 파일 본문은 읽지 않았다.
8. **12-07 16:24 Ji 피드백.** 진단은 헛다리. 남는 것은 "좋은 영어의 기준이 없다"와 "가이드 원칙의 재료". 퀄리티 목표를 Olleh rebelz로 잠정 결정 `:237~242`.
9. **12-07 18:30~20:47 가이드 규칙.** claude-video 조사 중단, interview-me 전환(18:30). outline v2·v3(19:06, 19:45), 질문·제안·직접 명령을 서술로 바꾸는 규칙과 예외(20:12~20:39), 학생 머릿속 질문 예외(20:47).
10. **12-07 20:52~21:22 사실의 무게.** 무게는 싣는 법이 아니라 판단 기준으로 정함. outline v4를 두괄식으로 씀(21:15), Ji OK(21:22). outline_guide_v2 새 판.
11. **12-07 22:58 대사_guide_v2 작성**(247행). 23:51 시험: 맥락 절을 뺀 가이드 사본과 outline v4 사본을 맥락 없는 Sonnet에 줌.
12. **12-07 23:54 draft v3 (subagent Sonnet, 맥락 없음).** 쓴 Agent의 자기 점검이 로그에 있다(§4). `draft/Hangul-6_draft_v3.md`, `conversation_log.md:383~387`.
13. **12-08 11:13 Ji.** "Hangul-6 draft v1~v4 전부 실패. 대사 가이드에 원칙이 너무 많은 것이 원인 중 하나." 11:26에 새 판은 `draft/Hangul-6_draft_v4.md`로 정함. v4 파일은 노트 작성 시점에 없었다 `:395~405`.

## 2. draft별 표

| 판 | 만든 방식 | Ji 반응 | 그 뒤 바뀐 것 |
|---|---|---|---|
| v1 (12-06) | 메인 세션 Agent, 모델 기록 없음. 입력 outline2 v4만. 가이드 없음. 대사_guide_v1, ji_intention §2, 1-1 v7 톤, humanizer 1회 [로그 요약] | 12-07 12:22 "퀄리티는 총체적으로 쓰레기(피드백은 나중)" [로그 요약] `:195` | 파일은 시험 기록이라 안 고침. 13:33 진단 대상. 16:24에 진단은 헛다리 |
| v2 (12-07, blind) | subagent Sonnet, 맥락 없음. 영어 outline v1 사본, 1-1 v7, 대사_guide_v1, ji_intention §2, humanizer. 대사_guide_v2 안 엶 [로그 요약] `:202~205` | 짚은 문장: "Remember that article?"(질문), "Let's put the pieces together."(제안), "Take 김치..."(직접 명령) [로그 요약] `:304~319`. 18:30에 명령문+결과 금지 예정 `:256~263` | 질문·제안·직접 명령을 서술로 바꾸는 규칙과 예외 둘이 대사_guide_v2 §5로 들어감(20:20~20:39). v2 파일은 안 고침 |
| v3 (12-07 23:54) | subagent Sonnet, 맥락 없음. 가이드 v2 사본(맥락 절 뺌), outline v4 사본 [로그 요약] `:385~387` | Ji의 구체 반응은 로그에 없다. 12-08 11:13 "v1~v4 전부 실패"만 있다 `:395~397` | 12-08 11:26 Round 2: v4 새 판과 작성 기록, 작성 전 이해 요약 `:401~405` |

## 3. Ji 원문과 Ji 반응

**[Ji 원문]** 이 폴더에 Ji가 직접 쓴 메모는 확인하지 못했다. outline의 Status와 Marks, draft의 `Agent:` 주석은 모두 Agent가 쓴 것이다. Ji 발언은 로그에 [로그 요약]으로만 남아 있다.

**[로그 요약] Ji 반응 (시각순)**
- 12-07 12:22 v1 "퀄리티는 총체적으로 쓰레기". `conversation_log.md:195`
- 12-07 16:24 진단 A~H와 지적 안 된 문제 6개에 대해 헛다리. `:237~242`
- 12-07 18:30 "명령문 + 결과"("Take 김치", "Put them together and you get")는 금지 예정. "대화하는 척"도 넣을 예정. 전할 것은 맥락에 맞게(레슨 전체, 문단 사이, 문장 사이). 예문 피드백(첫 대사는 주제로 매끄럽게 진입, Scottish 반전 강조, "비로소", 뜻 변화로 가는 연결고리)은 어느 판의 문장인지 로그에 없다. `:256~263`
- 12-07 19:23 정확성: 뜻을 정확히 담는 단어, clarity, conciseness. 학생은 영어로는 성인. "tense partner"는 Agent가 지어낸 말. outline은 흐름을 읽는 자료이고 대사 표현은 따로 쓴다. `:279~285`
- 12-07 19:45 "the degree to which"는 글 어투 문제라 뺀다. `:286~290`
- 12-07 20:12 "전할 것은 전할 것의 모양으로 말한다"는 처음 읽는 Agent가 이해 못 한다. `:298~303`
- 12-07 20:20 질문, 제안, 직접 명령을 명시해 피하고 서술로 쓴다. `:304~308`
- 12-07 20:29~20:39 예외는 당부의 말 하나. rhetorical question은 정말 필요할 때만. 하지 말 말 대신 할 말을 예로 든다. "뚝뚝 끊긴 segmented sentence 여러 개 대신 한 문장으로". `:309~318`
- 12-07 20:47 학생이 품을 의문을 짚는 예외를 허용. 앞서 Ji는 "which makes you wonder"를 억지 예측으로 봤다고 정리됨. `:319~323`
- 12-07 20:52 무게 기준은 싣는 법이 아니라 판단 기준. 싣는 법을 정하면 표현 폭이 좁아진다. `:324~329`
- 12-07 21:22 outline v4 OK. `:345~350`
- 12-07 22:43 Olleh rebelz는 잠정 목표. 통째로 따라 하지 않고 가져올 것만 가져온다. `:352~357`

**Ji가 구체 문장을 짚은 곳 (대조)**
- "which makes you wonder": v2 `draft/Hangul-6_draft_v2.md:27`. v3에는 `Hangul-6_draft_v3.md:36, 52, 72, 98`에 네 번.
- 명령 + 결과: "Take 김치 ... Put them together and you get 김칫국." v2 `:96`. 같은 구조가 v1 `Hangul-6_draft_v1.md:183`("Take the ㅅ off 나뭇, and you get 나무"), v2 `:175`, v3 `Hangul-6_draft_v3.md:102`에도 있다.
- 질문: "Remember that article?" v2 `:195`. v1·v3에는 질문문이 없다(grep 확인).
- 제안: "Let's put the pieces together." v2 `:141`.
- 사실의 무게: Scottish 반전과 1933 "wasn't until"은 v3 `:12`에 처음 나온다. 근거는 outline v4 1-1 중심 줄 `outline/Hangul-6_outline_v4.md:4`와 12-07 21:15 `:340~343`.

**Olleh rebelz에서 가져올 것 (로그)**
- 12-07 19:06 `:265~272`: 단어 수준(standardize, determine, transform, implement, advancement, precisely, it's evident, retain, perspective), 설명의 clarity, 짧고 정확한 표현 하나로 알차게("The rest is history", "essentially simplified").
- 12-07 20:39 `:314~318`: 끊긴 segmented sentence 대신 한 문장. 예 넷은 Agent가 고른 것 [Agent 해석].
- 12-07 20:47 `:319~322`: 질문 예외에서도 Olleh 가져올 것 OK.
- 대사_guide_v2 §6(`대사_guide_v2.md:107~112`)이 넷으로 줄였다: 정확한 단어, clarity, 짧고 알찬 표현, 이어진 생각을 한 문장에.
- **transcript 경로**(`대사_guide_v2.md:219~220`, 파일 존재 확인): `02_product/01_raw/01_by_level_lesson/02_Hangul/6_Spacing_Special_Rules_띄어쓰기_사이시옷/02_yt_md/Olleh rebelz_Why Does Korean Have Spaces (But Chinese & Japanese Don’t).md`. Numbers 1_2 폴더의 `Olleh rebelz_Korea’s Two Number Systems Explained.md`도 있다(Numbers 2·3·6 복사본).

**Ji의 본질 발언 (로그).** 12-07 19:23: "outline의 본질은 대사 Agent가 레슨 흐름과 논리를 보게 하는 것이지 표현을 가져다 쓰라는 것이 아니다" `:279~285`. [로그 요약].

## 4. 반복된 패턴 (v1 → v3)

1. **명령 + 결과.** v1 `:183`, v2 `:96`·`:175`, v3 `:102`. Ji가 금지하기로 한 구조다(18:30, 20:20). v3는 가이드 §5가 대체 예를 준 뒤(`대사_guide_v2.md:87`)에도 이 구조를 썼다. 쓴 Agent의 자기 점검도 이 줄을 짚었지만 고치지 않았다(`conversation_log.md:385~387`).
2. **속마음 예측 "wonder".** v1에는 없다. v2 `:27`, v3 `:36, 52, 72, 98`. 가이드 §5 예외 2("실제로 품을 의문")에 맞는지 의심스럽다 [Agent 해석].
3. **질문.** v1에 없고, v2 `:195` 한 번, v3에 없다. 질문은 v2에서 한 번 나왔고 v3에서 사라졌다.
4. **같은 당부를 세 번.** "memorizing the spacing rules" 류가 v1 `:70`, `:197`, v2 `:66~70`, `:195`, v3 `:36`, `:112`. outline의 Disclaimer와 Closure가 같은 당부를 짚으라고 해서 생긴 반복이다 [Agent 해석].
5. **outline 문장 옮김.** "what this knowledge is for"가 v2 `:111`, v3 `:64`에. "pieces"가 v2 `:141`, v3 `:80`에 있다. v3 자체 점검도 7-1 "pieces"를 짚었다. 로그 행 번호(53행, 268행)는 파일 줄과 맞지 않았다 [Agent 해석].
6. **Agent 자기 점검의 한계.** v2 `:88`의 "a moment ago"는 작성 보고서에서 스스로 짚었다. v3 점검은 머릿속으로만 했고 파일에 남지 않았다.

## 5. 관찰 [Agent 해석]

**Hangul-6 기록으로 본 Ji가 원한 대사.** 학생이 왜 이 말을 듣는지 납득하게 맥락을 주는 대사. 문장 사이 논리와 무게(중심이 들리게)가 있고, 표현은 outline을 베끼지 않고 정확하고 짧다. 명령이나 질문으로 학생에게 일을 넘기지 않는다. 기준은 Olleh rebelz 잠정.

**Agent가 계속 틀린 것.**
- 금지 대상을 **모양**으로 본다. 명령+결과, "wonder", 질문을 피하면 다른 모양으로 되풀이된다. Ji가 준 판별 질문 "서술로 바꿔 보기"를 쓰지 않는다.
- 가장 큰 공백은 "좋은 영어"의 기준(12-07 16:24). v1과 v2의 톤 기준은 1-1 v7이었다. 목표는 Olleh rebelz로 바뀌었다(12-07 13:33 진단이 이 차이를 짚었다). 대사_guide_v2 머리는 그 뒤 고쳐졌다(`대사_guide_v2.md:11`).
- 맥락 없는 subagent에게 가이드를 줘도 v2와 v3의 패턴이 같았다. 입력 언어, 맥락, 가이드 버전과 무관하게 같은 모양이 나온다.

**가이드가 정교해졌는데 나아지지 않은 이유 (가설, 모두 추측).**
- 가설 A. 규칙을 금지 목록으로 읽는다. §5가 명령과 질문을 막고 예를 들수록 Agent는 예 주변의 모양만 피한다. 근거: v3 `:102`는 예를 받고도 같은 구조를 썼다.
- 가설 B. 좋은 기준이 Agent에게 없다. 가이드는 transcript를 열지 말라고 한다(`대사_guide_v2.md:11`). 기준을 볼 수 없으면 "좋은 영어"는 모양의 금지로 대체된다. 근거: 16:24의 "기준이 없다"와 22:43의 "가져올 것만".
- 가설 C. 무게와 맥락은 가이드 규칙으로 받지 못한다. v3는 outline v4 중심 줄을 따라 쓰지만 문단마다 세기가 비슷하고, 같은 당부가 세 번 나온다(`:36`, `:112`). 근거: §4-4.

## 6. 확인 못 한 것

- v4 파일이 없다. Ji의 "v1~v4 전부 실패"(12-08 11:13)가 v1~v3인지 v4를 가리키는지 모른다.
- v3에 대한 Ji의 구체 반응이 로그에 없다.
- 12-07 18:30 예문 피드백이 어느 판의 문장인지 로그에 없다.
- 로그 행 번호와 파일 줄 번호가 다른 곳이 있다(자기 점검 "53행" → v3 `:102`). 이 노트의 줄은 grep으로 확인했다.
- v1 작성 모델과 pre-humanizer 판(scratchpad)은 없다.
- `draft/대사퀄리티_진단_261207.md`와 `draft/Hangul-6_draft_v2_작성보고.md` 본문은 읽지 않았다. 로그 요약만 참고했다.
- raw transcript 본문은 읽지 않았다(지시대로 경로만). "YT-Hangul-6-3"이 Olleh 파일과 같은지 확인하지 못했다. 로그는 파일명을 밝히지 않는다.
- 10-22·11-02 Olleh 지정 이력은 이 노트 범위 밖이다.
- conversation_log 1~180행은 Hangul 관련 줄만 grep했다. 날짜 worklog는 12-05 이후 폴더가 없다.
- 대사_guide 계보는 담당 밖. 이 노트가 본 것: 대사_guide_v2 §1(논리 분담), §5(명령·질문·제안 → 서술, 예외 둘), §6(Olleh 넷), §9(용어), 맥락 절(`:172~214`)이 Hangul-6 로그에서 왔다.
- outline v4 Status 줄이 아직 "before Ji's check"다(`outline/Hangul-6_outline_v4.md:4`). 레슨 계획은 Ji 확인 2026-12-07(`lesson_plan_input.md:417`). 어느 쪽이 맞는지 확인하지 못했다.
