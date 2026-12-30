# 00_daily_worklog 인덱스

> 이 폴더는 **날짜별 작업 로그를 저장하고, 과거 작업을 빠르고 정확하게 추적하기 위한 색인**이다.
> Ji가 하루 마감을 요청했을 때 이 파일의 인덱스 표와 해당 날짜 로그를 함께 갱신한다.
> 최종 갱신: 2026-12-30 (12월 21~29일 기록 반영)

---

## 폴더 구조

```
00_daily_worklog\
├─ 00_daily_worklog.md      ← 이 파일. 폴더 인덱스 + 날짜별 작업 요약 표
├─ YYMMDD_log\
│   └─ YYMMDD_log.md
└─ (이후 YYMMDD_log 폴더가 하루 단위로 계속 추가됨)
```

---

## 각 항목의 역할

| 항목 | 역할 |
|---|---|
| [00_daily_worklog.md](00_daily_worklog.md) | 이 폴더의 인덱스. 날짜별 로그로 가는 링크와, 각 로그의 작업 항목을 한 줄씩 요약한 표를 담는다 |
| `YYMMDD_log\YYMMDD_log.md` | 해당 날짜의 작업 로그 원본. 그날 있었던 작업을 항목별로 정리한다 |
| [01_inbox\conversation_log\conversation_log.md](../01_inbox/conversation_log/conversation_log.md) | 작업 중 Ji와 에이전트가 주고받은 요청·답변을 실시간으로 남기는 곳. 하루가 끝나면 이 내용을 근거로 YYMMDD_log.md 파일을 갱신한다 |

---

## 활용 방식

1. 작업 중에는 [01_inbox\conversation_log\conversation_log.md](../01_inbox/conversation_log/conversation_log.md)에 요청·답변을 실시간으로 남긴다.
2. Ji가 하루 마감을 요청하면 그 내용을 바탕으로 `YYMMDD_log\YYMMDD_log.md`를 작성한다.
3. 동시에 이 파일의 인덱스 표에도 해당 날짜의 행을 추가한다.
4. 시간이 흐른 뒤에도 AI가 과거 특정 일일 노트를 추적하여 "정확히 언제, 어떤 방식으로 작업을 시작하고 수행했는지" 빠르고 세밀하게 찾아낼 수 있게 한다.

---

## 인덱스

날짜 칸은 해당 날짜 로그로 연결된다. 한 행은 그날 작업 전체를 요약한다. 시간별 상세 작업은 각 날짜의 `YYMMDD_log.md`에서 확인한다.

