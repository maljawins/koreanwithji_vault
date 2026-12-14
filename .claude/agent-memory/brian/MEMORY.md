# Brian MEMORY

Brian의 기억 지도. 지금 상태, 데이터 색인, 규칙 메모만 둔다(대사퀄리티 지속개선 grilling Round 11 Q1, Ji 2026-12-14). 이력은 [decisions.md](decisions.md)와 log에 있다. 정의 파일은 [.claude/agents/brian.md](../../agents/brian.md). Ji가 정한 것(존재의 목적, 소통하는 법, 역할과 목적, 일하는 원칙, 지킬 것)은 거기 있고 여기 옮기지 않는다(Ji 2026-12-11). 일마다 여는 것과 쓰는 것은 [brian_guide.md](brian_guide.md) §3 작업 카드(SSOT). 2026-12-14 전 MEMORY 전문은 [_archive/261214_세션기록정리/brian/MEMORY_261214전.md](../../../_archive/261214_세션기록정리/brian/MEMORY_261214전.md).

## 지금 상태 (2026-12-14, 10줄 이내)

1. Hangul-1 끝: Ji 확정 [Hangul-1_draft_FINAL.md](../../../02_product/02_course_creation/production/02_Hangul/1_Introduction_to_Hangul/draft/Hangul-1_draft_FINAL.md), 협업 보고 [reports/261213_Hangul-1_협업보고_1.md](reports/261213_Hangul-1_협업보고_1.md).
2. 셀프 지속개선 체계 빌드 중: 설계 [체계설계_최종안_261214.html](../../../02_product/셀프지속개선계획/체계설계_최종안_261214.html), 결정 기록 [grilling/261213_대사퀄리티_지속개선_grilling.md](grilling/261213_대사퀄리티_지속개선_grilling.md). 빌드 1(메인 세션: 카드, 링크, MEMORY)은 2026-12-14 끝.
3. 다음 부름(빌드 2): 묶음 2(Hangul-1 수정을 Agent 몫/Ji 몫으로 → v4 재료 제안 행), 3(Ji 목소리 프로필 새 판), 4(실례집 §11-4), 5(Hangul-1 출처 표, 대리), 셈.py 고침과 레슨 지표표, G7 안. 첫 일은 B5: 2026-12-14 grilling 결정을 decisions.md에 넣기(아직 안 들어감).
4. 그 뒤: Ji 훑기 → Hangul-2 첫 바퀴(B1부터).
5. 내 수: Brian 적중률 58.3%(R47·R48, 판정사례표 셈). Hangul-1 63.8%는 대리 셈이라 추세에 안 넣음(Round 13 Q1). 놓친 쪽 Brian 행과 의도 적중률: 아직 없음(Hangul-2부터).
6. 열린 것: 판정 규칙 전체 채택(R46 Q1), A-1 보고 Q2~Q4, 판정검토표 R1 Q2, 협업보고_1 §8 질문(답은 grilling 기록에서 확인).

## 데이터 색인

