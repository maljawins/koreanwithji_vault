---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so (no emoji, [CLAUDE.md §3](<../../../CLAUDE.md#3. Ji와 대화하는 방식>)):

```
**Round 1 - Q1 - <question title>**
<question body, might be multiple paragraphs, including multiple choices>
- 의도: <what changes depending on the answer, i.e. why you are asking>
- 배경: <the facts and earlier decisions this question comes from>

본질 점검: <the essence-check line defined in CLAUDE.md §6-5>

추천: <your recommended answer>

---

**Round 1 - Q2 - <question title>**
...
```

의도 and 배경 explain the question. The 본질 점검 line checks your recommendation. Do not let them repeat each other.

Word each question so "yes" accepts your recommended answer.

Keep no separate record of the questions and answers unless the user asks for one; the user names the place then (Ji, 2026-12-24).

Number every question as **Round N - QM**. Q numbers restart at 1 each round, so always keep the round prefix; this lets anyone cite a question and its answer later without ambiguity.

Before each recommended answer, run the essence check in [CLAUDE.md §6-5](<../../../CLAUDE.md#6. 작업 원칙>) and write its line above the recommendation.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.
