import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / "skills/session-handover/continuity.py"
CONFIGURE = ROOT / "tools/continuity_hooks.py"


class ContinuityTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        self.work = self.home / "work"
        self.work.mkdir()
        self.note = self.work / "work item.md"
        self.note.write_text("Resume the fictional proof. NOTE_CANARY")
        self.config = self.home / ".codex/hooks.json"
        self.config.parent.mkdir()
        self.installed = self.home / ".agents/skills/session-handover/continuity.py"
        self.installed.parent.mkdir(parents=True)
        self.installed.write_bytes(HELPER.read_bytes())

    def run_tool(self, *args, cwd=None, session="thread", stdin="", success=True, script=HELPER):
        result = subprocess.run([sys.executable, "-I", "-B", str(script), *args],
                                cwd=cwd or self.work, text=True, input=stdin, capture_output=True,
                                env={**os.environ, "HOME": str(self.home), "CODEX_THREAD_ID": session})
        self.assertEqual(result.returncode, 0 if success else 1, result.stderr)
        self.assertNotIn("PROMPT_CANARY", result.stdout + result.stderr)
        self.assertNotIn("NOTE_CANARY", result.stdout + result.stderr)
        return result.stdout

    def event(self, name="UserPromptSubmit", **kw):
        event = dict(hook_event_name=name, session_id="thread", cwd=str(self.work),
                     prompt="PROMPT_CANARY", turn_id="turn")
        return self.run_tool("hook", stdin=json.dumps({**event, **kw}))

    def rows(self, *args, **kwargs):
        return [json.loads(line) for line in self.run_tool(*(args or ["list"]), **kwargs).splitlines()]

    def test_interruption_recovery_scope_and_retirement(self):
        response = self.event()
        first, = self.rows()
        self.assertIn(first["id"], response)
        active, = self.rows("save", "waiting", str(self.note), first["id"])
        self.assertNotEqual(first["id"], active["id"])
        self.assertEqual(active["note"], str(self.note))
        self.run_tool("done", first["id"], success=False)
        self.event("Stop")
        self.event("SessionEnd")
        self.event("Interrupt")
        for source in ("resume", "compact"):
            result = self.event("SessionStart", source=source)
            self.assertIn(active["id"], result)
            self.assertIn("waiting", result)
            self.assertNotIn(str(self.note), result)
            self.assertFalse(self.event("SessionStart", session_id="other", source=source))
            self.assertFalse(self.event("SessionStart", cwd=str(self.home), source=source))
        self.assertFalse(self.rows(session="other"))
        self.run_tool("done", active["id"], cwd=self.home, success=False)
        self.run_tool("done", active["id"], session="other", success=False)
        self.assertEqual(self.rows(), [active])
        self.rows("done", active["id"])
        self.event("Stop", last_assistant_message="Delivered")
        self.assertFalse(self.rows())
        self.assertFalse(self.event("SessionStart", source="resume"))

    def test_correction_survives_close_and_failed_batch_is_atomic(self):
        self.event()
        old, = self.rows()
        self.event()  # Another submission in the same turn.
        _, new = self.rows()
        self.run_tool("done", old["id"], "stale", success=False)
        self.assertEqual(self.rows(), [old, new])
        self.rows("done", old["id"])
        self.event("Stop", last_assistant_message="Delivered")
        self.assertEqual(self.rows(), [new])
        self.assertIn(new["id"], self.event("SessionStart", source="compact"))

    def test_interrupt_between_done_and_reply_requires_matching_stop(self):
        self.event()
        first, = self.rows()
        closing, = self.rows("done", first["id"])
        self.event("Interrupt")
        self.event("Stop", last_assistant_message=" ")
        self.event("Stop", turn_id="other", last_assistant_message="wrong turn")
        self.event("Stop", agent_id="other", last_assistant_message="wrong agent")
        self.assertIn(closing["id"], self.event("SessionStart", source="resume"))
        self.event(turn_id="second")
        _, new = self.rows()
        self.rows("done", "--reply-to", new["id"], closing["id"])
        self.event("Stop", last_assistant_message="late")
        self.assertEqual(len(self.rows()), 2)
        self.event("Stop", turn_id="second", last_assistant_message="delivered")
        self.assertEqual(self.rows(), [new])

    def test_late_done_cannot_attach_to_next_turn(self):
        self.event()
        first, = self.rows()
        self.event("Interrupt")
        self.event(turn_id="second")
        _, second = self.rows()
        self.run_tool("done", first["id"], success=False)
        self.rows("done", second["id"])
        self.event("Stop", turn_id="second", last_assistant_message="Second answer only")
        self.assertEqual(self.rows(), [first])

    def test_references_survive_shared_note_and_stale_close(self):
        self.event()
        self.event()
        a, b = self.rows()
        saved, other = self.rows("save", "active", str(self.note), a["id"], b["id"])
        current, _ = self.rows("save", "active", str(self.note), saved["id"])
        self.assertEqual(current["id"].split(".")[0], a["id"].split(".")[0])
        self.assertIn(current["id"], self.event("SessionStart", source="compact"))
        self.run_tool("done", saved["id"], success=False)
        self.rows("done", current["id"])
        self.event("Stop", last_assistant_message="only A")
        self.assertEqual(self.rows(), [other])

    def test_private_metadata_only_and_missing_note(self):
        self.event()
        first, = self.rows()
        row, = self.rows("save", "blocked", str(self.note), first["id"])
        directory = self.config.parent / "antstack"
        self.assertEqual(directory.stat().st_mode & 0o777, 0o700)
        for path in directory.iterdir():
            self.assertFalse(path.stat().st_mode & 0o077)
            self.assertNotIn(b"PROMPT_CANARY", path.read_bytes())
            self.assertNotIn(b"NOTE_CANARY", path.read_bytes())
        self.note.unlink()
        self.assertTrue(self.rows()[0]["missing"])
        self.run_tool("save", "active", str(self.note), row["id"], success=False)
        self.assertIn(row["id"], self.event("SessionStart", source="resume"))

    def test_no_other_event_or_agent_and_bounded_context(self):
        for source in ("startup", "fork", "clear"):
            self.assertFalse(self.event("SessionStart", source=source))
        self.assertFalse(self.event(agent_id="child"))
        self.assertFalse(self.rows())
        for _ in range(8):
            result = self.event()
        self.assertLess(len(result), 1100)
        self.assertEqual(len(self.rows()), 8)
        self.assertIn(self.rows()[-1]["id"], result)

    def test_invalid_hook_payload_fails_open_without_leak(self):
        for invalid in ("PROMPT_CANARY", "[]", '{"hook_event_name":"UserPromptSubmit"}'):
            message = json.loads(self.run_tool("hook", stdin=invalid))
            self.assertEqual(list(message), ["systemMessage"])
        self.assertFalse(self.rows())

    def test_merge_is_reversible_and_preserves_other_hook_positions(self):
        original = {"hooks": {"UserPromptSubmit": [{"hooks": [{"type": "command", "command": "existing"}]}]}}
        self.config.write_text(json.dumps(original))
        self.run_tool(script=CONFIGURE, success=False)
        self.assertEqual(json.loads(self.config.read_text()), original)
        for _ in range(2):
            self.run_tool("--apply", script=CONFIGURE)
        self.run_tool(script=CONFIGURE)
        data = json.loads(self.config.read_text())["hooks"]
        self.assertEqual(len(data["UserPromptSubmit"]), 2)
        self.assertEqual(data["UserPromptSubmit"][0], original["hooks"]["UserPromptSubmit"][0])
        self.assertEqual(data["SessionStart"][0]["matcher"], "^(resume|compact)$")
        self.run_tool("--remove", script=CONFIGURE)
        self.assertEqual(json.loads(self.config.read_text()), original)

    def test_conflicting_definition_is_not_replaced(self):
        self.run_tool("--apply", script=CONFIGURE)
        modified = self.config.read_text().replace("Check Antstack", "Changed")
        self.config.write_text(modified)
        self.run_tool("--apply", script=CONFIGURE, success=False)
        self.assertEqual(self.config.read_text(), modified)
