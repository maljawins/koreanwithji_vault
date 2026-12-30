"""Offline checks. No live session state, worklog, model call or Excel write."""
import json
import os
import runpy
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
SID = "00000000-0000-0000-0000-000000000001"


class Recording(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        env = patch.dict(os.environ, CODEX_THREAD_ID=SID, CODEX_HOME=str(root))
        env.start()
        self.addCleanup(env.stop)
        with patch.object(sys, "argv", ["vault_logging.py", "--codex"]):
            self.h = runpy.run_path(str(HERE / "vault_logging.py"))["on_prompt"].__globals__
        self.results, self.costs = [], []
        self.log = root / "log.md"
        self.index = root / "00_daily_worklog/index.md"
        self.transcript = root / f"sessions/2026/12/29/rollout-test-{SID}.jsonl"
        self.transcript.parent.mkdir(parents=True)
        self.h.update(ROOT=root, STATE_DIR=root / "state", CONVERSATION_LOG=self.log,
                      DAILY_INDEX=self.index, write_json=self.results.append,
                      close_costs=lambda event: self.costs.append(event) or {})

    def submit(self, turn, prompt="검토", mode="default"):
        with self.transcript.open("a", encoding="utf-8") as stream:
            print(json.dumps(dict(type="event_msg", payload=dict(type="task_started",
                  turn_id=turn, collaboration_mode_kind=mode))), file=stream)
        self.results.clear()
        self.event = dict(session_id=SID, turn_id=turn, permission_mode="default", prompt=prompt)
        self.h["on_prompt"](self.event)
        return self.results[0]["hookSpecificOutput"]["additionalContext"] if self.results else ""

    def stop(self, active=False):
        self.results.clear()
        self.h["on_stop"](dict(self.event, stop_hook_active=active))
        return self.results[0] if self.results else {}

    def test_plan_interruption_resume_and_retry(self):
        for n in range(60):
            self.assertFalse(self.submit(f"p{n}", "오늘 마감", "plan"))
            if n:  # first turn was interrupted
                self.assertFalse(self.stop())
        self.assertFalse(self.costs)
        self.assertFalse(self.log.exists())
        context = self.submit("resume")
        markers = [self.h["marker"](f"p{n}") for n in range(60)]
        self.assertEqual([context.count(m) for m in markers], [1] * 60)
        self.assertNotIn("codex-day-close:", context)
        self.log.write_text("\n".join(markers[1:] + [self.h["marker"]("resume")]))
        failure = self.stop()
        self.assertEqual(failure["decision"], "block")
        self.assertIn(markers[0], failure["reason"])
        self.assertNotIn(markers[1], failure["reason"])
        self.assertNotIn("decision", self.stop(active=True))
        self.assertIn(markers[0], self.submit("retry"))
        self.log.write_text(self.log.read_text() + "\n" + markers[0] + "\n" + self.h["marker"]("retry"))
        self.assertFalse(self.stop())
        self.assertNotIn(markers[0], self.submit("next"))

    def test_words_never_register_a_close(self):
        for i, phrase in enumerate(["오늘 마감은 하지 마", "‘오늘 마감’은 무슨 뜻이야?",
                                    "나중에 오늘 마감하라고 하면?", "오늘 마감", "오늘은 마감해 줘"]):
            turn = str(i)
            text = self.submit(turn, phrase)
            self.assertNotIn("explicitly requested a daily close", text)
            self.assertNotIn("codex-day-close:", text)
            self.log.write_text(self.h["marker"](turn))
            self.assertFalse(self.stop())
        self.assertFalse(self.index.parent.exists())

    def test_close_only_for_current_editable_request(self):
        register = self.h["begin_day_close"]
        self.submit("plan", "오늘 마감", "plan")
        with self.assertRaises(SystemExit):
            register("plan")
        self.submit("now", "오늘은 마감해 줘")
        with self.assertRaises(SystemExit):
            register("plan")
        with patch.dict(os.environ, CODEX_THREAD_ID="other"), self.assertRaises(SystemExit):
            register("now")
        register("now")
        first = self.results[-1]
        register("now")
        self.assertEqual(first, self.results[-1])
        day, mark = first["date"], first["marker"]
        self.assertEqual(mark, "<!-- codex-day-close:now -->")
        daily = self.index.parent / f"{day}_log" / f"{day}_log.md"
        daily.parent.mkdir(parents=True)
        daily.write_text("\n".join([self.h["marker"]("plan"), self.h["marker"]("now"), mark]))
        self.assertIn("index", self.stop()["reason"])
        self.index.write_text(mark + mark)
        self.assertIn("systemMessage", self.stop(active=True))
        self.index.write_text(mark)
        self.assertFalse(self.stop(active=True))
        with self.assertRaises(SystemExit):
            register("now")

    def test_mode_arrives_only_at_stop(self):
        self.event = dict(session_id=SID, turn_id="late", permission_mode="default")
        self.h["on_prompt"](self.event)
        self.transcript.write_text(json.dumps(dict(type="turn_context", payload=dict(
            turn_id="late", collaboration_mode={"mode": "plan"}))))
        self.assertFalse(self.stop())
        self.assertFalse(self.costs)
        self.assertIn(self.h["marker"]("late"), self.submit("resume"))

    def test_claude_unchanged(self):
        self.h["CLIENT"] = "claude"
        self.assertIn("claude-day-close:", self.submit("x", "오늘 마감"))
        self.assertEqual(self.stop()["decision"], "block")


class Startup(unittest.TestCase):
    def test_roles(self):
        with patch.object(sys, "argv", ["essence_check.py", "--codex"]):
            hook = runpy.run_path(str(HERE / "essence_check.py"))
        self.assertEqual(hook["RULES"].name, "AGENTS.md")
        self.assertIn("본질 점검", hook["check_text"]())
        for role in ("brian", "dwight"):
            context = hook["role_context"](role)
            self.assertTrue(context.endswith(f"[Codex {role} 자료 끝]"))
            for path in (f"agents/{role}.md", f"agent-memory/{role}/MEMORY.md",
                         "skills/ji-script-writing/SKILL.md", "skills/humanizer/SKILL.md"):
                self.assertIn(".claude/" + path, context)
        with self.assertRaises(ValueError):
            hook["role_context"]("../unknown")

    def test_one_way_sync(self):
        sync = runpy.run_path(str(HERE.parent / "scripts/codex_sync.py"))
        root = HERE.parents[1]
        for path, expected in sync["targets"](root).items():
            self.assertEqual(sync["read"](path), expected, str(path))
        original = sync["read"](root / "CLAUDE.md")
        changed = sync["instructions"](original.replace("## 1. ", "## 1. [공통 수정 시험] ", 1))
        self.assertIn("## 1. [공통 수정 시험]", changed)
        self.assertIn("Codex 마감 스킬", changed)
        self.assertEqual(original, sync["read"](root / "CLAUDE.md"))


if __name__ == "__main__":
    unittest.main()
