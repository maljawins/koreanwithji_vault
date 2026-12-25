# 1-2 v6 → v7 edit_log

- 앞 판: [1-2_draft_v6.md](../1-2_v6/1-2_draft_v6.md) / 새 판: [1-2_draft_v7.md](1-2_draft_v7.md)
- 근거: v6 검수 결정 [1-2_v7_agent_approach.md](1-2_v7_agent_approach.md) 결정 1~5. 인터뷰로 정한 수정은 사유에 결정 번호만 적는다(production_guide_v2 §1-1).
- 소주제 번호는 파트 1 삭제로 하나씩 당겨졌다(결정 5). 아래 위치는 v7 번호다. diff는 제목(##) 변경을 잡지 않아 제목 행은 직접 적었다.

| 위치 | 원문(앞 판) | 수정(새 판) | 누가 | 계기 | 사유 | 해당 원칙 |
|---|---|---|---|---|---|---|
| Intro | On top of that, "formal," "polite," and "respectful" are used almost like synonyms in English, which makes things even more confusing. | On top of that, "formal" and "polite" are used almost like synonyms in English, which makes things even more confusing. | Ji | Ji 인터뷰 | 결정 3 | §4 |
| (v6 파트 1) | ## 1. What "respect" means here<br>I'll start with the word "respect," since it's right there in the title of this lesson.<br>"Respect" in English has a few different meanings.<br>In "Respect your elders," it means looking up to someone who's above you in age or rank.<br>In "I respect your opinion," it means you acknowledge someone's RIGHT to think the way they do, without necessarily agreeing with them.<br>That's why that phrase is almost always followed by a "but."<br>And in "Everyone deserves respect," it just means basic decency.<br>When I say "respect" in this lesson, I mean the first one: looking up to someone who's above you. | (삭제) | Ji | Ji 인터뷰 | 결정 2 | §4 |
| 1. 세 방법 | ## 2. Three ways to show respect<br>Now that we've got that out of the way, there are three ways to show respect in Korean: speech levels, honorific speech, and humble speech. | ## 1. Three ways to show respect<br>There are three ways to show respect in Korean: speech levels, honorific speech, and humble speech. | Agent | 확장 반영 | 결정 5 | §4 지시어 |
| 2~13 제목 | ## 3. What the names mean ... ## 14. Humble speech | ## 2. What the names mean ... ## 13. Humble speech | Agent | 확장 반영 | 결정 5 | §4 |
| 3. Formality | In other words, it's about the social role you're expected to perform and the "appropriate" stance to take, depending on the setting you're in and your relationship with the listener. | In other words, it's about the "appropriate" stance to take, depending on the setting you're in and your relationship with the listener. | Ji | Ji 인터뷰 | 결정 1 | §1 본질 |
| 4. Politeness level | But that doesn't work for the restaurant staff.<br>Respect, the way I defined it, is for someone who's above you in age or rank, and you don't know anything about these people.<br>You'd still elevate them, though.<br>So, just like I did with "respect" and "formal," I need to pin down what "polite" means, because politeness and respect aren't the same thing. | But that doesn't work for the restaurant staff.<br>You'd still elevate them, even though you don't know anything about them.<br>So, just like I did with "formal," I need to pin down what "polite" means, because politeness and respect aren't the same thing. | Ji | Ji 인터뷰 | 결정 4. 승인한 수정안 "You don't know anything about them, but you'd still elevate them."은 selfcheck에서 앞 문장 But과 겹쳐 어순만 바꿨다(Ji에게 알림) | §4, §9 |
| 8. Formal Low | Writing, by nature, is a formal setting. | That kind of writing is, by nature, a formal setting. | Agent | 청자 지적(2차) | "Writing, by nature"는 문자나 SNS처럼 격식이 없는 글까지 formal setting이라고 주장했다. 학생은 이제 바로 앞에 든 책, 광고, 에세이, 기사 같은 글만 formal setting으로 듣는다. Ji 문장의 범위만 좁혔고 내용은 그대로다. Ji에게 알림 | §4 한정어 |

## diff 검사

`py -3 02_product/02_course_creation/instructions/01_input/draft_tools.py diff ../1-2_v6/1-2_draft_v6.md 1-2_draft_v7.md --log 1-2_v6tov7_edit_log.md` 결과는 아래에 적는다.

- 2026-11-27: 바뀐 곳 4개(v6 문장 231개, v7 문장 223개). edit_log에 없는 문장 0개. 제목 변경은 diff가 잡지 않아 직접 적었다.
- 2026-11-27 청자 지적(2차) 반영 뒤: 바뀐 곳 5개(v6 문장 231개, v7 문장 223개). edit_log에 없는 문장 0개.
