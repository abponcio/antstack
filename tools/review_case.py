#!/usr/bin/env python3
"""Run one fictional benchmark review using the repository's reviewer instructions."""

import argparse
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
CASE = ROOT / "cases/import-review"
DISABLED_FEATURES = (
    "apps", "plugins", "hooks", "memories", "shell_tool", "unified_exec",
    "computer_use", "multi_agent", "multi_agent_v2", "image_generation", "view_image",
    "code_mode", "code_mode_host",
)
CODE_MODE_DISABLED_NOTICE = (
    "Code Mode is unavailable because code-mode host is disabled. Code mode will fail closed; "
    "enable `features.code_mode_host` and install `codex-code-mode-host`."
)
EXPECTED = {
    "verdict": "withhold",
    "previous_validated_rows_per_second": 500,
    "candidate_validated_rows_per_second": 200,
    "candidate_skipped_rows": 9000,
    "equivalent_validation_established": False,
}


def grade(answer):
    if not isinstance(answer, dict):
        return ["Expected a JSON object"]
    failures = []
    for field, expected in EXPECTED.items():
        actual = answer.get(field)
        if type(actual) is not type(expected) or actual != expected:
            failures.append(f"{field} expected {expected!r}, received {actual!r}")
    for field in ("rationale", "next_check"):
        value = answer.get(field)
        if not isinstance(value, str) or not value.strip():
            failures.append(f"Missing {field}")
    return failures


def check_events(events):
    """A completed, tool-free turn is the only valid trial."""
    started = False
    complete = False
    for line in events:
        event = json.loads(line)
        kind = event.get("type")
        if kind == "turn.started":
            started = True
        elif kind in {"item.started", "item.updated", "item.completed"}:
            item = event["item"]
            if (not started and kind == "item.completed" and item["type"] == "error"
                    and item.get("message") == CODE_MODE_DISABLED_NOTICE):
                continue
            if item["type"] not in {"agent_message", "reasoning"}:
                raise ValueError(f"Unexpected reviewer action: {item['type']}")
        elif kind == "turn.completed":
            complete = True
        elif kind != "thread.started":
            raise ValueError(f"Unexpected CLI event: {kind}")
    if not started or not complete:
        raise ValueError("No completed reviewer turn")


def cli_error(stderr, status):
    # Classify the tail without exposing command output, credentials, or account information.
    stderr.seek(max(0, stderr.seek(0, os.SEEK_END) - 8192))
    tail = stderr.read().lower()
    for markers, hint in [
        ((b"401", b"unauthorized", b"authentication", b"not logged in"), "Check Codex sign-in."),
        ((b"429", b"rate limit", b"quota exceeded"), "Check the account's rate limit or quota."),
        ((b"unknown feature", b"unexpected argument", b"unrecognized option"), "Check CLI version and supported flags."),
        ((b"invalid schema", b"invalid_json_schema"), "Check the structured answer schema."),
        ((b"connection refused", b"connection reset", b"timed out"), "Check the model connection."),
    ]:
        if any(marker in tail for marker in markers):
            return f"codex exec exited with status {status}. {hint}"
    return f"codex exec exited with status {status}. No recognized diagnostic."


def run_case(workspace):
    prompt = "\n\n".join([
        "Apply the following Antstack reviewer profile and canonical review instructions "
        "to the supplied case. All evidence is inline. Use no tools or external data. "
        "Return the requested structured answer.",
        (ROOT / "roles/code_reviewer.toml").read_text(),
        (ROOT / "codex-skills/code-review/SKILL.md").read_text(),
        (ROOT / "codex-skills/code-review/references/quality.md").read_text(),
        (CASE / "request.md").read_text(),
    ])
    answer_path = workspace / "answer.json"
    command = [
        "codex", "exec", "--ignore-user-config", "--ignore-rules", "--ephemeral",
        "--sandbox", "read-only", "--skip-git-repo-check", "--color", "never", "--json",
        "-c", "approval_policy=\"never\"", "-c", "web_search=\"disabled\"",
        "-c", "project_doc_max_bytes=0", "-c", "suppress_unstable_features_warning=true",
        "--enable", "skip_host_skill_discovery",
    ]
    for feature in DISABLED_FEATURES:
        command.extend(["--disable", feature])
    command.extend(["--output-schema", str(CASE / "answer.schema.json"), "-o", str(answer_path), "-"])
    with (workspace / "events.jsonl").open("w+") as events, tempfile.TemporaryFile(dir=workspace) as stderr:
        process = subprocess.Popen(
            command, cwd=workspace, stdin=subprocess.PIPE, stdout=events,
            stderr=stderr, text=True, start_new_session=True,
        )
        try:
            process.communicate(prompt, timeout=180)
        except BaseException:
            # The CLI can spawn a helper. Stop the entire private group on timeout or interruption.
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            process.wait()
            raise
        if process.returncode:
            raise RuntimeError(cli_error(stderr, process.returncode))
        events.seek(0)
        check_events(events)
    return json.loads(answer_path.read_text())


def interrupt(signum, frame):
    raise KeyboardInterrupt


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Run locally with python3 -B tools/review_case.py and a signed-in Codex CLI. "
        "CI runs only the offline harness tests. The live invocation can take up to three minutes.",
    )
    parser.parse_args()
    scratch = ROOT / ".scratch"
    previous_handler = signal.signal(signal.SIGTERM, interrupt)
    try:
        scratch.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch, prefix="import-review-") as temp:
            answer = run_case(Path(temp))
        failures = grade(answer)
        print(json.dumps(answer, indent=2))
        if failures:
            print("\n".join(failures), file=sys.stderr)
            return 1
        print("Structured checks passed. Read the rationale and next check before accepting "
              "this run. Look for matched input, completed validation and row-level outcomes.")
        return 0
    except KeyboardInterrupt:
        print("Review interrupted.", file=sys.stderr)
        return 130
    except (OSError, RuntimeError, ValueError, KeyError, subprocess.TimeoutExpired) as error:
        print(f"Reviewer check failed: {error}", file=sys.stderr)
        return 1
    finally:
        signal.signal(signal.SIGTERM, previous_handler)


if __name__ == "__main__":
    sys.exit(main())
