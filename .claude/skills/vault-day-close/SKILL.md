---
name: vault-day-close
description: Ji가 "오늘 마감", "하루 마감", "작업 마감", "작업 로그 정리" 또는 daily worklog 작성을 명시했을 때만 사용한다. conversation_log를 근거로 날짜 worklog와 worklog index를 함께 마감한다. 일반 작업이나 단순 진행 보고에는 사용하지 않는다.
---

# Vault Day Close

Ji의 명시 요청은 이 workflow에서 필요한 파일 생성·수정과, daily log로 옮긴 conversation 항목 삭제의 승인이다. 그 밖의 파일은 건드리지 않는다.

1. [01_inbox/conversation_log/conversation_log.md](../../../01_inbox/conversation_log/conversation_log.md), [00_daily_worklog/00_daily_worklog.md](../../../00_daily_worklog/00_daily_worklog.md)와 오늘의 기존 날짜 log가 있으면 읽는다.
2. 오늘 conversation 항목만 근거로 `00_daily_worklog/YYMMDD_log/YYMMDD_log.md`를 새로 만들거나 이어 쓴다. 기존 날짜 log의 문체와 구조를 따른다. 항목마다 conversation_log의 제목(`## YYYY-MM-DD HH:MM 제목`)과 원문을 대화 원기록에 그대로 옮긴다. 요약은 작업 요약 절에만 쓴다. 가이드와 근거표가 이 제목의 날짜 시각으로 원문을 찾기 때문이다.
3. [00_daily_worklog.md](../../../00_daily_worklog/00_daily_worklog.md) index에 날짜 링크, 목적, 처리결과, 비고를 한 행으로 추가하거나 그날 행을 갱신한다.
4. hook이 전달한 마감 marker를 날짜 log와 index에 각각 한 번 그대로 넣는다. Claude Code는 `claude-day-close`, Codex는 `codex-day-close`를 쓴다. 옮기는 대화 항목의 turn marker도 원문과 함께 보존한다.

5. 새 날짜 log 경로, index 링크, 수치, 중복을 확인한다. 확인이 끝난 항목만 [conversation_log.md](../../../01_inbox/conversation_log/conversation_log.md)에서 지운다.
6. 결과에는 만든 날짜 log와 index 갱신 핵심만 보고한다.

plan mode에서는 파일을 쓰지 않는다. 그 사실을 Ji에게 알리고, 다음 편집 가능한 turn으로 넘긴다.
