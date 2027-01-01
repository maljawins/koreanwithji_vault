# Handoff: Numbers 레슨 계획 Ji 확인부터 이어 가기

- 쓴 때: 2026-12-30 18:08, 메인 세션(bb616271). 대상: Numbers 작업을 이어받을 다음 세션의 메인 agent.
- 지금 step: 레슨 제작 step 0(레슨 계획). Numbers-1~7 초안은 다 썼고, Ji가 질문 넷에 답했다. 레벨 확인은 아직 끝나지 않았다.
- **첫 할 일**: git 기록의 9월 Numbers 피드백 7개를 읽고, 레슨 계획을 어떻게 고칠지 Ji에게 제안한다. **제안만 하고 고치지 않는다**(Ji 2026-12-30).

## 1. Ji의 답 (2026-12-30, 원문)

> Q1~Q4: 응
> Q5: 피드백열어보는 것 OK. 바로 고치지는 말고 어떻게 고칠지 다음세션에서 제안하게 해줘.

| 질문(Round 20) | 정해진 것 | 상태 |
|---|---|---|
| Q1. 서수(첫 번째, 두 번째)를 어디서 가르칠까 | Numbers-3 | 레슨 계획에 확정 근거로 넣음 → 2026-12-30 저녁에 Ji가 Numbers-4로 바꿈 |
| Q2. 기간을 세는 말(두 시간, 삼십 분, 세 달)을 어디서 가르칠까 | Numbers-5. Numbers-4는 몇 시예요?로 예고만 한다 | 레슨 계획에 확정 근거로 넣음(4, 5 양쪽) |
| Q3. 요일, 오전/오후, 반, 주를 Numbers-5에 넣을까 | 넣는다 | 레슨 계획에 확정 근거로 넣음 |
| Q4. Numbers-6 식 읽기와 "etc"의 범위 | 삼 더하기 오는 팔 / 십 빼기 사는 육 / 이 곱하기 삼은 육 / 십 나누기 이는 오. etc는 소수점과 마이너스만, 루트와 제곱은 뺀다 | 레슨 계획에 확정 근거로 넣음 |
| Q5-1. Numbers-7을 다음 레슨 예고 없이 닫을까 | **답 없음.** Ji는 Q5에서 피드백 열람만 답했다 | 확인 필요 그대로. 다시 묻는다(추천: 예고 없이 Numbers만 닫기) |
| Q5-2. 9월 피드백을 열어 볼까 | 연다. 고치는 안은 제안만 | §3 |

## 2. 먼저 읽을 것 (이 순서로)

1. 이 문서.
2. [production_guide_v3.md](../../instructions/production_guide_v3.md)와 [input_guide.md](../../instructions/01_input/input_guide.md) 전체. 레벨 확인을 받는 법은 [input_guide.md §5](<../../instructions/01_input/input_guide.md#5. Ji 레벨 확인>)다.
3. [lesson_plan_input.md](../../production/lesson_plan_input.md)의 머리(칸 정의, 구분, 고칠 때), 코스 공통 표, `### Numbers` 절.
4. §3의 피드백 7개.

## 3. 9월 피드백 7개를 여는 법

디스크에는 없고 git 기록에만 있다. vault 맨 위에서 Bash로 읽는다(모두 짧다. 가장 긴 것이 약 1.6KB). 디스크에 되살리지 않는다.

```
B="_archive/course제작_streamline/2026-10-18/02_product/02_course_creation/01_lesson_spec/01_range_set/03_Numbers"
for f in 1_2_Number_systems/Numbers-1 2_Sino-Korean_numbers/Numbers-2 3_Native_Korean_numbers/Numbers-3 4_Dates_Time/Numbers-4 5_How_to_count/Numbers-5 6_Doing_Math_in_Korean/Numbers-6 7_Age/Numbers-7; do echo "=== $f"; git show "0836c806^:$B/${f}_range_set_feedback.md"; done
```

- **번호가 지금과 다르다.** 2026-11-03에 Numbers-4와 5를 맞바꿨다. 피드백의 Numbers-4(Dates & Time)는 지금의 Numbers-5이고, 피드백의 Numbers-5(How to count)는 지금의 Numbers-4다.
- 이 세션은 파일이 있는 것과 크기만 확인했고 내용은 읽지 않았다.
- 가져올 것: Ji가 무엇을 다루고 빼기로 했는지(범위). 가져오지 않을 것: range_set, topic_raw 같은 옛 작업 방식.
- 피드백은 기록 근거다. 확정 근거(Q1~Q4)가 앞선다. 11월의 outline_ji와 다르면 고르지 말고 둘 다 보이고 추천을 붙인다.
- 가장 필요한 곳은 Numbers-5, 6, 7이다. outline_ji가 없어서 Ji의 판단이 Curriculum Map V8의 짧은 메모뿐이고 나머지는 Agent의 추측(참고 행)이다. Numbers-7은 작업 기록([260930_log.md](../../../../00_daily_worklog/260930_log/260930_log.md) 3행)에 Ji가 나이 문화의 경계를 정했다고만 있고 내용이 없다.

## 4. 이어서 할 일

1. 피드백을 읽고 레슨 계획의 행과 맞대어 본다.
2. Ji에게 한 번에 올린다.
   - 고칠 안: 한 줄에 하나씩, 어느 레슨의 어느 칸에 무엇을 넣거나 바꾸거나 빼는지, 피드백의 어느 말이 근거인지.
   - Q5-1을 다시 묻는다.
   - 나머지 행(기록 근거, 참고)을 확정해도 되는지 묻는다. **Ji는 아직 이것에 답하지 않았다.**
   - 레슨 폴더 인덱스를 고쳐도 되는지 묻는다(아래 4번).
3. Ji가 "응"하면 고치고, input_guide §5대로 레벨 상태, 행의 구분, 코스 개요의 구분을 `확정 근거 날짜`로 바꾼다. 다른 섹션에 남긴 확인 필요 행(1-5, 1-13)은 바꾸지 않는다.
4. (Ji 승인 뒤) [03_Numbers/](../../production/03_Numbers/)의 레슨 폴더 인덱스 7개에 "이 레슨 항목은 아직 없다"가 남아 있어 이제 틀리다. Numbers-1~4 인덱스의 outline_ji 행에도 "레슨 계획 항목이 아직 없다"가 있다.
5. 레벨 확인이 끝나면 Numbers-1 outline으로 간다([outline_guide_v3.md](../../instructions/02_outline/outline_guide_v3.md)). 레벨 확인 전에는 시작하지 않는다. Numbers-1은 Hangul-7과 같은 방식으로 만든다. 순서는 production_guide_v3 step 3 "Hangul-7·Numbers-1 시험" 줄에 있다.

## 5. 알아 둘 것

- 만 나이: 2023-06-28부터 법과 공문서의 나이는 원칙적으로 만 나이다. raw와 Ji_draft에는 없어 Numbers-7에 참고 행으로 적었다. 술·담배, 병역 같은 예외가 지금도 그대로인지는 확인하지 못했다.
- Numbers-4에는 raw YT-Numbers-4-4보다 Ji의 teaching을 우선하라는 Ji 지시가 있다. 세네, 여서일곱, 예닐곱을 다시 묻지 않는다.
- 커밋하지 않은 것: 레슨 계획, production_guide_v3, 과정_기록, Hangul-7_temp_index, conversation_log, 이 문서. push는 Ji가 말할 때 한다.
- 이 세션의 기록은 [conversation_log.md](../../../../01_inbox/conversation_log/conversation_log.md)의 2026-12-30 17:52와 18:08 항목에 있다.
