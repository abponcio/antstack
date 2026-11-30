"""Offline delivery checks for the fresh Codex prompt inspection."""

import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest import mock

from tools import check_prompt


DIRECTORY = Path("/fictional/checkout")
GLOBAL = "# Personal rules\nRun one job at a time.\nCheck the evidence."
PROJECT = "# Local rules\nRun one worker.\nKeep artifacts local."
ROLE = {"name": "code_reviewer", "description": "Review the complete change."}


def message(role, text):
    return {"type": "message", "role": role, "content": [{"type": "input_text", "text": text}]}


def prompt(project=None):
    body = GLOBAL
    if project is not None:
        body += check_prompt.PROJECT_SEPARATOR + project
    title = f"# AGENTS.md instructions for {DIRECTORY}" if project is not None else "# AGENTS.md instructions"
    return [
        message("user", f"{title}\n\n<INSTRUCTIONS>\n{body}\n</INSTRUCTIONS>"),
        message("developer", "<skills_instructions>\n### Skill roots\n"
                f"- `r1` = `{Path.home() / '.agents/skills'}`\n### Available skills\n"
                "- autopilot: Review a PR (file: r1/autopilot/SKILL.md)\n</skills_instructions>"),
        {"type": "additional_tools", "role": "developer", "tools": [
            {"name": "collaboration", "tools": [
                {"name": "spawn_agent", "parameters": {"properties": {
                    "agent_type": {"description": "Known roles:\ncode_reviewer: {\nReview the complete change.\n}"}
                }}}
            ]}
        ]},
        message("user", f"<environment_context>\n  <cwd>{DIRECTORY}</cwd>\n</environment_context>"),
    ]


class PromptDeliveryTests(unittest.TestCase):
    def verify(self, payload, project=None, snippet=None):
        check_prompt.verify(payload, DIRECTORY, GLOBAL, project, snippet, ROLE)

    def test_both_contexts_and_portable_newlines(self):
        self.verify(prompt())
        self.verify(prompt(PROJECT), PROJECT, "Run one worker.  \r\nKeep artifacts local.\r\n")

    def test_local_override_precedes_base_instructions(self):
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            base = project / "AGENTS.md"
            override = project / "AGENTS.override.md"
            base.write_text("Base project rules")
            self.assertEqual(check_prompt.effective_project_file(project), base)
            override.write_text(PROJECT)
            self.assertEqual(check_prompt.effective_project_file(project), override)
            override.write_text("")
            self.assertEqual(check_prompt.effective_project_file(project), base)

    def test_project_and_global_rules_must_be_in_the_correct_section(self):
        cases = [
            (prompt(PROJECT), None, None),
            (prompt(), PROJECT, None),
            (prompt(PROJECT.replace("Run one worker.", "")), PROJECT, None),
            (prompt(PROJECT), PROJECT, "Check the evidence."),
            (prompt(PROJECT), PROJECT, "Run one worker.\nRun another job."),
        ]
        for payload, project, snippet in cases:
            with self.subTest(project=project, snippet=snippet), self.assertRaises(ValueError):
                self.verify(payload, project, snippet)
        payload = prompt(PROJECT)
        payload[0]["content"][0]["text"] = payload[0]["content"][0]["text"].replace("Check the evidence.", "")
        payload.append(message("developer", GLOBAL))
        with self.assertRaisesRegex(ValueError, "global instructions"):
            self.verify(payload, PROJECT)

    def test_skill_and_role_mentions_elsewhere_cannot_satisfy_discovery(self):
        for index in (1, 2):
            payload = prompt()
            payload.append(message("developer", json.dumps(payload[index])))
            del payload[index]
            with self.subTest(index=index), self.assertRaises(ValueError):
                self.verify(payload)
        payload = prompt()
        part = payload[1]["content"][0]
        part["text"] = part["text"].replace("r1/autopilot/", "r1/unrelated/")
        with self.assertRaisesRegex(ValueError, "another skill source"):
            self.verify(payload)

    def test_wrong_working_directory_and_truncation_fail(self):
        for replacement in (("/fictional/checkout", "/other"), ("</INSTRUCTIONS>", ""), ("</skills_instructions>", "")):
            payload = prompt(PROJECT)
            for item in payload:
                for part in item.get("content", []):
                    part["text"] = part["text"].replace(*replacement)
            with self.subTest(replacement=replacement), self.assertRaises(ValueError):
                self.verify(payload, PROJECT)

    def test_cli_failure_and_unrecognized_output_do_not_disclose_raw_streams(self):
        for code, stdout in ((3, b"sensitive diagnostic"), (0, b"sensitive diagnostic"), (0, b'{"secret":123}')):
            result = subprocess.CompletedProcess([], code, stdout, b"sensitive diagnostic")
            with mock.patch.object(subprocess, "run", return_value=result), self.assertRaises(ValueError) as error:
                check_prompt.render(DIRECTORY)
            self.assertNotIn("secret", str(error.exception))
            self.assertNotIn("sensitive", str(error.exception))


if __name__ == "__main__":
    unittest.main()