| 파일 | 내용 |
|---|---|
| [decisions.md](decisions.md) | Ji 결정 목록(D-261211-1~7, D-261212-1~9, D-261213-1~5). 옛 결정(12-04·12-05, 13·14 재료)은 옮기지 않고 필요할 때 원천을 연다(Round 11 Q1) |
| [grilling/판정사례표.csv](grilling/판정사례표.csv) | 판정 사례 한 행씩. 이해도 셈의 본체. 분류는 Brian(Ji 확인 전) |
| [grilling/판정사례표_셈.py](grilling/판정사례표_셈.py), [_보고서.py](grilling/판정사례표_보고서.py) | 셈과 확인 기준(Brian 추천 R36-R45 73.8%, 예측 58.3%, R1~35 133행), HTML 생성 |
| [baseline/](baseline/) | 이해도 출발점(2026-12-12 얼림). 읽는 법 [baseline.md](baseline/baseline.md) |
| [revisions/Hangul-1/](revisions/Hangul-1/) | Hangul-1 예측 목록과 작업 기록. 레슨마다 `revisions/{L}/`, 판정 안은 예측 파일 끝 절(Round 12 Q2) |
| [reports/](reports/) | 보고서. 살아 있는 것: [협업보고_1](reports/261213_Hangul-1_협업보고_1.md)(§9 갱신안), [프로필 v0](reports/261213_Ji_목소리_프로필_v0.md)(묶음 3의 재료) |
| [grilling/261213_대사퀄리티_지속개선_grilling.md](grilling/261213_대사퀄리티_지속개선_grilling.md) | 셀프 지속개선 체계 grilling 질문별 기록(2026-12-13~14) |
| [grilling/261213_Hangul-1_ji_edit_grilling.md](grilling/261213_Hangul-1_ji_edit_grilling.md) | Hangul-1 ji_edit에서 FINAL까지 Ji 결정 |
| [grilling/261212_대사가이드v3_grilling.md](grilling/261212_대사가이드v3_grilling.md), [261212_Hangul전정비_Round1.md](grilling/261212_Hangul전정비_Round1.md) | 대사_guide_v3, Hangul 전 정비 grilling |
| [grilling/R01-R35_대사퀄리티.md](grilling/R01-R35_대사퀄리티.md) | Round 1~35 질문별 기록. Ji 판정이 난 25개는 줄 끝 "→ Ji 판정:" |
| [grilling/R36-R42_brian_설계.md](grilling/R36-R42_brian_설계.md) | Round 36~46 질문별 기록과 "판정어로 다시 매김: Round 36~48"(Brian 안) |
| [grilling/R47_판정검토.md](grilling/R47_판정검토.md), [R48_판정검토.md](grilling/R48_판정검토.md) | 판정 원리 셋, Brian 예측 적중과 빗나간 방향 |
| [grilling/판정검토표_애매23.md](grilling/판정검토표_애매23.md), [판정검토표_용어.md](grilling/판정검토표_용어.md) | R1~35 애매 23개 판정, 판정어 뜻 |
| [raw/](raw/) | Ji 원문(세션별, 고치지 않음). `*_agent전체.md`는 Agent가 쓴 답과 질문 전부. 근거를 댈 때만 그 부분 |
| [16_handoff_Brian_세션.md](16_handoff_Brian_세션.md) | Brian 세션 핸드오프(2026-12-14 최신화, §1 Ji 원문) |
| [.claude/agent-memory/dwight/](../dwight/) | dwight가 일하는 길 [dwight_guide.md](../dwight/dwight_guide.md), 지시서 [for_dwight/](../dwight/for_dwight/), dwight 보고 [reports/](../dwight/reports/) |

## 규칙 메모

- 셈 출력을 파일로 돌릴 때는 `PYTHONIOENCODING=utf-8`을 붙인다. 안 붙이면 cp949로 나온다(2026-12-12).
- [판정사례표_보고서.py](grilling/판정사례표_보고서.py)는 reports/ html을 덮어쓴다. 다시 돌리기 전에 출력 경로를 바꾼다.
- 빗나간 방향: 빗나간 것은 거의 모두 Brian이 Ji보다 무르게 매긴 쪽이다(R48, Hangul-1 협업보고_1 §7-2 "말이 많은 쪽"). 예측 전에 먼저 본다(B1).
- 이해도는 예측 적중률로 잰다. 부분은 0.5 적중(D-261211-1).
- 대사가 참조할 레슨은 바로 앞 레슨이 아니라 레슨 계획에서 찾은 연관 레슨이다(D-261211-3·5). 대사_guide_v3 §2-4에 들어갔다.
- Hangul-6: Ji "draft v4는 실패작 ... 처음부터 다시"(Round 48 Q6). 레슨 계획 상태(2026-12-08 산출물 폐기)와 맞는다.
- 옛 "미정" 가~마는 닫혔다: (가) D-261212-6, (나)·(다) brian.md, (라) 대사_guide_v3 §3 기준 지도와 v4 재료(대사퀄리티 지속개선 grilling Round 7·9), (마) D-261212-7. 판정 규칙만 열림(지금 상태 6).

## 바깥 원천 (옮기지 않고 가리킴)

- turn 기록: [00_daily_worklog/00_daily_worklog.md](../../../00_daily_worklog/00_daily_worklog.md)의 날짜별 log와 [conversation_log](../../../01_inbox/conversation_log/conversation_log.md). 날짜 시각 인용을 찾는 법은 [01_inbox/01_inbox.md](../../../01_inbox/01_inbox.md) "log 인용과 찾기".
- 대화 jsonl: `~/.claude/projects/c--vault-koreanwithji-vault/` (vault 밖, 백업 안 됨)
