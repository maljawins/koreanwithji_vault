# display_guide (작성 전)

상태: 작성 전. 아직 가이드가 아니다. 아래 맥락은 이 가이드를 실제 레슨 작업으로 쓸 때의 재료다. 레슨 제작 중에는 [확정]만 따른다. 가이드를 쓰고 나면 이 맥락 절은 지운다.
출처: 2026-12-04 문서 정리에서, 지운 가이드 작업 문서의 display_guide 절을 옮겼다(원문 그대로, 인터뷰 번호만 날짜로 바꿈). 결정은 production_guide_v3 설계 인터뷰(log 2026-12-02)다.

## 맥락

### [확정] Ji가 정한 것: 지금도 따른다

- 판별 질문 문구는 아직 하나도 확정되지 않았다. 이 가이드를 작업하면서 정한다(Ji 2026-12-02).
- **화면을 정하는 자리**(Ji 2026-12-08, 대사 퀄리티 grilling Round 12. 2026-12-02의 "outline 2차에서 화면 기획"을 바꿈): 대사 먼저도 화면 먼저도 아니다. 대사 Agent가 레슨 전체 대사를 쓰면서 화면이 맡을 것을 같이 정하고, 대사 사이에 짧은 메모로 단다(무엇을 보여 주는지만). outline에는 Ji가 고른 화면 재료(사진, 캡처, 클립 등)만 둔다. 메모를 제작용 화면 지시로 바꾸는 것은 conti(step 4)에서 한다.
  - 이유: 말과 화면을 가르는 판단은 흐름을 쓰는 쪽만 제대로 할 수 있다. Ji도 대사를 쓰고 고치는 자리에서 화면을 정했다(examples 초안의 화면 지시 위치, "소주제는 다음 장면에 화면에 표시", "funnel은 화면 이미지로"). 대사 뒤에 다른 단계가 화면을 붙이면 화면이 할 일을 대사가 이미 말해 버리고(과정_기록 #8), 화면을 먼저 정하면 대사가 화면 칸에 끌려간다(대사가 레슨의 핵심이라는 Ji 판단과 맞지 않는다).
  - 위험: 대사 Agent가 설명을 화면으로 떠넘겨 말을 줄일 수 있다. Ji의 대사 확인에서도 본다.
- **계기**(Ji 2026-12-02): 화면 기획은 outline 2차 세부 논리 구성 단계에서 같이 맡긴다(2026-12-08에 대사 step으로 옮김, 위 "화면을 정하는 자리"). 화면도 레슨 논리 흐름의 범주다. 그래서 conti의 화면 지시와 outline 단계의 화면 기획(Show, don't tell)을 한 문서에서 다룬다.
- **만든 이유**(없이 가는 안과 비교해 Ji가 고름, 2026-12-02): 없이 가면 Show, don't tell은 outline_guide와 대사_guide에, BEAT 규칙은 production_guide에 흩어져 원칙이 바뀔 때마다 세 곳을 봐야 하고, production_guide가 지도에서 벗어나며, 스킬과 우리 기준이 부딪힐 때 정리할 곳이 없다(옛 판은 "부딪히면 아래 규칙" 한 줄이라 어디가 부딪히는지 Agent가 매번 판단했다). 만들면 outline 2차의 화면 기획과 conti의 BEAT가 같은 원칙 한 곳에서 나오고, 화면으로 실제로 무엇을 보여 줄 수 있는지 이 문서가 맡아 만들 수 없는 화면을 기획하지 않게 된다. 비용은 문서 하나와 세션 하나, 그리고 outline_guide와의 경계 관리다.
- **맡는 일**
  - 대사 step의 화면 메모: 대사가 학생에게 이해시킬 것 중 무엇을 화면이 맡고 어떻게 보여 주는지
  - 화면이 실제로 보여 줄 수 있는 것: 도구는 [course_tech_stack.md](../../course_tech_stack.md)(HeyGen 강사 영상, Remotion 또는 HeyFrames 모션 그래픽, Replicate), 레슨 폴더의 mp4 클립
  - Show, don't tell 원칙 본문, 이유, 예시
  - conti의 화면 지시 형식: 옛 production_guide_v2 §3의 콘티 형식과 BEAT 규칙(BEAT 하나 = 대사 한 덩어리 = 화면 한 상태, 타이밍을 대사 단어에 묶기, 번호 매기기, 화면 텍스트, 소주제 제목 BEAT 등)
  - technical-video-script 스킬을 어디까지 쓰는지
  - Ji가 화면 지시를 고쳤을 때의 판별(화면이 맡는 일이 바뀌었나, 보여 주는 방식만 바뀌었나). 수정 흐름 자체는 [revision_guide](../04_revision/revision_guide_v2.md)
- **나누는 시점**: 대사 step에서 화면이 맡을 것과 대사가 맡을 것을 정한다(2026-12-08. 전에는 outline 2차). BEAT 문구, 타이밍, 형식은 대사 확정 뒤 conti에서 쓴다. BEAT 타이밍은 대사 단어에 묶여 대사 없이는 정할 수 없고, 대사가 바뀔 때마다 BEAT를 다 고치게 되기 때문이다.
- **outline_guide·대사_guide와의 경계**(2026-12-08 화면 자리 변경에 맞춤): outline에는 Ji가 고른 화면 재료만 둔다. 대사_guide는 대사를 쓰며 화면 메모를 같이 단다는 것과 display_guide 포인터만 둔다. 원칙 본문은 display_guide 한 곳에 둔다([CLAUDE.md §5](<../../../../CLAUDE.md#5. 문서 작성 원칙 (Single Source of Truth)>)).
- technical-video-script 스킬 파일은 고치지 않는다. 외부 스킬(MIT, 버전 관리됨, 개발자 screencast용)이라 업데이트되면 수정이 덮인다. display_guide가 스킬의 어느 부분을 쓰고, 어느 부분을 우리 기준으로 덮고, 어느 부분은 쓰지 않는지 적는다(Agent 제안, Ji가 반영하라고 함 2026-12-02). 세부는 아래 [재료].

### [열림] 아직 정하지 않은 것

- Show, don't tell 원칙과 판별 질문, 대사 사이 화면 메모의 모양, conti 형식과 BEAT 규칙, 스킬의 쓸 것/덮을 것/안 쓸 것 확정, 화면 수정의 판별.
- Ji가 conti를 어떤 형식으로 고치는지(목록, 직접 고친 사본). conti에는 ji판이 없다. revision_guide와 같이 정한다.

### [재료] 가져오거나 버릴 수 있는 것

- **근거 사건**: 화면이 할 일을 대사로 말한 사건 4건(근거표 논리-6 행 02, 03, 08, 17). 넷 다 "알 수 있었나: 부분(화면 계획은 Ji가 알고 있었음)"이다. 대사를 쓸 때 화면 계획이 Agent 손에 없었다.
- outline 2차가 무거워지지 않게 화면 쪽을 문단마다 "화면이 맡을 것" 한 칸으로 제한하자는 안(Agent 추천, Ji 미확정). 2026-12-08 화면 자리 변경으로 outline에 화면 칸이 없어져 쓸 곳이 없다.
- **technical-video-script 스킬 활용 세부**(Agent 제안)
  - 쓸 것: beat 형식(화면, 화면 변화, 대사를 칸으로 나눔), motion design beat 규칙(화면 글자는 라벨이나 짧은 말로, 대사로 그대로 읽지 않음, 상태가 상태로 바뀌는 애니메이션), Failure modes의 "Narration restates the on-screen text → 한 채널만 남긴다", 대본 검토의 이탈 원인 중 density drop(화면이 이미 보여 준 것을 대사가 반복), 소주제 단위로 나누기와 분량 계산.
  - 우리 기준으로 덮을 것: "소리만 들어도 이해돼야 한다"(Pass threshold 3 "audio-only read still teaches the thing", "Write the narration so it stands alone", W3C integrated description). 스킬과 Ji는 내용 없이 화면만 가리키는 말(deictic, 예: "Now look at this one." 논리-6-03)을 빼는 데는 같다. 고치는 방향이 반대다. 스킬은 화면 정보를 대사에 써 넣고, Ji는 학생이 화면을 본다고 가정해 화면이 맡은 것을 대사로 다시 말하지 않는다.
  - 쓰지 않을 것: Interview 13문항, Video shapes, Code on screen, Starting state, companion repository, Audience context(B2B 등), KPIs, Opening beat의 30초 규칙(레슨 구성은 outline_guide 소관), Narration language 절과 humanizer pass(대사는 대사_guide 소관. "짧은 평서문" 규칙은 대학 교양 강의 수준의 대사 기준과 부딪힐 수 있다).
- **확인한 사실**: 옛 판들이 화면 지시를 대사 뒤로 둔 이유는 "대사 전체를 먼저 이어서 쓴다. 구간별로 조각 집필하면 문단 사이 연결이 끊기기 때문이다"였다([_archive/261205_lessons정리/Level_1/4_Short_response/before_대사_guide_v1/11-14/1-4_approach.md](../../../../_archive/261205_lessons정리/Level_1/4_Short_response/before_대사_guide_v1/11-14/1-4_approach.md) 88행 등). 1-1 v7 FINAL에는 BEAT가 없다.
- **참고**: 옛 `production_guide_v2` §3(콘티 형식, BEAT 규칙, [_archive/261201_대사_프로세스_update/instructions/production_guide_v2.md](../../../../_archive/261201_대사_프로세스_update/instructions/production_guide_v2.md)). 제작audit_1118의 작업이전선행필요 5번(스킬 수정 계획)은 옛 계획이라 참고만 한다.
