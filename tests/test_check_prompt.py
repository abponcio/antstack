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
ROLES = {
    "architect": "Independently evaluate designs.",
    "qa_engineer": "Check behavior, negative cases and nearby regressions.",
    "code_reviewer": "Review the complete change.",
    "ui_ux_designer": "Define interaction criteria.",
    "ux_developer": "Implement the design.",
    "uat_tester": "Exercise the journey.",
}


def message(role, text):
    return {"type": "message", "role": role, "content": [{"type": "input_text", "text": text}]}


def prompt(project=None):
    body = GLOBAL
    if project is not None:
        body += check_prompt.PROJECT_SEPARATOR + project
    title = f"# AGENTS.md instructions for {DIRECTORY}" if project is not None else "# AGENTS.md instructions"
    catalog = "\n".join(f"{name}: {{\n{description}\n}}" for name, description in ROLES.items())
    return [
        message("user", f"{title}\n\n<INSTRUCTIONS>\n{body}\n</INSTRUCTIONS>"),
        message("developer", "<skills_instructions>\n### Skill roots\n"
                f"- `r1` = `{Path.home() / '.agents/skills'}`\n### Available skills\n"
                "- autopilot: Review a PR (file: r1/autopilot/SKILL.md)\n"
                "- ux-consistency: (file: r1/ux-consistency/SKILL.md)\n"
                f"- acceptance-testing: (file: {Path.home()}/.agents/skills/acceptance-testing/SKILL.md)\n"
                "</skills_instructions>"),
        {"type": "additional_tools", "role": "developer", "tools": [
            {"name": "collaboration", "tools": [
                {"name": "spawn_agent", "parameters": {"properties": {
                    "agent_type": {"description": "Known roles:\n" + catalog}
                }}}
            ]}
        ]},
        message("user", f"<environment_context>\n  <cwd>{DIRECTORY}</cwd>\n</environment_context>"),
    ]


class PromptDeliveryTests(unittest.TestCase):
    def verify(self, payload, project=None, snippet=None):
        check_prompt.verify(payload, DIRECTORY, GLOBAL, project, snippet, ROLES)

    def test_both_contexts_and_portable_newlines(self):
        self.verify(prompt())
        self.verify(prompt(PROJECT), PROJECT, "Run one worker.  \r\nKeep artifacts local.\r\n")

    def test_quality_playbook_is_shared_by_planning_and_review(self):
        root = check_prompt.ROOT
        workflow = check_prompt.read_rules(root / "templates/engineering-workflow.md")
        review = root / "codex-skills/code-review"
        reference = "references/quality.md"
        self.assertIn(f"~/.codex/skills/code-review/{reference}", workflow)
        self.assertIn(reference, check_prompt.read_rules(review / "SKILL.md"))
        check_prompt.read_rules(review / reference)
        self.assertNotIn("Local engineering quality pilot", (root / "AGENTS.md").read_text())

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

    def test_required_skills_must_have_one_personal_source(self):
        for name in ("autopilot", "ux-consistency", "acceptance-testing"):
            payload = prompt()
            part = payload[1]["content"][0]
            original = part["text"]
            line = next(line for line in original.splitlines() if line.startswith(f"- {name}:"))
            wrong = line.replace(f"/{name}/", "/unrelated/")
            for replacement in ("", wrong, line + "\n" + wrong):
                part["text"] = original.replace(line, replacement)
                with self.subTest(name=name, replacement=replacement), self.assertRaisesRegex(ValueError, name):
                    self.verify(payload)

    def test_ambiguous_skill_root_fails_even_when_last_path_is_correct(self):
        payload = prompt()
        part = payload[1]["content"][0]
        part["text"] = part["text"].replace("- `r1`", "- `r1` = `/other`\n- `r1`")
        with self.assertRaisesRegex(ValueError, "ambiguous skill root"):
            self.verify(payload)

    def test_delivery_includes_the_independent_architect(self):
        self.assertIn("architect", check_prompt.REQUIRED_ROLES)

    def test_delivery_includes_qa(self):
        self.assertIn("qa_engineer", check_prompt.REQUIRED_ROLES)

    def test_required_profiles_must_be_unique_and_match_their_descriptions(self):
        for name, description in ROLES.items():
            payload = prompt()
            tool = payload[2]["tools"][0]["tools"][0]
            role = tool["parameters"]["properties"]["agent_type"]
            original = role["description"]
            entry = f"{name}: {{\n{description}\n}}"
            wrong = entry.replace(description, "Other profile.")
            for replacement in ("", wrong, entry + "\n" + wrong):
                role["description"] = original.replace(entry, replacement)
                with self.subTest(name=name, replacement=replacement), self.assertRaisesRegex(ValueError, name):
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
