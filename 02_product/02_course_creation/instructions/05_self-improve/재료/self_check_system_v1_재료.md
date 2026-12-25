# self_check_system (작성 전)

상태: 작성 전. 아직 가이드가 아니다. 아래 맥락은 Agent가 산출물을 Ji에게 내기 전에 스스로 점검하는 체계를 기획할 때의 재료다. 레슨 제작 중에는 [확정]만 따른다. 체계를 만들고 나면 이 맥락 절은 지운다.
출처: 2026-12-04 문서 정리에서, 지운 가이드 작업 문서들(셀프 검토 절, 작업 prompt, 본질 점검 grilling prompt)에서 옮겼다(원문 그대로, 인터뷰 번호만 날짜로 바꿈).

## 맥락

### [확정] Ji가 정한 것: 지금도 따른다

- selfcheck에서 Brian이 할 일은 대사 편집, 검토, 수정이다. 이해도로 Ji의 입맛에 맞춘다(Ji 2026-12-12). Brian이 대사 agent(dwight)의 판을 고쳐 Brian 수정본을 내고, Ji가 두 판을 함께 본다([02_product/02_course_creation/instructions/05_self-improve/셀프지속개선계획/261212_brian_dwight_계획.md](../셀프지속개선계획/261212_brian_dwight_계획.md)). 셀프 검토는 Brian이 직접 하거나, 메인 세션 agent가 Brian의 셀프 검토 체계를 그대로 써서 한다. 그때 쓰는 것이 revision_guide.md다(Ji 2026-12-12). production_guide_v3 §3과 [CLAUDE.md §1-1](<../../../../../CLAUDE.md#1-1. 레슨 제작>) 2에 반영함.

- 셀프 검토 자리는 outline 1차, outline 2차, 영어 대사, conti 뒤다(production_guide_v3 §3, Ji 2026-12-02). (→ 방향 바뀜 2026-12-08: outline은 한 번, production_guide_v3 §3.)
- 셀프 점검 체계는 따로 기획해서 도입한다. 작업 중에 쌓인 feedback 기록을 분석해서 만든다(Ji 2026-12-04). 그 전까지는 잠정으로, 산출물을 내기 전에 그 step의 가이드대로 이행됐는지 확인한다. 무엇으로 확인하는지는 각 가이드가 정한다(production_guide_v3 §3, outline은 outline_guide §8).
- 셀프 검토 때 ji_intention을 읽을지는 체계를 정할 때 정한다. 그때까지는 [CLAUDE.md §1-1](<../../../../../CLAUDE.md#1-1. 레슨 제작>) 2번 기준을 따른다(Ji 2026-12-02).
- 체계를 도입하면, 과거 실패 사례를 새 체계로 다시 돌려 옛 판과 비교하는 테스트를 한다(Ji 2026-12-02, production_guide 재설계 순서).

### [열림] 아직 정하지 않은 것

- 체계와 세부: 청자(의도를 모르는 독자)의 위치와 입력, hook 같은 장치, 가이드를 따르게 하는 Skill화, subagent(Ji 2026-12-04 고려 중).
- 점검이 형식만 채우는 대리물이 되지 않게 하는 법. 예: [CLAUDE.md §6-5](<../../../../../CLAUDE.md#6. 작업 원칙>) 본질 점검 줄이 형식만 채워질 위험([CLAUDE.md §6](<../../../../../CLAUDE.md#6. 작업 원칙>) "수단을 채운 상태를 완료 조건으로 삼지 않는다").
- 셀프 검토에서 나온 수정까지 revision_guide가 다룰지.
- 분석할 feedback 기록의 모양: 레슨 수정기록과 근거표. 수정기록을 분석할 수 있는 모양으로 남기는 것은 [revision_guide](revision_guide_v1_재료.md) 맥락 [열림]에 있다.

### [재료] 가져오거나 버릴 수 있는 것

- **의도를 모르는 독자**(2026-12-04 outline_guide grilling): outline의 "이해할 것" 칸만 순서대로 받아 학생으로 따라가며 걸리는 곳을 짚는 sub-agent다. 쓴 Agent는 자기 의도를 알아서 "왜 지금" 칸을 자기 순서의 정당화로 채우기 쉽다(Hangul-6 2차 v3).
- **바깥 심판**(같은 grilling): be-ambitious 스킬과 그 바탕인 Felix Rieseberg 글("How to be more ambitious")의 "자기 작업을 자기가 채점하지 않는다". 스킬은 설치하지 않는다(Ji 2026-12-04).
- 쓴 Agent는 자기 글을 자기 뜻으로 듣는다(production_guide_v3 설계 때 Ji 진단). 대사-1-05: 같은 날 다른 세션의 Agent가 같은 번역 실수를 되풀이해서, "새 세션이 쓴다" 규칙으로는 막지 못했다.
- 옛 lesson-listener는 [_archive/261201_대사_프로세스_update/old_listener/](../../../../../_archive/261201_대사_프로세스_update/old_listener/)에 있다(Ji가 2026-12-02 옮김).
- 검증은 읽은 파일 수가 아니라 그 step의 목적이 이뤄졌는지로 한다(2026-12-02 lesson_topic_agent 개선점).
- **도구 결과를 의심하지 않은 사례**: Agent가 시트 읽기 결과 "비고 열은 숫자만 142개, 뜻 모름"과 "Level 12 brainstorm 전부 13"을 사실로 보고했다. 이상한 값인데도 도구를 의심하지 않았다. 나중에 직접 만든 엑셀 파서의 버그로 밝혀졌다. 결과가 그 자료의 성격(Ji가 쓴 메모 열)과 맞지 않는다는 점을 output 전에 점검하지 않았다(log 2026-12-03).
- **ji_intention의 "갈린 곳"**(Ji 2026-12-07, 대사_guide_v2 세션): ji_intention 항목마다 Agent의 해석이 Ji와 갈린 곳이 적혀 있다. Agent가 실제로 Ji를 잘못 읽어 온 목록이라 셀프 점검의 재료로 쓴다. 어떻게 쓸지는 이 체계를 정할 때 정한다.
- 지금 있는 장치: [CLAUDE.md §6-5](<../../../../../CLAUDE.md#6. 작업 원칙>) 본질 점검과 매 turn 그것을 넣는 hook([.claude/hooks/essence_check.py](../../../../../.claude/hooks/essence_check.py)), conversation_log 기록 hook([.claude/hooks/vault_logging.py](../../../../../.claude/hooks/vault_logging.py)).