| 날짜 | 목적 | 처리결과 | 비고 |
|---|---|---|---|
| [260830](260830_log/260830_log.md) | 유튜브 영상 → .md 변환 작업의 korean/tech 투트랙 설계: 스크립트·규칙서 완전 분리 결정, 두 트랙 가이드 작성·현행화, `_vault_setup` 폴더 인덱스 작성 | 완료 | vault 루트 경로 계산 버그 발견·수정. tech 스크립트 신규 작성은 미완으로 남김 |
| [260831](260831_log/260831_log.md) | tech_yt_md_pipeline.py 신규 작성·검증, 출력 폴더 구조 개편(convert_O/convert_F), 실제 배치 변환 11건 실행 | 완료 (일부 대기) | O=9 F=2, 누적 비용 $0.368(약 496원). tech xlsx 행 수 불일치·exemplary 미확정 항목 남음 |
| [260901](260901_log/260901_log.md) | 260831 밤부터 돌아가던 tech 배치 변환(row 5, 8~12)이 새벽에 끝나는 것을 확인 | 완료 | 새 작업 지시 없음. 지연 원인(긴 영상 + GPU 순차 처리)만 확인, 결과는 260831 배치에 포함된 수치와 동일 |
| [260902](260902_log/260902_log.md) | 에이전트 지침 체계 전체 재구축: vault 운영 지침서(CLAUDE.md)와 각 폴더별 index 작성. 문서를 index와 본문으로 분리해 Single Source of Truth 확립 | **초안 완성 (미확정)** | 신설 3개 + 재작성 8개. CLAUDE.md는 [03_tech/01_CLAUDE.md](../03_tech/01_CLAUDE.md/) 지침 6개를 종합해 172줄로 작성. 전부 Ji 검토 대기 상태이며 확정된 것이 아니다. [02_course_creation.md](../02_product/02_course_creation/02_course_creation.md)와 SKILL.md는 미착수 |
| [260903](260903_log/260903_log.md) | hook 자동화·skill 5종 설치로 지침 체계 마무리, `01_raw` 대청소(빈 폴더 275개·중복 Amira_Source 44개·orphan 2개 삭제), `02_course_creation` 생산 라인 전면 재설계(`brainstorm.md`·`work_plan.md`·`lesson_design_method.md` 신설), 예전 vault 유령 백링크(`concept_` 등) 446건 전량 제거 | 완료 (일부 Ji 결정 대기) | `01_raw` 최종 1,746개(`01_by_level_lesson` 1,727개), 빈 폴더·깨진 링크 0건. `brainstorm.md` 결정 5건(DP-2~DP-6)이 남아야 STEP 3 이후 진행 가능 |
| [260904](260904_log/260904_log.md) | 미조치 항목 정리(CLAUDE.md 하드룰·SKILL.md 2종), STEP 1 미정사항 12건(DP-3~DP-12) 전건 결정 확정, `02_course_creation` 문서 3분할 재구성([glossary.md](../02_product/02_course_creation/glossary.md)·`course_plan.md` 신설, `brainstorm.md` 재작성, index 221→61줄) | 완료 (Ji 판단 4건 대기) | 실측으로 레슨 폴더 196개·빈 폴더 0개 확정(이전 보고 194는 Windows 경로 끝 `...` 문제). 새 gotcha 발견: raw의 `Mapped Ji Lesson`이 구 커리큘럼 번호(848개 파일). `02_lesson_spec/` 신설했으나 아직 빈 폴더 |
| [260907](260907_log/260907_log.md) | 260904 로그·인덱스 갱신, raw `Mapped Ji Lesson` 구 번호 848건 삭제(하드룰 3 예외 적용, Ji 컨펌), `brainstorm.md` Q1~Q3 결정 반영(RAW_DIGEST 존치+Transcript 제외, 하드룰 6·트랙 밖 파일 Ji 직접 처리) | 완료 | 삭제는 raw가 git 미추적이라 diff로 안 잡힘. 로그 자체가 그날 0바이트로 남아 2026-09-13에 소급 작성 |
| [260908](260908_log/260908_log.md) | vault 전체를 실측 기반으로 훑어 `to_do.md` 신설(117줄) | 완료 | 문서-실제 불일치 3건 발견(Ji_draft 보유 39개, 파일럿 빈칸 0개, work_plan.md 이동 이미 완료). git 미추적 리스크를 처음 리스크로 올림. 로그는 2026-09-14 소급 작성 |
| [260910](260910_log/260910_log.md) | `to_do.md`를 index·라우팅 체계에 정식 편입(6개 파일 수정), 작성 요령 8개 항목 신설 | 완료 | 하드룰 1 충돌(수시 업데이트 vs 확인 필요)을 "세션 끝 1회"로 해소. CLAUDE.md 196줄 준수. 로그는 2026-09-14 소급 작성 |
| [260911](260911_log/260911_log.md) | Fable 세션용 vault 점검 + L2-01 관통 테스트 prompt 계획 수립(점검 3개+테스트 7개) | 완료 (계획만, 실행 대기) | 점검으로 심각 2건(git 미추적, [kor_yt_md_pipeline.py](../_vault_setup/01_md_convert/_scripts/kor_yt_md_pipeline.py) 실행 시 죽음) + 문서 정합성 8건 발견. vault 파일 변경 없음. Ji 결정 대기 6건(Q-A~Q-F). 로그는 2026-09-14 소급 작성 |
| [260913](260913_log/260913_log.md) | `course_plan.md`를 강의 제작 계획의 유일한 출처로 재편(`brainstorm.md` 내용 흡수, 244→472줄), 문서 구조를 3층에서 outline·draft 분리한 4층으로 개정. STEP 순서 재편(재료 모으기 → 개념 indexing+`topic_shaped` 병행 → Schema+`spec_done` → OUTLINE/DRAFT → 확장, STEP 1~5를 1~6으로) | 완료 (`to_do.md` 동기화 대기) | `to_do.md`가 옛 STEP 순서 그대로라 새 계획과 어긋난 채 하루 마감. 남은 결정은 J-1(spec 작성 전 git 정리 여부) 하나. 실 산출물은 여전히 0장 |
| [260914](260914_log/260914_log.md) | `to_do.md`를 STEP 2 재료 모으기 기준으로 재작성하고, 누락된 260908·260910·260911 날짜 로그를 소급 작성. 2026-09-04~13 conversation 기록 18건을 날짜 로그로 이관·정리 | 완료 | J-1(Git 정리)은 당시 대기였으나 2026-09-15 GitHub 첫 백업으로 완료. 변환 파이프라인 보류 2건만 conversation_log에 남김 |
| [260915](260915_log/260915_log.md) | GitHub 첫 백업, lesson_spec 생산라인 재설계, 5종 index 파일별 Ref_No 정비, tracking 구성, 파일럿 기준 확정 | 완료 | `01_by_level_lesson` 1,706개 파일 등록. 파일럿은 44개 레슨·533개 raw 파일이며 VSL·Intro는 제외. 다음은 Ref_No frontmatter 반영과 개념 조사 |
| [260916](260916_log/260916_log.md) | Ref_No 최종 대조·raw frontmatter 반영, 파일럿 개념 전수조사용 `01_concept_index.xlsx` 빈 구조 생성 | 완료 | 1,706개 Markdown의 Ref_No 확인·반영 완료. 다음은 44개 레슨·533개 raw 파일의 개념 조사와 Ji 범위 검수 |
| [260917](260917_log/260917_log.md) | 개념 조사·`range_set` 규칙 정비, Hangul 외부자료 4개를 레슨별 복사본·Ref_No 기준으로 편입 | 완료 | `01_by_level_lesson` 1,711개, 파일럿 538개로 갱신. Hangul 1·3·4·6의 `06_ext_sources` 복사본 4개는 별도 index·tracking 시트에서 관리 |
| [260918](260918_log/260918_log.md) | `Ji-1-6-1` 매핑 보완, `pre-concept` push, 개념 정의·등록 규칙 교정, Hangul 1 매핑 자료 전체 재조사 | 검토용 결과 완료, 확인 8건 대기 | Hangul 1 자료 17개 검토. 개념 31개·근거 82개·이름 근거 42개 기록. 레슨 범위는 미확정 |
| [260923](260923_log/260923_log.md) | concept index 제외 workflow 적용, 중복 자료 선별표 구축, DMS-0001~0010 샘플 발췌 | 완료, Ji 검토 대기 | 중복 후보 266묶음·888개 사본. DMS-0001은 Ji 작성, DMS-0002~0010 39행 Agent 제안 완료. JSON 구조는 xlsx 검토 뒤 결정 |
| [260925](260925_log/260925_log.md) | `course_plan_update.md` 기준 작업지시서·tracking 갱신, 기존 계획·backup archive 이동, DMS-0001~0010 선별표 표현 정리 | 완료, Ji 검토 대기 | concept index는 제외. 확정된 레슨만 `range_set`으로 진행. `course_plan.md`와 tracking backup 2개는 `_archive`에 보관 |
| [260926](260926_log/260926_log.md) | 영상 중심 `range_set` 기준으로 코스 계획 통합, DMS를 중복 매핑 확인용으로 변경, 44개 파일럿 레슨에 검토 카드·Ref_No 구간표 적용 | 검토 초안 완료 | 538개 Ref_No·993개 구간 후보. 사용 후보 422·보류 78·제외 후보 38. 원문 내용 적합성·Ji 경계 검토 전이라 44개 status는 `raw_mapped` |
| [260927](260927_log/260927_log.md) | 44개 `range_set` 카드의 raw 링크·Ji 질문·전체 매핑 근거 정비, Hangul 피드백 확인과 Hangul-5 `topic_raw` 시범 | Hangul-5 시범 완료, 나머지 검증 진행 중 | 마감 시 538개 Ref_No·930개 구간. 44개 중 Hangul-5만 `topic_raw`. Hangul-6 피드백 확인 대기 |
| [260928](260928_log/260928_log.md) | Hangul 1~4·6 `topic_raw`, 출처별 설명 보존 규칙과 skill 2종 정리, Numbers 1~7·Level 1·2 자료 판정 | Hangul 6개 `topic_raw` 완료, 38개 레슨 잠정 판정·Ji 경계 검토 대기 | 파일럿 44개, Ref_No 539개, 선택 구간 714곳. Numbers-6·Level 2-8 자료 부족과 Hangul-4 발음 충돌 검토 필요 |
| [260929](260929_log/260929_log.md) | Numbers 피드백 반영 준비와 Hangul `topic_shaped` 방법 설명 | Ji 요청으로 Numbers 작업 중단. 산출물 수정 없음 | Numbers 피드백 7개와 기존 자료를 읽은 단계에서 중단 |
| [260930](260930_log/260930_log.md) | Raw 이동·복사 6건 정본 반영, Hangul·Numbers 원문 발췌 갱신, Level 3~12의 1차 `range_set` | 9개 레슨 발췌 갱신으로 `topic_raw` 전체 12개. Level 3~12 카드 149개는 잠정 판정 | 전체 카드 193개·Ref_No 1,677개. Numbers-6 근거 보강, Level 1~12 경계 검토 대기 |
| [261001](261001_log/261001_log.md) | `topic_shaped` 계획과 산출물 형식 문서화, 9월 29·30일 작업 마감 | 완료 | 당시 `topic_raw` 완료 레슨만 다음 단계로 넘기는 기준을 세움 |
| [261003](261003_log/261003_log.md) | Level 1-1~4 피드백 반영과 `topic_raw` 원문 발췌, 1-5 피드백 확인 | 1-1~1-4 완료. 전체 `topic_raw` 16개, `raw_mapped` 180개 | 1-5의 YT-1-5-2 `60~52줄` 확인 대기 |
| [261007](261007_log/261007_log.md) | vault 내부 Superpowers·Taskmaster 준비, Level 1-5~1-11 `topic_raw`, Draft까지의 제작 과정 검토 | 1-5~1-11 완료. 전체 `topic_raw` 23개, `raw_mapped` 173개. 개선 계획은 채팅 제안 | Ji의 지정에 따라 10월 8일 새벽 작업 포함. 보고서 파일과 정식 `topic_shaped` 산출물은 아직 없음 |
| [261009](261009_log/261009_log.md) | `range_set_review.xlsx`에 193개 카드의 구간별 2,595행 반영, Ji feedback 대조, Numbers-6 범위 확인 | 일부 확인 대기 | Numbers-6 판정 이유 1셀 쓰기 실패와 부수 파일 삭제 미완을 기록 |
| [261012](261012_log/261012_log.md) | Level 1-12 `topic_raw` 작성 및 `range_set-1-12` branch 백업 | 완료 | 처음의 tag 해석을 branch로 바로잡아 push |
| [261013](261013_log/261013_log.md) | range_set 검토 정본을 단일 workbook으로 정리, 1-1 단일 파일럿 지시서 수정, Ref_No 원문 링크 반영 | 완료 | 이전 44개 파일럿 범위가 당시 `course_plan.md`에 남아 있었음 |
| [261014](261014_log/261014_log.md) | CLEAR·4MAT 교수 설계 기준 개정, 1-1 `topic_shaped` 작성 및 원문 줄 링크 적용 | 완료, Ji 검토 대기 | 출처 간 용어·조건 차이는 OPEN으로 유지 |
| [261015](261015_log/261015_log.md) | 1-1 `lesson_spec`·OUTLINE·DRAFT 작성, 교육·소통 검토 후 수정, 대사 스킬 교체 | 초안·수정 완료, Ji 검수 대기 | 실제 낭독과 학습 효과는 미확인 |
| [261016](261016_log/261016_log.md) | 1-1 Word Draft 후반부 CLEAR·4MAT 식별과 원본 보존 주석 사본 작성 | 주석 사본 완료 | 문법 정확성·최종 샘플 채택은 검증하지 않음 |
| [261019](261019_log/261019_log.md) | 코스 제작 지침을 다섯 단계로 통합하고 1-3 OUTLINE·대사 초안 작성 | 문서·초안 완료, Ji 낭독 대기 | 이전 절차 239개 파일 보관, BEATS 미작성 |
| [261020](261020_log/261020_log.md) | Teaching 두 영상 변환, Ji Shorts 24편 받아쓰기, Transcript 줄 대조와 코스 지시서 정리 | 변환·기록 완료, 내용 검수 대기 | Python 3.12 가상환경 생성 실패, Transcript 4행은 `확인 필요` |
| [261021](261021_log/261021_log.md) | 4MAT·CLEAR 지침 반영, Level 1 대사 v2·1-4 v3 작성, Ji Draft 출처·Intro 조사 | 산출물 작성, Ji 검수 대기 | 레슨별 학습 범위 분리 계획은 승인 대기 |
| [261022](261022_log/261022_log.md) | workspace 감사 후 보관 정리·index 갱신, 대사 품질 진단·Ji_draft 판정, 구 1-18 샘플 | 기록·산출물 작성 완료, Ji 검토 대기 | 기존 메모리 삭제·앱 재시작과 pre-audit-1022 원격 반영은 최종 확인 미기록 |
| [261023](261023_log/261023_log.md) | pre-arrange-1023 백업, Level 1 변경 계획, 제작 접근·OUTLINE 샘플, Ref_No 링크 복구 | 백업·문서·엑셀 작성 완료 | 실제 개편은 10월 24일. Excel 링크 클릭 미검증 |
| [261024](261024_log/261024_log.md) | Level 1 개편, 레슨별 학습범위 이관, 1-3 Draft와 제작 과정 논의 | 개편·동기화 완료, 대사 검수 대기 | 첫 시트 현행·둘째 시트 구판. raw 변경은 해당 작업 한정 승인 |
| [261025](261025_log/261025_log.md) | Instruction_1025, 1-3~1-8 OUTLINE·Draft와 레슨별 제작 과정 기록 | 작성 완료, Ji 검수 대기 | 범위 이동 미확정·학습범위 정본 미갱신·낭독 미실시 |
| [261026](261026_log/261026_log.md) | 제작 과정·판단 기준 설명, 1-1 영어 번역 사본·1-9 OUTLINE·Draft | 작성 완료, Ji 검수 대기 | Word 페이지 검수 미실시. 기존 1-9 학습범위·구간 미갱신 |
| [261027](261027_log/261027_log.md) | 미마감 로그 이관, 코스 제작 작업지시서 샘플 4종 작성 | 이관·샘플 작성 완료 | 실제 레슨 제작·낭독 시험 미실시 |
| [261101](261101_log/261101_log.md) | Hangul-1~7의 Ji·Agent OUTLINE 파일명과 버전 정리 | 파일명 변경 및 버전 확인 완료 | Hangul-3~6의 Agent 파일은 v1~v3로 재배치 |
| [261102](261102_log/261102_log.md) | 1-10 Draft 품질 점검, 제작 지도 갱신, 전체 workflow 진단 계획 | 점검·지도 갱신·범위 확정 | Hangul을 포함한 Draft 17개 진단은 11월 3일 완료 |
| [261103](261103_log/261103_log.md) | 제작 workflow·입력 자료 진단, Numbers 순서·매핑 반영, Ji_draft 사용 기준 정비 | 진단·Numbers 변경·지침 반영·확인 순서 Excel 완료 | 커리큘럼맵·선택표 재설계는 논의 단계, 개선 후 제작 시험 대기 |
| [261104](261104_log/261104_log.md) | 10월 27일·11월 1~3일 미마감 기록 정리 | 대화 31건 이관 및 인덱스 연결 완료 | 기존 미조치 항목 보존 |
| [261105](261105_log/261105_log.md) | 11월 4일 daily log 작성 기록, 커리큘럼 V7 → V8 원본 적용, curriculum-update 스킬 생성·vault 전용 이동 | 완료 | V8 적용은 721개 파일 변경, 65개 레슨 번호·소속 변경, 현행 자료 1,508개·제외 179개 반영. 이후 11월 6일에 일부 수치가 정정됨 |
| [261106](261106_log/261106_log.md) | 수동 자료 검수·V8 추가 변경 후속 계획, 동기화 일시 중단과 범위 확장 지적, 완료 보고 정정, Ji 수동 정리 기준 동기화 마무리, Ji 메모 누락 자료 Excel 작성 | 완료 | 동기화 마무리 후 커리큘럼·현행 폴더 각 193개, 자료 1,743개. Ji 메모 누락 목록은 1,223행. 이전 1,721개 한정 완료 보고는 정정됨 |
| [261107](261107_log/261107_log.md) | Korean Course Curriculum Map V8의 outline_ji·Ji_Draft 보유여부를 실제 파일과 대조해 갱신 | 완료 | outline 14개, Ji_Draft 64개 보유. 보조 시트는 수정하지 않음 |
| [261109](261109_log/261109_log.md) | 커리큘럼·자료 번호 정렬과 Ref_No·인덱스 동기화, 1-17 중복 삭제 반영, 레슨 제작 4단계 작업지시서 작성·보강, 1-3·1-4 raw_aggregate·contents_org·첫 OUTLINE 작성 | 완료 | 지시서 4개(raw_aggregate·contents_org·outline_agent·draft_agent)와 제작 지도 반영. 실제 품질 개선은 미입증 |
| [261110](261110_log/261110_log.md) | 1-3 OUTLINE v2·Draft v1·v2, OUTLINE·Draft 피드백 기록 지침, Draft 말투·흐름 개선 연구와 Gemini 프롬프트, Draft 작성 지침 재설계, 1-5 시험 Draft | 작성 완료, Ji 검수 대기 | 1-3 Draft v1은 복원하고 설명 선행본을 v2로 분리. 실제 낭독·영상 단계 확인은 미실시 |
| [261111](261111_log/261111_log.md) | 1-5 Draft v2·v3 작성, 필수 문체 도구·style_guide 지침 추가, Draft v3 문장 연결 실패 진단, 받침-sensitive 용어 추가 | 작성·진단 완료 | v3의 문장 연결 문제를 진단해 이후 작성 리셋의 근거가 됨 |
| [261112](261112_log/261112_log.md) | 엑셀 임시 작업 폴더·node_modules 삭제 영향 확인, 레슨 대사 제작 리셋 후 인덱스 갱신, 1-3·1-4 제작 샘플과 1-3 Claude Draft 낭독 대사 v2 | 완료 | node_modules 문의는 설명만 수행 |
| [261114](261114_log/261114_log.md) | Draft 지침 정리와 v4 작성, 1-5·1-6 Draft, Codex에서 Claude Code로 vault 전환, 레슨 영상 콘티 workflow 계획, 1-4 수정본 revision 질문 답변 기록, instruction_v1.md 작성 | 작성 완료, Ji 검수 대기 | find-skills 설치 문의는 승인 대기로 기록됨(이후 설치됨). 1-5·1-6 콘티는 다음 세션으로 인계 |
| [261116](261116_log/261116_log.md) | 1-5 수정본 정리와 conti_v3, instruction_v2.md, 1-1 콘티 생성·피드백 반영·v2 분리, 레슨 번호 낭독 규칙, 1-4 outline_agent·콘티·v2 | 작성 완료, Ji 검수 대기 | 1-4 콘티에 직전 turn 수정 4곳이 디스크에 없던 점을 보고만 함 |
| [261117](261117_log/261117_log.md) | 1-1 콘티 v2 작성과 나/저·object 예문 정리, 11월 5~16일 기록 이관, 1-5 line 103 대체 대사 후보, 2-1 콘티 작성·v2(흐름 재배치) | 작성 완료, Ji 확인 필요 항목 있음 | 2-1: 지민이예요, BTS 예문, "The pencil is…" 오역, "(nunchi)", "To sum up" 확인 대기. 1-5 line 103은 후보만 제시하고 파일 수정 없음 |
| [261118](261118_log/261118_log.md) | CLAUDE.md 에이전트 설정·의도 원칙 추가, glossary.md 신설, 대사 퀄리티 진단 1~3단계, lesson_topic_agent 시트 Level 1 작업(subagent 13개) | 완료 (Level 1 20행 시트 반영, Ji 확인 요청) | CLAUDE.md 189줄. 1-6 파일 불일치는 Ji 별도 세션 처리. 백업은 vault 밖 `_backup` |
| [261119](261119_log/261119_log.md) | Level 1 레슨 15~17 순서 변경, production_guide.md 작성, 나머지 레벨 lesson_topic_agent 작업(Level 8까지), 1-1_conti_v3 | 부분 완료 (시트 128행, Level 9~12 미반영) | 5시간 한도 2회 소진으로 중단·재개. 순서 변경은 raw 폴더·Ref_No·인덱스 4종·V8 동기화, 본문 바이트 동일 확인 |
| [261120](261120_log/261120_log.md) | Level 9 작업 착수, ji_edit모음.md 작성, 1-1 v4 점검·v3tov4 분석, v5 작성, agent_edit 접근법 문서와 Ji 지적 분리 | 작성 완료, Ji 확인 대기 | Level 9 subagent 12개 결과와 시트 반영은 기록 없음. v5의 "setting first"·소주제 3 축약 구간은 Ji 확인 대기 |
| [261121](261121_log/261121_log.md) | Level 9 작업자 재개와 시트 반영, 대사_guide_v1.md 작성·보강, production_guide.md 절차 가이드 정리, 1-1 패턴 진단과 1-1_index.md 갱신, 1-1 draft v6·v7 작성, 1-2 대사 v1 1단계 착수 | 작성 완료, 1-2 1단계는 진행 중 | lesson_topic_agent 시트 140행(Level 10~12 미반영). 1-1은 v7까지 작성, 낭독·검수 미실시. 1-2는 B2까지 결정 |
| [261122](261122_log/261122_log.md) | 1-2 대사 v1 1단계 검토 계속: 도입부 정리, 질문 순서 변경, 옛 말투 세 개 설명 재작성 | 1단계 진행 중, draft 미작성 | 하게체 판단과 하소서체 표현 등 Ji 확정 대기. 결정 기록은 1-2_v1_agent_approach.md |
| [261123](261123_log/261123_log.md) | 밀린 worklog(11-21~22) 이관. 1-2 v1 1단계 재작성(제목·용어, 도입~Terminology). 대사_guide에 보여 주기 전 점검(§9)·영어 원어민 설정 추가. interview 스킬 조합 결정과 lesson-coauthor-interview 계획. 1-2 v1 핸드오프 prompt 작성과 새 세션 시작, Terminology 구간 Ji 피드백 반영 | 진행 | 1-2 v1 Terminology 미정 4개 확정까지 |
| [261124](261124_log/261124_log.md) | 1-2 v1 Terminology부터 Formality·Informal·politeness 정의·high/low 전환·옛 말투 셋·도입·그래프·plain form 섹션까지 Ji 피드백으로 확정하고 draft에 반영 | 진행 | plain form 섹션 Ji 피드백 반영 중 |
| [261125](261125_log/261125_log.md) | 1-2 v1 plain form·존댓말 섹션 확정, 요소 섹션 초안. 학생 영어 수준 설정 기획. 대사_guide §4 논리 위반(That's why 등) 진단과 블라인드 시험 prompt. 1-2 v1 handoff prompt_03으로 재개 | 진행 | 요소 섹션 Ji 피드백 반영 |
| [261126](261126_log/261126_log.md) | "본질" 정의와 대사 작업의 본질 문장, CLAUDE.md §6 고도화, 대사_guide §0·§1-2 개편. 1-2 v2 프롬프트와 v2 인터뷰(레슨 핵심, 이름, 관계 요소, rank), 1-2_draft_v2 작성. 골든 샘플 작업방식 재설계(청자 Agent, 버전별 edit_log) plan 확정 | 완료(재설계 plan 확정) | 1-2 v2 세션에서 원어민 설정 미적용 재발 |
| [261127](261127_log/261127_log.md) | advisor 설정, humanizer를 vault로 옮기고 anti-slop 정리, 대사_guide §2 질문 금지, CLAUDE.md §6 근본 방식 예시. 1-2 v3~v8(청자 Step 5, v4 땜질 진단과 재발 방지, production_guide_v2 갱신, draft 점검 hook). glossary에 땜질 추가 | 1-2 v8 작성까지 | 땜질 사례는 근거표 방식-2 행 04·05 |
| [261128](261128_log/261128_log.md) | 두 repo 작동 원리 정리, 대사 작성 프로세스 정리, 1-1 조사 wrap. 1-2 v8 ji_edit 검토와 That's why 오류의 근본 원인, 실수 기록. Politeness level 섹션 재설계. dialogue_selfcheck hook과 humanizer 단계, v9 selfcheck·edit_log | 1-2 v9 작성 | selfcheck hook은 12-01에 보관·해제 |
| [261130](261130_log/261130_log.md) | 1-2 v9→v10 작업 흐름 확인, v9tov10 edit_log 생성 | 완료 |  |
| [261201](261201_log/261201_log.md) | CLAUDE.md 개편(grilling 인터뷰 7라운드, tech_expl.md 분리). ji_intention 설계와 ji_intention.md·근거표 작성. production_guide v3 설계 인터뷰 시작 | 완료, v3 설계 진행 | selfcheck hook 2개 보관·해제 |
| [261202](261202_log/261202_log.md) | production_guide v3 설계 인터뷰(Q1~Q58)와 production_guide_v3.md 작성, CLAUDE.md §1-1 레슨 제작 통합. input_guide 인터뷰(I1~I16) 시작 후 중단. outline_guide 인터뷰(O1~O21)와 outline_agent_필요사항 | production_guide_v3 작성, input_guide 보류 | input_guide는 outline_guide 뒤로 |
| [261203](261203_log/261203_log.md) | input_guide 재개(I17~I45), 시트 읽기 버그 수정. 본질 점검 장치(CLAUDE.md §6-5, essence_check hook). 레슨 계획 형식과 한글 섹션 레슨 계획 작성, Ji 레벨 확인. raw 표준 발음법·맞춤법 발췌 | 완료 |  |
| [261204](261204_log/261204_log.md) | input_guide 갱신 실행. Hangul-6 outline 1차 v1~v8·2차 v1~v4(Ji 확정). outline_guide grilling(Round 0~6)과 초안. 문서 정리 grilling(Round 7~13): glossary 본질, Hard Stop 5 재작성, 근거 재정의, 빈 가이드 맥락·self_check_system·과정_기록, 작업 문서 13개를 삭제 대기 폴더로. 11-23~12-04 log 마감 | 완료 | [_삭제할_문서](../_archive/261205_레슨제작설계_작업문서정리/_삭제할_문서/) 삭제와 production_guide_v3 "검토할 것"은 Ji 결정 대기 |
| [261205](261205_log/261205_log.md) | production_guide_v3 "검토할 것" 9개 grilling Round 1~3. 후속 핸드오프 A·B·C(열람 원칙, [_archive/261205_lessons정리](../_archive/261205_lessons정리/), outline_guide 정리 절, Ji에게 올리는 기준). Haiku로 1-2 이름 통일·지도 표. Hard Stop 5 발견 셋 반영 | 완료 |  |
| [261206](261206_log/261206_log.md) | Hangul-6 대사 초안 v1(대사_guide_v2 grilling 재료) | 완료 |  |
| [261207](261207_log/261207_log.md) | Hangul-6 영어 통합 outline v1과 blind test(맥락 없는 sonnet agent, draft_v2, 작성 보고서). 대사_guide_v2 grilling(대사 퀄리티 진단, interview-me로 전환): 질문·제안·명령은 서술로, 예외는 당부와 학생이 품을 의문, 사실의 무게 기준. Hangul-6 outline v2~v4, outline_guide_v2, 대사_guide_v2 본문, 시험 draft v3. CLAUDE.md 추정·질문 행, production_guide_v3·glossary 갱신. claude-video 설명 | 완료 |  |
| [261208](261208_log/261208_log.md) | 대사 퀄리티 맞추기 grilling Round 1~33: 분석 노트 7개, Ji가 1-1 다시 씀, agenda와 Hangul-6 draft v4(Ji 피드백으로 접근 전환), Ji 대사 네 편 직접 읽기, 1-2 영어 수정(272·274), 2-1 conti 점검과 Closure 처음부터 쓰기, 실례집 15, 대사_guide_v2 폐기와 v3 재료, 세션 폴더 정리, 대사_guide_v3_초안·outline_guide_v3_초안 | 완료 |  |
| [261209](261209_log/261209_log.md) | 구성안/outline 용어 glossary, Hangul-1 outline v1·v2(Round 34, Ji 확인), 이해도 질문 Round 35, Hangul-1 영어 대사 v1 | 완료 |  |
| [261210](261210_log/261210_log.md) | Brian 세션: 핸드오프, Round 36~47, auto memory 켬과 Hard Stop 6 수정, Brian 정의 파일과 메모리 첫 판, 서브에이전트로 전환, R1~35 질문별 기록, Agent 원문 추출, 판정 규칙 재검토와 판정 검토표, Round 47을 Brian이 직접 grilling | 완료 |  |
| [261211](261211_log/261211_log.md) | Round 47 Q6·Round 48과 Brian 소통 방식 변경, brian.md·MEMORY.md 나눔. OmniRoute 작동 원리 문서, 전역 설치, 스위치 프로그램, combo와 provider 추가(Gemini, Z.AI, DeepSeek, Ollama), 로컬 모델 subagent 시험, omni_provider.md, 모델 ID 확인. Brian 잠정_목록 답, A-1 이해도 보고서, 세션 핸드오프 | 완료 |  |
| [261212](261212_log/261212_log.md) | Brian 보고 두괄식, agent 세팅 계획서(Brian·dwight), dwight 정의·메모리, 질문·보고 형식. grilling Round 1~4(Hangul-1 테스트 전 정비, hook 시험, revision_guide_v1·self_check_system_v1). dwight Hangul-1 v1. brian_guide·dwight_guide SSOT 개편과 walkthrough. 대사 가이드 grilling Round 1~4로 대사_guide_v3 작성. Brian Hangul-1 v1 brian(v3 테스트), dwight 지시 체계(지시서는 메인 세션), dwight v2와 비교/수정 handoff | 완료, Hangul-1 v2 비교/수정 갈래 Ji 결정 대기 |  |
| [261213](261213_log/261213_log.md) | 오늘 마감(12-05~12-12 이관)과 haiku 참조 치환 되돌림, log 참조 전수 맞춤. Brian 호출 1(dwight v1·v2 수정)·호출 2(대사 체계 audit, 두 가이드 초안), 레슨 계획 Romanization 행, brian_guide 평가 기준을 최신 기준으로. Hangul-1 ji_edit 완성 grilling Round 1~4, 완성본, Ji 2차·3차, 원어민 검토, 대사 FINAL, outline v3, 레슨 폴더 인덱스. Brian·dwight v3 총동원, Process_Prompts 응용 기획, 협업 보고 #1·프로필 v0, Hangul-2 outline v1. 대사 퀄리티 지속개선 grilling 예비 Round 1~7 | 완료 |  |
| [261214](261214_log/261214_log.md) | 대사 퀄리티 지속개선 grilling 리셋과 Round 1~15(대사_guide_v3 §0 Agent 몫/Ji 몫, ji-system-design·ji-script-writing 스킬, v4 재료, 체계 audit, 폴더 기능별 정리와 링크 규칙, 메모리 체계 작업 카드), 셀프지속개선 계획 html, 체계 설계 최종안. 빌드 1~5(branch push, Brian 빌드 2, 빌드 4 Ji 훑기, Hangul-1 자리 셈, 빌드 5 역설계). 과정_기록 새 양식과 12-09~12-14 소급(#67~#94). 마감 뒤 다음 순서 handoff, 4MAT·CLEAR 표·프로필 §10, Hard Stop 1 (b) auto-accept edits 예외 | 완료 | 마감 뒤 기록 11건은 2026-12-21에 더함 |
| [261215](261215_log/261215_log.md) | Hangul-2 바퀴 준비(시스템 총점검, grilling Round 1~3, 지시서)와 실행. OmniRoute 바퀴 정리(_archive/261215_omni_draft), lesson-link-fix 스킬, feedback 폴더 빌드, Claude 환경 dwight → Brian, Hangul-2 ji_edit 점검과 완성본 | Hangul-2 Brian판까지 완료, ji_edit 완성본 저장 | OmniRoute 바퀴 산출물은 archive로. Brian 첫 호출 비정상 종료 |
| [261216](261216_log/261216_log.md) | Hangul-2 FINAL, 판정 기준을 FINAL로 하는 출처 경로 설계, ji_edit_guard hook, 가·나·다 단계, CLAUDE.md §4 build 행 | Hangul-2 FINAL 확정, 설계 완료 | 출처표.py 제작은 다음 세션(12-17) |
| [261217](261217_log/261217_log.md) | 단계별 출처표 빌드(출처표.py, ji_session 이름, hook, 가이드), Codex 환경 연결과 두 환경 파일명 체계, Hangul-2 B2·outline v2·B4·B3(메인 세션 Brian 대행), Hangul-3 지시서와 dwight v1(메인 세션 대행) | 빌드 완료, Hangul-2 셀프피드백 완료, Hangul-3 dwight v1 | Codex 항목 3건(17:44·18:00·18:06)은 turn marker 없음. Codex hook은 /hooks 검토 대기로 기록 |
| [261218](261218_log/261218_log.md) | Hangul-3 Brian판, ji_edit v1 영어 검토, FINAL 확정(Codex), 링크 보정, 출처표·B2·B4·B3. Hangul-4 outline v1·지시서, dwight v1, Brian B1 | Hangul-3 FINAL·셀프피드백 완료, Hangul-4 Brian판 1차 | dwight 생존율 18.6% → 7.8%, 두 레슨 연달아 하락. V4-010·011은 Ji 승인 전 |
| [261219](261219_log/261219_log.md) | Hangul-4 Brian B1 최종, opu_chat v1~v3, FINAL 확정과 후속(outline v2, 레슨 계획, Hangul-5 outline 맞춤). Hangul-5 outline v1. Hangul-3 outline을 FINAL에서 거꾸로 작성, FINAL 오타·머리 줄 | Hangul-4 FINAL·outline v2 확정, Hangul-3 outline Ji 확인 | Hangul-3 FINAL 본문 em dash 11개는 보고만. Hangul-5 outline Ji 확인 기록 없음 |
| [261220](261220_log/261220_log.md) | Hangul-4 셀프피드백(출처표, B2 판정 안), Hangul-5 지시서와 draft v1(dwight 대행) | B2 판정 안까지, Ji 확인 대기 | B4·B3 안 함. V4-008~011은 v4 재료 파일에 없어 지시서 규칙으로 안 씀 |
| [261221](261221_log/261221_log.md) | Hangul-5 draft v1, Codex 기록 양식, 대사 작성 harness 파일 정리 audit 시작(grilling Round 1~5) | Hangul-5 v1 작성, audit 3단계까지 실행 | 4단계 고칠 안은 다음 날 다시 접근 |
| [261222](261222_log/261222_log.md) | harness 파일 정리 Round 6~16 실행, 링크 점검 script·skill 기획과 구현 | 파일 정리 4단계 끝, 링크 체계는 계획 다시 접근 | 판 이름과 frontmatter 칸의 지금 규칙이 이날 정해짐 |
| [261223](261223_log/261223_log.md) | 링크 모양 시험과 규칙, obsidian-cli 시험, 이름 장부와 turn 끝 감지, 장부 되채움 | 링크 체계 1~5단계 끝, 6단계 진행 | 미리보기의 한국어 제목 앵커는 VS Code 문제로 안 됨 |
| [261224](261224_log/261224_log.md) | 링크 정리 7~9단계, Brian 메모리 옮기기와 역할 좁히기 | 8단계 끝, 9단계 진행 | 셀프 검토·셀프 개선은 spector로 새로 기획(Ji) |
| [261225](261225_log/261225_log.md) | 링크 기준을 VS Code로, 링크 글자 하나로, Hangul-5 공동 수정 초안 | 링크 점검 체계 끝, push | 12-23의 Obsidian 기준 규칙은 이날 바뀜 |
| [261226](261226_log/261226_log.md) | audit 문서 갱신, 작성log 자동 기록 스킬, Hangul-5 v5·v7 | audit 항목 1·2 끝, 항목 3(spector)은 시작 안 함 | Codex hook은 바뀔 때마다 다시 승인 |
| [261227](261227_log/261227_log.md) | Hangul-5 FINAL 1차 저장과 수정 데이터, Hangul-6 outline v1 | push 완료 | 수정 48건 자료는 spector 재료 |
| [261228](261228_log/261228_log.md) | Hangul FINAL 표기 고침, Hangul-5 Summary 다시 쓰기, Hangul-6 outline v2 재설계 | Hangul-5 outline v5, Hangul-6 outline v2 | Hangul-5 FINAL은 다음 날 다시 고쳐 확정 |
| [261229](261229_log/261229_log.md) | Hangul-5 FINAL 확정, Hangul-6 outline v3~v10과 대사 v1~FINAL, Codex 시작 지침 | Hangul-5·6 FINAL Ji 확정 | Hangul-6 v1 작성부터 FINAL까지 약 21시간 30분. 22:08 항목의 v7 링크 하나가 v8로 감 |

<!-- codex-day-close:260918 -->

<!-- codex-day-close:01a0d6c0-dc8c-71e3-a91a-b36be92da50e -->

<!-- codex-day-close:01a0dc8b-eb6a-7d90-9e8a-157345254efc -->

<!-- codex-day-close:01a0dea0-b071-7222-9446-de4c5111d9fe -->
<!-- codex-day-close:01a0e2d4-c935-7272-9b21-08844b544c3c -->

---

## 작업 시작 전 확인할 것

- 새 날짜 로그를 시작하기 전에 인덱스 표의 최근 행을 훑어 직전 작업 맥락을 파악한다.
- 상세 판단 근거나 코드 위치까지 필요하면 인덱스 표가 아니라 해당 `YYMMDD_log.md`를 연다.

<!-- codex-day-close:01a0e876-afd0-7c01-9e8b-52f0c68894f2 -->
<!-- codex-day-close:01a0f5d3-4063-74f2-bc37-ef7333a5f6e4 -->
<!-- codex-day-close:01a11030-1291-7230-abf7-b5f6e29b33e6 -->
<!-- codex-day-close:01a11a0c-08d3-74c0-926a-44daa1ed2fec -->

<!-- codex-day-close:01a17a9f-9fd7-7a80-8810-71d70342d79a -->

<!-- codex-day-close:01a1a2d1-a99b-7d92-b3a3-00869131245d -->

<!-- codex-day-close:01a1a9ce-da05-7d63-9b69-0f37338f5585 -->

<!-- claude-day-close:eb4535c3-261117173718 -->

<!-- claude-day-close:ecd5a957-261121090259 -->

<!-- claude-day-close:7199c093-261123130243 -->

<!-- claude-day-close:6f0f75cc-261204234356 -->

<!-- claude-day-close:344982ab-261213000408 -->

<!-- claude-day-close:72193e9b-261214224034 -->

<!-- claude-day-close:60d60faa-261221132234 -->
