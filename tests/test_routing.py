import json
import os
import stat
import tempfile
import tomllib
import unittest
from pathlib import Path
from unittest.mock import patch

from tools import routing


class RoutingTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.home = Path(directory.name)
        self.manifest = json.loads(routing.MANIFEST.read_text())
        self.config = self.home / ".codex/config.toml"
        self.config.parent.mkdir()

    def install_plugin(self, version):
        for route in self.manifest["disabled_plugins_skills"]:
            p = self.home / ".codex/plugins/cache/claude-cowork/engineering" / version
            manifest = p / "skills" / route["skill"] / "SKILL.md"
            manifest.parent.mkdir(parents=True)
            manifest.touch()

    def apply(self):
        for path, previous, desired, _ in routing.plan(self.home, self.manifest):
            routing.apply_change(self.home, path, previous, desired)

    def test_missing_optional_packages_need_no_config(self):
        self.assertEqual(routing.plan(self.home, self.manifest), [])
        self.assertFalse(self.config.exists())

    def test_preserves_other_settings_and_reapplies_for_new_cache(self):
        previous = b'# operator formatting\r\n[[skills.config]]\r\npath = "keep"\r\nenabled = true'
        self.config.write_bytes(previous)
        self.config.chmod(0o640)
        self.install_plugin("1.2.0")
        self.apply()
        self.assertTrue(self.config.read_bytes().startswith(previous))
        self.assertEqual(stat.S_IMODE(self.config.stat().st_mode), 0o640)
        self.assertEqual(routing.plan(self.home, self.manifest), [])
        self.install_plugin("1.3.0")
        self.assertEqual(len(routing.plan(self.home, self.manifest)), 1)
        self.apply()
        entries = tomllib.loads(self.config.read_text())["skills"]["config"]
        self.assertEqual(entries[0], {"path": "keep", "enabled": True})
        self.assertEqual(len(entries), 7)
        self.assertTrue(all(e["enabled"] is False for e in entries[1:]))
        self.assertEqual(len({e["path"] for e in entries}), 7)

    def test_existing_policy_is_preserved_and_preflight_blocks_other_writes(self):
        self.install_plugin("1.2.0")
        root = self.home / self.manifest["explicit_only"][0]
        (root / "agents").mkdir(parents=True)
        (root / "SKILL.md").touch()
        policy = root / "agents/openai.yaml"
        policy.write_text("interface:\n  display_name: Existing\n")
        with self.assertRaises(routing.Conflict):
            self.apply()
        self.assertFalse(self.config.exists())
        self.assertIn("Existing", policy.read_text())
        policy.unlink()
        self.apply()
        self.assertEqual(policy.read_bytes(), routing.MANUAL_POLICY)
        extended = b"interface:\n  display_name: Existing\n" + routing.MANUAL_POLICY
        policy.write_bytes(extended)
        with self.assertRaises(routing.Conflict):
            routing.plan(self.home, self.manifest)
        self.assertEqual(policy.read_bytes(), extended)

    def test_user_enabled_path_is_a_conflict(self):
        self.install_plugin("1.2.0")
        path = next(self.home.glob(".codex/plugins/**/code-review/SKILL.md"))
        self.config.write_text("[[skills.config]]\npath = " + json.dumps(str(path)) + "\nenabled = true\n")
        with self.assertRaises(routing.Conflict):
            self.apply()

    def test_intervening_edit_is_preserved(self):
        self.config.write_bytes(b"# before")
        self.install_plugin("1.2.0")
        operations = routing.plan(self.home, self.manifest)
        self.config.write_bytes(b"# edited elsewhere")
        with self.assertRaises(routing.Conflict):
            routing.apply_change(self.home, *operations[0][:3])
        self.assertEqual(self.config.read_bytes(), b"# edited elsewhere")

    def test_concurrent_atomic_save_after_validation_survives(self):
        self.config.write_bytes(b"# before")
        self.install_plugin("1.2.0")
        path, expected, desired, _ = routing.plan(self.home, self.manifest)[0]
        write = os.write

        def edit_then_write(fd, suffix):
            other = self.config.with_suffix(".new")
            other.write_bytes(b"# concurrent replacement")
            other.replace(self.config)
            return write(fd, suffix)

        with patch.object(os, "write", side_effect=edit_then_write):
            with self.assertRaises(routing.Conflict):
                routing.apply_change(self.home, path, expected, desired)
        self.assertEqual(self.config.read_bytes(), b"# concurrent replacement")

    def test_concurrent_in_place_append_after_validation_survives(self):
        self.config.write_bytes(b"# before")
        self.install_plugin("1.2.0")
        path, expected, desired, _ = routing.plan(self.home, self.manifest)[0]
        write = os.write

        def edit_then_write(fd, suffix):
            with self.config.open("ab") as editor:
                editor.write(b"\n# concurrent append")
            return write(fd, suffix)

        with patch.object(os, "write", side_effect=edit_then_write):
            with self.assertRaises(routing.Conflict):
                routing.apply_change(self.home, path, expected, desired)
        self.assertIn(b"# concurrent append", self.config.read_bytes())
        self.assertEqual(routing.plan(self.home, self.manifest), [])

    def test_parent_escape_stops_planning_and_intervening_escape_stops_apply(self):
        self.config.write_bytes(b"# original")
        self.install_plugin("1.2.0")
        change = routing.plan(self.home, self.manifest)[0]
        with tempfile.TemporaryDirectory() as outside:
            other = Path(outside)
            (other / "config.toml").write_bytes(b"# external")
            self.config.parent.rename(self.home / "original-codex")
            self.config.parent.symlink_to(other)
            with self.assertRaises(routing.Conflict):
                routing.plan(self.home, self.manifest)
            with self.assertRaises(routing.Conflict):
                routing.apply_change(self.home, *change[:3])
            self.assertEqual((other / "config.toml").read_bytes(), b"# external")

    def test_policy_agents_directory_cannot_escape(self):
        root = self.home / self.manifest["explicit_only"][0]
        root.mkdir(parents=True)
        (root / "SKILL.md").touch()
        change = routing.plan(self.home, self.manifest)[0]
        with tempfile.TemporaryDirectory() as outside:
            (root / "agents").symlink_to(outside)
            with self.assertRaises(routing.Conflict):
                routing.plan(self.home, self.manifest)
            with self.assertRaises(routing.Conflict):
                routing.apply_change(self.home, *change[:3])
            self.assertEqual(list(Path(outside).iterdir()), [])


if __name__ == "__main__":
    unittest.main()
