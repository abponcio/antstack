"""Regression coverage for accessing committed baselines beside live, dirty trees."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile
import unittest

HELPER = Path(__file__).resolve().parents[1] / "skills/diff/scripts/export_baseline.py"


class AccessibilityBaselineTest(unittest.TestCase):
    def setUp(self):
        sandbox = tempfile.TemporaryDirectory()
        self.addCleanup(sandbox.cleanup)
        self.root = Path(sandbox.name)
        self.repo = self.root / "user-checkout"
        self.repo.mkdir()
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Workshop Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "core.hooksPath", os.devnull)
        self.page = self.repo / "page.txt"
        self.page.write_text("released page\n")
        self.git("add", "page.txt")
        self.git("commit", "-qm", "released")
        self.git("branch", "release")
        self.page.write_text("current commit\n")
        self.git("commit", "-qam", "candidate")
        self.page.write_text("user's saved work\n")
        self.git("stash", "push", "-qm", "pre-existing user stash")

    def git(self, *args):
        return subprocess.check_output(["git", "-C", self.repo, *args], env=self.env)

    def export(self, ref, destination, *, check=True, extra_env=None):
        return subprocess.run(
            [sys.executable, HELPER, self.repo, ref, destination],
            env=self.env | (extra_env or {}), capture_output=True, text=True, check=check,
        )

    def user_state(self):
        return {
            "branch": self.git("symbolic-ref", "HEAD"),
            "head": self.git("rev-parse", "HEAD"),
            "index": self.git("ls-files", "-s", "-z"),
            "status": self.git("status", "--porcelain=v1", "-z"),
            "files": {p.name: p.read_bytes() for p in self.repo.iterdir() if p.is_file()},
            "stashes": self.git("stash", "list", "--format=%H %gd %gs"),
        }

    def test_clean_tree_with_existing_stash_exports_head(self):
        before = self.user_state()
        self.assertEqual(before["status"], b"")
        self.assertIn(b"pre-existing user stash", before["stashes"])
        baseline = self.root / "baseline"
        result = self.export("HEAD", baseline)
        self.assertEqual(result.stdout.strip(), before["head"].decode().strip())
        self.assertEqual((baseline / "page.txt").read_text(), "current commit\n")
        self.assertEqual(self.user_state(), before)

    def test_staged_unstaged_and_untracked_survive_branch_and_head_exports(self):
        self.page.write_text("staged change\n")
        self.git("add", "page.txt")
        self.page.write_text("unfinished edit\n")
        (self.repo / "new.txt").write_text("untracked candidate asset\n")
        before = self.user_state()
        for ref, expected in (("release", "released page\n"), ("HEAD", "current commit\n")):
            with self.subTest(ref=ref):
                baseline = self.root / ref
                result = self.export(ref, baseline)
                self.assertEqual(result.stdout.strip(), self.git("rev-parse", ref).decode().strip())
                self.assertEqual((baseline / "page.txt").read_text(), expected)
                self.assertFalse((baseline / "new.txt").exists())
                self.assertEqual(self.user_state(), before)

    def test_invalid_target_and_existing_or_in_checkout_destination_leave_state_intact(self):
        before = self.user_state()
        existing = self.root / "existing"
        existing.mkdir()
        (existing / "keep").write_text("user file")
        dangling = self.root / "dangling"
        dangling.symlink_to(self.root / "absent")
        for ref, dest in (("missing-ref", self.root / "invalid"), ("HEAD", existing), ("HEAD", dangling),
                          ("HEAD", self.repo / "unwanted")):
            with self.subTest(ref=ref, dest=dest):
                self.assertNotEqual(self.export(ref, dest, check=False).returncode, 0)
                self.assertEqual(self.user_state(), before)
        self.assertEqual((existing / "keep").read_text(), "user file")
        self.assertFalse((self.root / "invalid").exists())
        self.assertFalse((self.root / "absent").exists())

    def test_unsafe_archive_is_rejected_without_leaking_a_partial_export(self):
        (self.repo / "escape").symlink_to("../outside")
        self.git("add", "escape")
        self.git("commit", "-qm", "fixture with escaping link")
        before = self.user_state()
        baseline = self.root / "baseline"
        self.assertNotEqual(self.export("HEAD", baseline, check=False).returncode, 0)
        self.assertFalse(baseline.exists())
        self.assertEqual(self.user_state(), before)

    def test_explicit_repository_wins_over_another_git_environment(self):
        other = self.root / "other"
        other.mkdir()
        def other_git(*args):
            subprocess.run(["git", "-C", other, *args], check=True, env=self.env)

        other_git("init", "-q", "-b", "main")
        (other / "page.txt").write_text("different repository\n")
        other_git("add", "page.txt")
        other_git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                  "-c", "core.hooksPath=" + os.devnull, "commit", "-qm", "independent commit")
        extra = {
            "GIT_DIR": str(other / ".git"),
            "GIT_WORK_TREE": str(other),
            "GIT_COMMON_DIR": str(other / ".git"),
            "GIT_INDEX_FILE": str(other / ".git/index"),
            "GIT_OBJECT_DIRECTORY": str(other / ".git/objects"),
        }
        before = self.user_state()
        baseline = self.root / "baseline"
        receipt = self.export("HEAD", baseline, extra_env=extra)
        self.assertEqual(receipt.stdout.strip(), before["head"].decode().strip())
        self.assertEqual((baseline / "page.txt").read_text(), "current commit\n")
        blocked = self.export("HEAD", self.repo / "inside", extra_env=extra, check=False)
        self.assertNotEqual(blocked.returncode, 0)
        self.assertFalse((self.repo / "inside").exists())
        self.assertEqual(self.user_state(), before)


if __name__ == "__main__":
    unittest.main()
