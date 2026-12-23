"""Compare isolated, complete Codex task trees on this Mac using numeric events only."""

import argparse
from collections import Counter
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys


def require(ok, message):
    if not ok:
        raise ValueError(message)


def records(path):
    # Ignore even very large tool results without buffering entire lines. A refused
    # usage record would leave a gap, so reject oversized metadata as well.
    with Path(path).open("rb") as stream:
        while line := stream.readline(65536):
            if not line.endswith(b"\n"):
                header = line[:160]
                while not line.endswith(b"\n"):
                    line = stream.readline(65536)
                    require(line, "Truncated event log")
                require(not any(key in header for key in
                                (b'"token_usage_record"', b'"turn_context"', b'"task_started"',
                                 b'"task_complete"', b'"turn_aborted"')), "Oversized trial metadata")
                continue
            if any(key in line[:160] for key in
                   (b'"token_usage_record"', b'"event_msg"', b'"turn_context"')):
                row = json.loads(line)
                yield row["type"], row["payload"]


def thread_usage(path, thread, expected, settings):
    result = Counter(threads=1)
    active = None
    configured = False
    calls = 0
    for kind, event in records(path):
        if kind == "event_msg":
            if event["type"] == "task_started":
                require(active is None, "Unfinished turn")
                active = event["turn_id"]
                configured = False
                calls = 0
            elif event["type"] == "task_complete":
                require(active and active == event["turn_id"] and calls, "Incomplete turn")
                active = None
            elif event["type"] == "turn_aborted":
                raise ValueError("Interrupted trial")
        elif kind == "turn_context":
            require(active and active == event["turn_id"] and
                    (event["model"], event["effort"]) == settings, "Changed model or effort")
            configured = True
        elif kind == "token_usage_record":
            require(configured and active and event["thread_id"] == thread and
                    event["turn_id"] == active and event["model"] == settings[0],
                    "Unmatched usage record")
            usage = event["usage"]
            inp, cached, out, total = (usage[k] for k in (
                "input_tokens", "cached_input_tokens", "output_tokens", "total_tokens"))
            require(all(type(n) is int and n >= 0 for n in (inp, cached, out, total))
                    and cached <= inp and total == inp + out, "Invalid token count")
            result.update(calls=1, uncached=inp-cached, cached=cached, output=out, total=total)
            require(result["total"] == event["thread_token_usage"]["total_tokens"],
                    "Missing or repeated usage")
            calls += 1
    require(active is None and result["total"] > 0 and result["total"] == expected,
            "Incomplete thread or missing usage")
    return result


def measure(db, baseline, pilot):
    seen = set()
    settings = None
    report = {}
    for label, roots in (("baseline", baseline), ("pilot", pilot)):
        pending = list(roots)
        counts = Counter()
        while pending:
            thread = pending.pop()
            require(thread not in seen, "Overlapping trial trees")
            seen.add(thread)
            row = db.execute("SELECT rollout_path, tokens_used, model, reasoning_effort "
                             "FROM threads WHERE id=?", (thread,)).fetchone()
            require(row and all(row), "Missing thread or metadata")
            path, expected, model, effort = row
            if settings is None:
                settings = (model, effort)
            require(settings == (model, effort), "Unmatched model or effort")
            counts.update(thread_usage(path, thread, expected, settings))
            pending.extend(child for child, in db.execute(
                "SELECT child_thread_id FROM thread_spawn_edges WHERE parent_thread_id=?", (thread,)))
        require(counts["total"], "Missing trial arm")
        report[label] = dict(counts)
    report["model"], report["effort"] = settings
    return report


def compare(report, matched, quality):
    before, after = report["baseline"]["total"], report["pilot"]["total"]
    result = dict(report, quality=quality, matched=matched)
    if matched and quality == "both-pass":
        result["change_percent"] = round(100 * (after - before) / before, 2)
        result["verdict"] = "lower" if after < before else "higher" if after > before else "equal"
    else:
        result["verdict"] = "inconclusive"
    return result


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=Path.home()/".codex/state_5.sqlite")
    for arm in ("baseline", "pilot"):
        parser.add_argument("--" + arm, nargs="+", action="extend", required=True, metavar="THREAD")
    parser.add_argument("--matched", action="store_true",
                        help="Attest equivalent task, snapshot, settings and complete run coverage")
    parser.add_argument("--quality", choices=["both-pass", "failed", "unknown"], action="append",
                        help="Independent outcome and coverage assessment for the pair")
    args = parser.parse_args(argv)
    grades = args.quality or ["unknown"]
    if len(grades) != 1:
        parser.error("supply --quality only once")
    args.quality = grades[0]
    return args


def main():
    args = parse_args()
    try:
        with closing(sqlite3.connect(args.db.resolve().as_uri() + "?mode=ro", uri=True)) as db:
            db.execute("BEGIN")
            report = measure(db, args.baseline, args.pilot)
        result = compare(report, args.matched, args.quality)
    except (OSError, sqlite3.Error, ValueError, KeyError, TypeError) as error:
        print("Inconclusive trial:", error, file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return int(result["verdict"] == "inconclusive")


if __name__ == "__main__":
    sys.exit(main())
