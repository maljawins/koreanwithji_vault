# 1단계 메모 (세션 임시)

## Ji 확인 답변
- 1-1, 1-2, 2-1, 2-2 examples: Ji 직접 초안
- 1-1: examples/1-1_how_korean_works.md -> 1-1_conti.md(Ji가 읽으며 문구 수정 + AI 문장 손봄 + technical-video-script로 화면 지시) -> 1-1_conti_v2 = 최종본
- 2-1 conti: examples 기반, 미완성

## 사업 본질
- ICP: 영어권 성인, K-pop/drama 입문, 단어는 아는데 한 문장도 못 만듦, 한 번 좌절한 15%, baby처럼 기다리기 싫음 (brand §4)
- 약속: Translation Trap 탈출, Language Core, 한국인처럼 생각 (brand §3)
- 페르소나: coach/guide, 학생과 같은 길을 먼저 걸은 가이드 (brand §1, §5)
- jargon 대신 Ji식 비유와 재명명 (brand §2, §6-3)
- brand §8은 포인터만. 02_course_creation 지도도 "재설계 중", 집필 기준 없음

## 목표 기준 글 관찰 (Ji 문장의 특징 후보)
1. 학생 머릿속 반론/오해를 먼저 꺼내고 받아친다: "some people think...just English in reverse. But not entirely true" / "some people say Don't worry about particles" / "You might be thinking, What does a topic have to do with contrast?" / "At this point you're probably wondering about the fourth one"
2. 원어민으로서의 1인칭 권위 + 겸손한 한정: "I say TENDS to be because not official grammar rule... as a native speaker, I've found it true most of the time" / "most Koreans aren't even aware of this rule. I wasn't either" / "I came up with this acronym myself"
3. 이유(logic)를 일상 직관으로 증명: "everyone says time and space, not space and time" / "You can't 'good' a pizza" / "Who am I to say how YOU feel"
4. 학생의 시장 경험 비판(다른 자료들의 혼란): "they throw around words like formal, polite, honorifics without defining them" / "I've seen so many people and resources misuse the term honorific"
5. 구체적 생활 장면: 맥주 심부름 "Well, about that" Stop right there / 군대 요 / 엄마에게 반말, 고등학생에게 존댓말 / 먹방 지수
6. 강조 대문자(발화 강세 표시): CAN, TENDS, NOT, CLOSE, ABOUT, DOES, IS
7. 범위 조절(Calibrate)을 솔직하게: "that's WAY too advanced", "I won't go too deep", "this is an oversimplified explanation"
8. 감정 케어 + 격려: "I can only imagine how confusing", "congratulations...something to be proud of", "Trust me, it will click"
9. Ji 고유 프레임 명명: STLOHV, TSV, Rule of Three, signboard(Go Billy 인용 출처 밝힘), [Well, about noun]
10. 문장 리듬: 짧은 단정 + 구어 연결어 (Now, So, Well, yes, But, Okay, All right, Stop right there.) 강의실 말투
- 의심: 2-1 Closure(467-491), 2-2 Summary(218-236)는 voice가 다름("Those roles help us understand the other patterns we saw", "The verb you choose affects how the rest of the sentence fits around it") -> AI 작성 추정, Ji 확인 필요
- 1-1 example -> v2 변화: 3번 소주제 "At home, I ate chicken"/"I'm not in love with her" 예시를 v2에서 "Ate I at home chicken"/"chicken at HOME"으로 교체(Ji가 바꾼 것인지 확인?), "Korean is verb-final language" 문장 삭제, "intuition and vibe" 문단 삭제

