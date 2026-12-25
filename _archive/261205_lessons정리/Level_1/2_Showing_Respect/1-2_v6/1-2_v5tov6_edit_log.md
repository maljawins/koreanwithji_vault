# 1-2 v5 → v6 edit_log

- 앞 판: [1-2_draft_v5.md](../1-2_v5/1-2_draft_v5.md)(2차 청자 반영까지) / 새 판: [1-2_draft_v6.md](1-2_draft_v6.md)
- 근거: v5 검수 인터뷰 결정 [1-2_v6_agent_approach.md](1-2_v6_agent_approach.md) 결정 1~9. 결정 1, 5, 6, 8, 9는 v5 문장 그대로라 행이 없다.
- 인터뷰로 정한 수정이라 사유는 approach의 결정 번호만 적는다(production_guide_v2 §1-1).

| 위치 | 원문(앞 판) | 수정(새 판) | 누가 | 계기 | 사유 | 해당 원칙 |
|---|---|---|---|---|---|---|
| Intro | I can only imagine how confusing that must be. | (삭제) | Ji | Ji 직접 수정 | Ji가 직접 지웠다(2026-11-27). selfcheck에서 §5와 confus- 반복으로 물은 자리 | §5 |
| Intro | So in this lesson, we're going to settle on one set of terms to make sure you don't get confused down the road. | So in this lesson, we're going to settle on one set of terms and define each one clearly, to make sure you know exactly what I mean whenever I use them. | Ji | Ji 인터뷰 | 결정 10 | §3, §4 |
| 1. respect | In "Respect your elders," it means honoring someone who's above you in age or rank. | In "Respect your elders," it means looking up to someone who's above you in age or rank. | Ji | Ji 인터뷰 | 결정 4(확장 반영: 같은 파트의 honoring을 같은 말로) | §4 |
| 1. respect | When I say "respect" in this lesson, I mean the first one: honoring someone who's above you. | When I say "respect" in this lesson, I mean the first one: looking up to someone who's above you. | Ji | Ji 인터뷰 | 결정 4 | §4 |
| 12. 반말 | (없음) | Not every phrase works by just taking off the 요, though.<br>The "hi" you'd say to your boss is 안녕하세요, but the one you'd say to your best friend isn't 안녕하세요 without the 요.<br>It's just 안녕. | Ji | Ji 인터뷰 | 결정 2 | §4, §5 |
| 13. Honorific | Every speech level we've looked at so far changes depending on one thing: who you're talking TO.<br>Now, there are two more ways to show respect in Korean.<br>The first one is honorific speech.<br>I've seen so many people and resources misuse the term "honorific."<br>That's not only confusing but also misleading for a lot of learners, so I'm going to make this very clear. | There are two more ways to show respect in Korean, and the first one is honorific speech.<br>I've seen so many people and resources misuse this term, and that's misleading.<br>So I'm going to make this very clear. | Ji | Ji 인터뷰 | 결정 7 | §3, §4 |
| 13. Honorific | While you use different speech levels depending on who you're talking TO, honorific speech depends on the person you're talking ABOUT. | Which speech level you use depends on the person you're talking TO, like we've seen so far.<br>But whether you use honorific speech depends on the person you're talking ABOUT. | Ji | Ji 인터뷰 | 결정 7 | §4 |
| 13. Honorific | The speech level you'd use would be 반말, because it's your best friend you're talking TO. | Your speech level would be 반말, because it's your best friend you're talking TO. | Ji | Ji 인터뷰 | 결정 7 | §3 |
| 13. Honorific | In Korean, this is called 높임말, which comes from the verb 높이다, "to elevate."<br>So it elevates the person you're talking about.<br>That means a high politeness level and honorific speech both elevate someone.<br>The difference is who.<br>A high politeness level elevates the person you're talking TO, and honorific speech elevates the person you're talking ABOUT. | In Korean, honorific speech is called 높임말, from the verb 높이다, "to elevate."<br>So just like a high politeness level, it elevates someone.<br>The difference is who: a high politeness level elevates the person you're talking TO, and honorific speech elevates the person you're talking ABOUT. | Ji | Ji 인터뷰 | 결정 7 | §4 지시어, §5 |
| 6. 옛 말투 | It's formal because the speaker holds on to their position as the elder, and the formality that comes with it, which keeps a bit of distance between them. | It's formal because the speaker holds on to their position as the elder, which keeps a bit of distance between them. | Agent | Agent 자체 점검 | "formal인 이유"를 "그에 따르는 formality"로 설명해 순환이었다. 학생은 이제 파트 4의 정의(화자가 취하는 위치와 자세)로 Medium-Low가 왜 formal인지 듣는다. v5 Ji 지시 내용(연장자 위치, 거리)은 그대로다. Ji에게 알림 | §4, §5 |
| 11. Formal High | So you'd still say 감사합니다 to the restaurant staff, even though you'd talk to them in Informal High otherwise. | You'd still say 감사합니다 to the restaurant staff, even though you'd talk to them in Informal High otherwise. | Agent | Agent 자체 점검 | 바로 앞 절이 "so you'll want to stick with these two"라 so가 연달아 겹쳤다. still이 대비를 이미 맡는다. v4 Ji 문장이라 Ji에게 알림 | §9 |
| Summary | (없음) | As for the basic phrases I mentioned at the start, like "hello" and "thank you," we'll get to those in lesson seventeen.<br>By then, you'll already know the basics of how verb endings change, since we start on verbs in lesson nine.<br>So along with the phrases themselves, you'll learn how the same "thank you" comes across differently depending on the speech level, like 감사합니다 and 감사해요. | Ji | Ji 인터뷰 | 결정 3 | §4, §5 |

## diff 검사

`py -3 02_product/02_course_creation/instructions/01_input/draft_tools.py diff ../1-2_v5/1-2_draft_v5.md 1-2_draft_v6.md --log 1-2_v5tov6_edit_log.md` 결과는 아래에 적는다.

- 2026-11-27: 바뀐 곳 8개(v5 문장 229개, v6 문장 232개). edit_log에 없는 문장 0개.
- 2026-11-27 selfcheck(Agent 자체 점검) 반영 뒤: 바뀐 곳 10개(v5 문장 229개, v6 문장 232개). edit_log에 없는 문장 0개.
- 2026-11-27 Intro(Ji 직접 수정, 결정 10) 반영 뒤: 바뀐 곳 11개(v5 문장 229개, v6 문장 231개). edit_log에 없는 문장 0개.
