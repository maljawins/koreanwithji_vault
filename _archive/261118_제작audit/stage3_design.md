# 3단계: 해결 시스템 설계안 (2026-11-18, Ji 검토 전)

## 핵심 방향
에이전트=저자 -> 에이전트=준비·번역·제작자. Ji=편집자 -> Ji=판단의 저자.
Ji 판단은 "Lesson Brief"라는 고정 칸 구조로, 에이전트 인터뷰를 통해 받는다(체계적 + 작고 빠름).
Ji의 수정은 규칙이 아니라 "수정 사례집"으로 쌓고, 매 레슨 다시 집필에 넣는다.

## 원인 -> 해결책
| 원인 | 해결책 |
|---|---|
| R1 입력 결손 | Lesson Brief 6칸 (기준 1~5 + 예문) |
| R2 역할 역전 | 집필 = Brief를 옮기는 일. Brief에 없는 판단은 만들지 않고 질문. 다듬기는 최소 |
| R3 정체성 역전 | persona 교체: Ji의 대본을 옮기는 ghostwriter. 원어민 1인칭 주장은 Brief 4칸에 있을 때만 |
| R4 도구 충돌 | 판정 기준은 Ji 기준 6개. anti-slop은 대사에서 대비 화법(brand §2) 예외. technical-video-script는 화면 지시만, "소리만 들어도 이해" 조항 제외 |
| R5 학습 루프 부재 | Process_Prompts STEP 4~6 응용: 매 레슨 초안 vs Ji 최종본 diff -> 사례집. archive의 기존 Ji 수정으로 사례집 초기값 |
| R6 기준 자료 오염 | examples의 AI 부분 표시, brand_voice_analysis는 기준 문서+사례집으로 대체 |

## Lesson Brief 6칸
1. 핵심 한 줄: 영어와 다르게 작동하는 지점 / 학생이 겪을 문제 (기준 1)
2. 학생 출발점: 이미 배운 것(약속한 이름), 이번에 미룰 것 (기준 3)
3. 뺄 것·묶을 것·보여줄 것(클립·화면) (기준 4)
4. Ji의 원어민 관점: 주관 감각, 개인 경험, 반박할 통념 (기준 5)
5. 흐름 뼈대: 소주제 순서 + 각 소주제가 답하는 학생 질문 (기준 2)
6. 핵심 예문
- 에이전트가 V8·직전 레슨 최종본·매핑 raw·사례집으로 칸마다 GUESS를 먼저 채운다.
- Ji는 질문 하나씩 확인·수정 (interview-me 방식: 질문 + 추측, 명시적 yes). 한국어로 답하거나 말로 답한다(Whisper 파이프라인 있음).

## 200레슨 흐름 (레슨 하나)
1. Claude 준비: V8 행, 직전 레슨 최종 대사, 매핑 raw, 사례집 -> Brief 초안(GUESS)
2. Ji 확인 1: Brief 인터뷰
3. Claude 집필: 맥락이 깨끗한 subagent에 Brief + 기준 문서 + 사례집 발췌만 -> 대사 전체
4. Claude 점검: 기준 6개로 자체 점검, Brief 칸이 대사에 다 있는지 대조
5. Claude 화면 지시: technical-video-script
6. Ji 확인 2: 소리 내 읽으며 수정, 고친 곳에 이유 한 줄(말로 가능)
7. Claude 학습: diff -> 사례집 추가. 기준 문서 변경은 Ji 승인 시만
- Brief는 여러 개를 미리 몰아서 받을 수 있다. 집필은 커리큘럼 순서.

## 외부 도구 판단
- claude-code-setup: 코드 저장소용 읽기 전용 추천기. 설치 불필요.
- find-skills 검색: interview-me(7만+), copywriting-tone-of-voice-creator(5.8K) 확인. 둘 다 레슨별 판단 누적 못 함. interview-me의 "질문 하나 + 추측" 방식만 vault 스킬에 가져옴. 설치 불필요.
- 웹: 강의 제작자들의 "말로 녹음 -> 전사 -> AI 대본 -> 사람이 목소리 복원" 흐름, "구조화된 입력이 날 녹음보다 결과가 좋다" -> Brief 칸 구조 근거.
- Claude Code 기능: vault 스킬 3개(lesson-brief, lesson-script, revision-learn), 집필용 subagent, AskUserQuestion으로 Brief 인터뷰.
- Curriculum Map 재정리: 지금 190행을 미리 고치지 않는다. Brief가 레슨 제작 때 필요한 판단을 채운다. 결과를 V8에 올릴지는 단일 출처 위치 결정 후.

## 적용 순서
0. 기준 문서 확정(1단계 결과) + examples AI 부분 표시
1. 사례집 초기값: 1-4 문답 16, 1-3 Claude v2 수정, 1-3 피드백 txt, 1-5 v2 Ji revision, 대사quality_control 10/22·10/23, 2-1 v2 복원
2. Brief 양식 + 인터뷰 절차(스킬)
3. 집필 지침 재작성(persona, 옮기기 원칙, 도구 위치)
4. 시험 2~3레슨
5. 결과 보고 후 확대 여부 Ji 결정

## 시험 계획 (제안)
- 레슨: 1-6 Pronouns(outline_ji 없음, 11/14 이전 방식 conti가 archive에 있어 비교 가능), 1-7 아니다(새 레슨, Ji_Draft 있음), 1-9 Verb 101(outline_ji 있음 -> "옮기기" 시험)
- 측정: Brief 인터뷰 시간, Ji 낭독 수정 시간(기준선: 1-3 약 2시간), 수정 중 구조 재작성 여부, 수정이 기준 몇 번에 해당하는지
- 성공 기준(제안, Ji 결정): Intro·구조를 다시 쓰지 않음, 수정 시간 기준선 대비 크게 감소, 두 번째·세 번째 레슨에서 같은 종류 수정 감소