## worklog
- 261001~261014: 대사 피드백 없음. range_set/topic_raw/topic_shaped 파이프라인(원본 발췌 정리)과 도구 도입(Superpowers 15개, Taskmaster). 261014 CLEAR+4MAT를 lesson_design_method에 넣음(1-1, 2-1, 2-2 Ji Draft 분석 기반)
- 관찰: 10월 전반 노력은 대부분 "자료 발췌·추적" 앞단. 단계 6개(range_set→topic_raw→topic_shaped→lesson_spec→OUTLINE→DRAFT)
- 10월 작업 주체는 Codex(codex-turn marker). Claude Code는 11월부터?
- 261015: 1-1 DRAFT 첫 작성. 기준 = brand §8 + humanizer + get-to-the-point (!! 학생 대사에 간결화 스킬 적용) + Ji Draft·Amira 발화. 리뷰 기준 = 교수·커뮤니케이션·학습효과 (목표 명확성, 적용 질문, 화면 동기화). 리뷰가 "voice"를 보지 않음. 개선 = outline_rules_update / draft_rules_update 규칙 추가. 1-1 DRAFT는 Ji가 이미 쓴 원고가 있는데 에이전트가 새로 씀
- 261015: Brand Voice GitHub 스킬 검색(별 1000+), humanizer(blader) 설치. -> vault 밖 도구 탐색은 이미 해봄
- 261016: Ji Word 1-1 Draft에 CLEAR·4MAT 주석 (golden sample 작업)
- 261019: 코스 지침 5단계로 통합, 239개 파일 보관. 1-3 OUTLINE+대사 (humanizer 교정)
- 261020: Ji Shorts 24편 Whisper 받아쓰기 -> brand_voice/ji_yt_shorts (말투 참고용). Teaching(교수법 영상) 변환 파이프라인에 큰 노력
- 261021: 1-3/1-4/1-5 OUTLINE v2·대사 v2 (4MAT·CLEAR 지침), 1-4 v3 "지시서 없이 독자 판단" 실험. examples 주석 md 4개. Ji_Draft 70개 중 Amira 복사본 12, Intro만 참고
- 아직 Ji의 대사 문장 피드백 원문 없음. 매번 대응 = 지침/주석/단계 추가
- 261022: workspace audit, 외부 자동 메모리 OFF. 1-3/1-4/1-5 대사 품질 진단 -> 원문 피드백은 _archive/draft_reset_20261111/대사quality_control.md (꼭 읽기). Ji 지적: "Ji_draft는 완성 대사부터 메모까지 다양 -> 보존/재설계 양자택일 불가". Ji_draft 52개 판정: 보존 17, 부분보완 32, 재설계 3. 1-18 Plain Form 샘플 (Ji_draft 없는 레슨 접근)
- 261023: 1-18 Draft에 Ji 상세 피드백 -> 1-18_revision_approach.md (원인 분석). 핵심 = "상황에서 전달하는 메시지" 중심. OUTLINE_new: Ji 최소 입력 -> Agent 상세 설계
- 261024 20:05 **Ji가 직접 꼽은 문제 4개: 의도·범위 추론 오류, OUTLINE 요구 누락, 어색한 말투, 수기 작성 부담.** 목표 = "최소 입력으로 한 번의 요청에 원하는 수준의 대사". 1-3 Draft: 활용형 연결 누락, "today" 잔존(반복 금지어?)
- 261025: Instruction_1025 (1-1~1-8 range_set에서 공통 판단 기준 도출), 1-3~1-8 OUTLINE·Draft 12개 한 번에, process_document
- 261026: **Ji 정정: 말투 기준 = examples 2-1·2-2 + Olleh rebelz 전체 transcript. 1-1 기존 영어 대사와 1-2는 말투 기준 아님** (왜? Ji 확인 후보). humanizer 필수. 1-9 OUTLINE·Draft
- 261027: instruction_renew 4단계(자료확인/학습범위/OUTLINE/대사) 샘플
- 261101: Hangul outline_agent v1~v3 파일명 정리
- 261102: 1-10 Draft 진단 (Ji: "outline_ji의 메시지 누락·발화 흐름·말투·CLEAR/4MAT 문제"). 발견: 두 사람 대화 형식 강제로 "One says/The other says" 35회씩, 조건·예측 연결 손실, 주석 누락. 지도에 "1-1 golden sample 수준 반복 제작" 목표 명시
- 261103: workflow_diagnosis_1102.md (archive). 원인 4개: 메시지 전달 손실, 형식 강제, 버전 상태, 검수 실패. + 입력 자료 진단(커리큘럼 공란·보유 불일치, range_set 역할 혼재). **Ji 정정: 01_raw의 Ji_draft는 outdated -> 현재 의도 근거 금지, 교수 방식·용어·비유 참고만.** outline_ji 한국어는 영어로 의미·이유·조건·강조 보존 번역
- 261105~261107: V8 커리큘럼 동기화 대량 작업. Ji: 범위 확장 지적, 완료 보고 부정확 정정
- 261109: 4단계 지시서(raw_aggregate/contents_org/outline_agent/draft_agent). 말투 기준 = GOLDEN SAMPLE 4개 + Olleh_rebelz, Amira 말투 모방 금지, Writing Style + humanizer. 에이전트 persona 추가(교육 전문가, 잘 팔리는 강의 제작자, 영어 원어민 한국어 독학자)
- 261110: 1-3 OUTLINE v2 (Ji 피드백 22항목), Draft v1/v2. Ji 지적: "장면이 먼저, 설명 나중" -> 설명 먼저 예시 나중 (92줄 듣기 신호 예). **19:07 Ji: 1-3 Draft의 부자연스러운 영어 문장과 연결을 Ji가 직접 고치느라 약 2시간.** 연구: 레슨 내용과 Ji 발화 예시의 역할 분리, 수정 전후 발췌 재사용, A/B 비교+수정 시간 측정 제안. YouTube 대본 제작법(Process_Prompts 등), Gemini 리서치, Anti-Slop 스킬화. 23:02 1-5 "examples 수준" 시험 집필 후 지침 역산
- 261111: 1-5 Draft v2/v3. 도구 겹겹: Writing Style 플러그인 + humanizer + anti-slop + style_guide.md. **Ji 지적 1: Polite speech 도입에서 이미 알려준 예문 뜻 반복, 앞 문장의 예고를 이어받지 못함.** 진단: 학생이 이미 아는 것·직전 문장이 남긴 질문 반영 못함, "예문 뜻 무조건 설명" 규칙이 문맥보다 우선. **Ji 지적 2 "Take 가수": 짧은 명령형으로 예문 투입 vs 학생에게 설명하며 전개하는 말투.** 1-5_draft_v3_problem.md: 의도·설명 관계 손실, 문맥 부적합 정형 문장, 설명 전개와 분리된 문체 처리, 부분 수정+자체 완료 판정 반복
- 261112: 산출물 리셋. 1-3/1-4 production(대사+화면 prompt). **Ji: v1 대사 부자연스러워 실제 레슨에 사용 불가** -> v2 "연속된 낭독 대사 먼저 집필" 접근. revision_process.md. 1-3 Claude Draft v2 (Writing Style+humanizer+anti-slop, get-to-the-point·adhd는 대사에 미적용)
- 261114: Codex -> Claude Code 전환. course_workflow_plan(v1, v2). Ji 결정 "anti-slop과 examples 충돌 시 anti-slop 전면"(이후 instruction_v2에서 뒤집힘). 1-4/1-5 conti(11-14 폴더). **1-4 revision Q&A 16개 (Ji 원문 이유) = 최고 증거:**
  - #3 "Take another look"->"As you can see": 학생은 영상을 본다. 화면이 해결하면 대사로 설명 안 함(Show don't tell)
  - #3a 뜻 풀이: which means water 삭제, 누구 means who 유지(다음 문장 맥락), 핵심은 흐름과 맥락
  - #4 TTMIK 예문 copycat 금지, raw 예문은 진도보다 고급, 더 쉬운 문장. 고급이면 disclaimer
  - #5 Level 1부터 한글 발음법 안 알려줌
  - #8 "Korean hears it" 언어는 hear 못함 어색, "Remember where..." 뜬금없는 명령조
  - #9 "perfectly fine" 다음 문장 대비를 미리 꺼냄 + 쓸데없이 긴 말
  - #10 "there are always exceptions" 더 자연스러운 말 골랐을 뿐
  - #13 "and that's okay" 있지도 않은 불안을 달래는 억지 공감
  - #14 "someone you just met" 논리상 불필요. **전체 맥락과 흐름의 자연스러움 최우선, 흐름 깨는 말 X, 필수적인 말 O**
  - 1c/#6/#11: "규칙으로 만들지 말 것" 여러 번
  - 21:04 **Ji: 규칙은 표면 워딩이라 충돌·부자연스러움 우려.** 에이전트 묶음: 학생 상태 잘못 가정 / 원어민 말하기 기준 부재 / 커리큘럼 위치 미확인 -> instruction_v1
