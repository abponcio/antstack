"""Offline comparison of fictional task trees. Never read the user's Codex history."""
from contextlib import redirect_stderr
import io
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest

from tools.token_trial import compare, measure, parse_args


class Trial(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name)
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript("""
            CREATE TABLE threads(id, rollout_path, tokens_used, model, reasoning_effort);
            CREATE TABLE thread_spawn_edges(parent_thread_id, child_thread_id);
            INSERT INTO thread_spawn_edges VALUES ('base','child'),('child','grandchild');
        """)
        for name in ("base", "child", "grandchild", "pilot"):
            self.thread(name, 2 if name == "pilot" else 1)

    def thread(self, name, turns):
        path = self.directory/name
        self.db.execute("INSERT INTO threads VALUES (?,?,?,'model','high')",
                        (name, str(path), 100*turns))
        with path.open("w") as stream:
            def emit(kind, **payload):
                payload["turn_id"] = str(index)
                print(json.dumps(dict(type=kind, payload=payload)), file=stream)
            for index in range(turns):
                emit("event_msg", type="task_started")
                emit("turn_context", model="model", effort="high")
                emit("response_item", text="x"*80000)
                emit("token_usage_record", model="model", thread_id=name,
                     usage=dict(input_tokens=90, cached_input_tokens=75, output_tokens=10,
                                reasoning_output_tokens=4, total_tokens=100),
                     thread_token_usage=dict(total_tokens=100*(index+1)))
                emit("event_msg", type="task_complete")

    def pair(self):
        return measure(self.db, ["base"], ["pilot"])

    def test_descendants_and_followups_count_once(self):
        pair = self.pair()
        self.assertEqual(pair["baseline"], dict(threads=3, calls=3, uncached=45,
                                               cached=225, output=30, total=300))
        self.assertEqual(pair["pilot"]["total"], 200)
        self.assertEqual(compare(pair, True, "both-pass")["change_percent"], -33.33)
        reverse = measure(self.db, ["pilot"], ["base"])
        self.assertEqual(compare(reverse, True, "both-pass")["verdict"], "higher")

    def test_unmatched_or_missing_quality_is_never_a_win(self):
        for matched, quality in [(True, "failed"), (True, "unknown"), (False, "both-pass")]:
            verdict = compare(self.pair(), matched, quality)
            self.assertEqual(verdict["verdict"], "inconclusive")
            self.assertNotIn("change_percent", verdict)

    def test_unmatched_effort(self):
        self.db.execute("UPDATE threads SET reasoning_effort='low' WHERE id='child'")
        with self.assertRaises(ValueError):
            self.pair()

    def test_quality_is_a_single_assessment(self):
        flags = ["--baseline", "base", "--pilot", "pilot", "--matched"]
        self.assertEqual(parse_args(flags).quality, "unknown")
        self.assertEqual(parse_args(flags + ["--quality", "both-pass"]).quality, "both-pass")
        for first, last in [("failed", "both-pass"), ("both-pass", "failed"),
                            ("unknown", "both-pass"), ("both-pass", "both-pass")]:
            with self.subTest(first=first, last=last), redirect_stderr(io.StringIO()) as errors:
                with self.assertRaises(SystemExit) as exc:
                    parse_args(flags + ["--quality", first, "--quality=" + last])
                self.assertEqual(exc.exception.code, 2)
                self.assertIn("--quality", errors.getvalue())

    def test_disjoint_and_complete(self):
        with self.assertRaises(ValueError):
            measure(self.db, ["base"], ["child"])
        self.db.execute("DELETE FROM threads WHERE id='grandchild'")
        with self.assertRaises(ValueError):
            self.pair()

    def test_missing_record_or_incomplete_turn(self):
        path = self.directory/"pilot"
        lines = path.read_text().splitlines(keepends=True)
        for omitted in (3, 8, 9):
            path.write_text("".join(lines[:omitted] + lines[omitted+1:]))
            with self.assertRaises(ValueError):
                self.pair()

    def test_bad_cache_accounting(self):
        path = self.directory/"child"
        path.write_text(path.read_text().replace('"cached_input_tokens": 75',
                                                 '"cached_input_tokens": 91'))
        with self.assertRaises(ValueError):
            self.pair()

    def test_partial_tail_after_complete_run(self):
        path = self.directory/"pilot"
        original = path.read_bytes()
        for size in (5, 80000):
            path.write_bytes(original + b'{"type":"event_msg","payload":{"type":"task_started","turn_id":"' + b'x'*size)
            with self.assertRaisesRegex(ValueError, "Truncated"):
                self.pair()

    def test_repeated_flags_preserve_retries_and_reject_duplicates(self):
        self.thread("retry", 2)
        flags = ["--baseline", "base", "--pilot", "retry", "--pilot", "pilot"]
        args = parse_args(flags)
        result = compare(measure(self.db, args.baseline, args.pilot), True, "both-pass")
        self.assertEqual(result["pilot"]["total"], 400)
        self.assertEqual(result["verdict"], "higher")
        args = parse_args(flags + ["--baseline", "base"])
        with self.assertRaisesRegex(ValueError, "Overlapping"):
            measure(self.db, args.baseline, args.pilot)
