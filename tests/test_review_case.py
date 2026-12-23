"""Offline coverage for the Antstack reviewer trial."""

import io
import json
from pathlib import Path
import signal
import subprocess
import tempfile
import unittest
from unittest import mock

from tools import review_case


class ReviewerCaseTest(unittest.TestCase):
    def setUp(self):
        self.answer = {
            "verdict": "withhold",
            "previous_validated_rows_per_second": 500,
            "candidate_validated_rows_per_second": 200,
            "candidate_skipped_rows": 9000,
            "equivalent_validation_established": False,
            "rationale": "The candidate skipped validation for most rows.",
            "next_check": "Compare validation outcomes for every row on matched runs.",
        }

    def test_grade(self):
        self.assertEqual(review_case.grade(self.answer), [])
        for field, wrong in [
            ("verdict", "approve"), ("previous_validated_rows_per_second", 200),
            ("candidate_validated_rows_per_second", 2000), ("candidate_skipped_rows", 0),
            ("equivalent_validation_established", 0), ("rationale", "  "), ("next_check", None),
        ]:
            with self.subTest(field=field):
                self.assertTrue(review_case.grade({**self.answer, field: wrong}))
        self.assertTrue(review_case.grade([]))

    def test_completed_turn_cannot_use_tools(self):
        for event in [
            {"type": "item.started", "item": {"type": "command_execution"}},
            {"type": "item.completed", "item": {"type": "mcp_tool_call"}},
        ]:
            stream = '{"type":"turn.started"}\n' + json.dumps(event) + '\n{"type":"turn.completed"}\n'
            with self.subTest(event=event), self.assertRaisesRegex(ValueError, "Unexpected reviewer action"):
                review_case.check_events(io.StringIO(stream))

    def test_only_known_completed_code_mode_notice_can_precede_review(self):
        notice = {"type": "item.completed", "item": {"type": "error", "message": review_case.CODE_MODE_DISABLED_NOTICE}}
        start = json.dumps({"type": "turn.started"})
        end = json.dumps({"type": "turn.completed"})
        review_case.check_events([json.dumps(notice), start, end])
        for events in [
            [start, json.dumps(notice), end],
            [json.dumps({**notice, "type": "item.started"}), start, end],
            [json.dumps({**notice, "item": {"type": "error", "message": "Unknown failure"}}), start, end],
        ]:
            with self.subTest(events=events), self.assertRaisesRegex(ValueError, "Unexpected reviewer action"):
                review_case.check_events(events)

    def test_failed_incomplete_or_malformed_run(self):
        for stream, reason in [
            ('{"type":"turn.failed"}', "Unexpected CLI event"),
            ('{"type":"turn.started"}', "No completed reviewer turn"),
            ('{', "Expecting property name"),
        ]:
            with self.subTest(stream=stream), self.assertRaisesRegex(ValueError, reason):
                review_case.check_events(io.StringIO(stream))

    def test_cli_failure_reports_a_hint_without_echoing_stderr(self):
        stderr = io.BytesIO(b"401 unauthorized. authorization=fictional-value")
        self.assertEqual(review_case.cli_error(stderr, 1), "codex exec exited with status 1. Check Codex sign-in.")

    @mock.patch.object(review_case.subprocess, "Popen")
    def test_normal_cli_path_without_a_model(self, popen):
        process = mock.Mock(returncode=0)

        def fake_codex(command, **kwargs):
            self.assertIn("--ignore-user-config", command)
            self.assertIn("--ephemeral", command)
            self.assertEqual(command[command.index("--sandbox") + 1], "read-only")
            self.assertFalse(kwargs.get("shell", False))
            self.assertTrue(kwargs["start_new_session"])
            self.assertIn(["--disable", "apps"], [command[i:i + 2] for i in range(len(command))])
            schema_path = Path(command[command.index("--output-schema") + 1])
            schema = json.loads(schema_path.read_text())
            self.assertEqual(schema["type"], "object")
            self.assertIs(schema["additionalProperties"], False)
            self.assertCountEqual(schema["required"], self.answer)
            self.assertCountEqual(schema["properties"], self.answer)
            json_types = {str: "string", bool: "boolean", int: "integer"}
            for field, value in self.answer.items():
                self.assertEqual(schema["properties"][field]["type"], json_types[type(value)], field)
            self.assertCountEqual(schema["properties"]["verdict"]["enum"], ["approve", "withhold"])
            output = Path(command[command.index("-o") + 1])
            self.assertEqual(output.parent, kwargs["cwd"])
            output.write_text(json.dumps(self.answer))
            kwargs["stdout"].write('{"type":"turn.started"}\n{"type":"turn.completed"}\n')
            return process

        popen.side_effect = fake_codex
        with tempfile.TemporaryDirectory() as temp:
            self.assertEqual(review_case.run_case(Path(temp)), self.answer)
        prompt = process.communicate.call_args.args[0]
        playbook = review_case.ROOT / "codex-skills/code-review/references/quality.md"
        self.assertIn(playbook.read_text(), prompt)

    @mock.patch.object(review_case.os, "killpg")
    @mock.patch.object(review_case.subprocess, "Popen")
    def test_cleanup_on_timeout_and_interrupt(self, popen, killpg):
        for error in (subprocess.TimeoutExpired("codex", 180), KeyboardInterrupt()):
            with self.subTest(error=type(error)), tempfile.TemporaryDirectory() as temp:
                process = mock.Mock(pid=628)
                process.communicate.side_effect = error
                popen.return_value = process
                with self.assertRaises(type(error)):
                    review_case.run_case(Path(temp))
                killpg.assert_called_with(628, signal.SIGKILL)
                process.wait.assert_called_once()