- 261116: instruction_v2 (anti-slop보다 맥락상 자연스러움 우선; Ji_draft 흐름 좋으면 따름; yt/HTSK는 word for word 복사만 금지). 1-1_conti(Ji 수정본 기반 화면지시) -> v2. 1-4 outline_agent -> Ji 피드백(Intro 예시 빼라, 이에요/예요·Numbers 언급 삭제, BTS 금지) -> 1-4_conti -> Ji revision(Intro: 맥락 맞는 내용, 무관한 yes/no 삭제, 접속사, 학생을 you로) -> v2. "What would you like?" 한 단어 대답은 영어로도 무례 -> 상황 교체
- 261117(log 2026-11-17): 1-5 line 103 한 줄에 6번 왕복 (후보 5 -> 재작성 5 -> Ji 한국어 의역 3 -> Ji 영어 검토 -> 필수요소 후보 4 -> "끊긴 여러 문장 말고 한 문장 구어체" -> Ji 2문단 다듬기). **2-1_conti.md: 에이전트가 examples 2-1을 "다듬음"(괄호·nunchi·오역 정리 등) -> Ji가 v2에서 "대사는 examples 2-1 문장 구조·표현 그대로, 최소 연결어만" 지시 = 에이전트 다듬기 거부 증거.** 2-1_conti_revised: Ji가 54행까지 한국어로 쓴 Intro(작성자 기록상 Ji로 추정, 확인)

## 파일 작성자 (기록 근거, Ji 확인 대기)
- 1-4 (4_Short_response/): conti=에이전트 11/16 instruction_v2 / conti_revision=Ji 직접 수정(Intro 중심) / conti_v2=에이전트가 Ji 수정 반영+전체 다듬기
- 1-5 (11-14/): conti=에이전트 11/14 instruction_v1 / script_revised=Ji 수정 후 에이전트가 같은 파일에 덮어 다듬음(11/16) / v3=에이전트가 이저그 삭제
- 2-1: conti=에이전트(examples 다듬기) / revised=Ji? / v2=에이전트(examples 원문 복원)
- 1-4 (11-14/): conti=에이전트 11/14, script_revised=Ji 수정+에이전트 8곳 다듬기

- 10월 패턴: 문제 생길 때마다 새 지침 버전(OUTLINE_new, Instruction_1025, instruction_renew, rules_update...) + 한 번에 여러 레슨 생성. 낭독 검수 "미실시"가 거의 모든 항목에 반복
