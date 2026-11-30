import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


CHECK = Path(__file__).resolve().parents[1] / "tools" / "check.py"


class DriftCheckTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.source = Path(temporary.name) / "source"
        self.home = Path(temporary.name) / "home"
        self.engineering = "## Engineering workflow\n\nRead ~/.codex/skills/review/SKILL.md.\n"
        self.lead = "## Lead engineering agent\n\nAssign one owner.\n"
        self.write(self.source / "templates/engineering-workflow.md", self.engineering)
        self.write(self.source / "templates/lead-agent.md", self.lead)
        self.active = self.home / ".codex/AGENTS.md"
        self.document = (
            "## Local rules\n\n```md\n## Engineering workflow\n```\n\n"
            + self.engineering.replace("~/", str(self.home) + "/")
            + "\n## Unrelated user section\n\nOther guidance.\n\n" + self.lead
        )
        self.write(self.active, self.document)
        files = (
            ("roles/reviewer.toml", ".codex/agents/reviewer.toml"),
            ("skills/diff/SKILL.md", ".agents/skills/diff/SKILL.md"),
            ("skills/diff/bin/baseline.py", ".agents/skills/diff/bin/baseline.py"),
            ("codex-skills/review/SKILL.md", ".codex/skills/review/SKILL.md"),
        )
        for source, installed in files:
            self.write(self.source / source, f"Owned {source}\n")
            self.write(self.home / installed, f"Owned {source}\n")

    def write(self, path, text):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def check(self):
        return subprocess.run(
            [sys.executable, str(CHECK), "--source", str(self.source), "--home", str(self.home)],
            text=True, capture_output=True, check=False,
        )

    def test_matches_owned_files_and_sections_with_other_user_content(self):
        extra = self.home / ".agents/skills/diff/extra-user-file"
        self.write(extra, "Other owner\n")
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Matched 4 owned files and 2 instruction sections", result.stdout)
        self.assertEqual(extra.read_text(), "Other owner\n")

    def test_changed_missing_and_retired_files_are_reported_without_writes(self):
        changed = self.home / ".agents/skills/diff/bin/baseline.py"
        missing = self.home / ".codex/agents/reviewer.toml"
        retired = self.home / ".agents/skills/developer-style/SKILL.md"
        self.write(changed, "Unexpected edit\n")
        missing.unlink()
        self.write(retired, "Old reviewer\n")
        result = self.check()
        self.assertEqual(result.returncode, 1)
        for name in (changed.name, missing.name, "Retired skill reappeared"):
            self.assertIn(name, result.stderr)
        self.assertEqual(changed.read_text(), "Unexpected edit\n")
        self.assertFalse(missing.exists())
        self.assertTrue(retired.exists())

    def test_changed_missing_and_duplicate_sections_fail(self):
        cases = (
            (self.document.replace("Assign one owner.", "Assign nobody."), "Changed section"),
            (self.document.removesuffix(self.lead), "found 0"),
            (self.document + "\n" + self.lead, "found 2"),
        )
        for document, message in cases:
            with self.subTest(message=message):
                self.write(self.active, document)
                result = self.check()
                self.assertEqual(result.returncode, 1)
                self.assertIn(message, result.stderr)

    def test_missing_source_template_and_empty_source_group_fail(self):
        (self.source / "templates/lead-agent.md").unlink()
        (self.source / "roles/reviewer.toml").unlink()
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn("templates/lead-agent.md", result.stderr)
        self.assertIn("No owned files in source group roles", result.stderr)


if __name__ == "__main__":
    unittest.main()
