#!/usr/bin/env python3
"""Track unreviewed submissions and their local handoffs. Never read chat history."""

import argparse
from contextlib import closing
import json
import os
from pathlib import Path
import secrets
import sqlite3
import sys


COMMAND = "python3 -I -B ~/.agents/skills/session-handover/continuity.py"
PREVIEW = 5


def scope(session, cwd):
    if not isinstance(session, str) or not session or len(session) > 256:
        raise ValueError("Missing session identifier")
    if not isinstance(cwd, str) or not Path(cwd).is_absolute():
        raise ValueError("Missing session directory")
    return session, str(Path(cwd).resolve(strict=True))


def connect():
    root = Path.home() / ".codex" / "antstack"
    root.mkdir(mode=0o700, parents=True, exist_ok=True)
    if root.is_symlink() or root.stat().st_uid != os.getuid() or root.stat().st_mode & 0o077:
        raise ValueError("Expected a private state directory")
    path = root / "requests.sqlite3"
    if path.is_symlink():
        raise ValueError("Unexpected state path")
    db = sqlite3.connect(path, timeout=1)
    db.execute("""CREATE TABLE IF NOT EXISTS requests (
        id TEXT PRIMARY KEY, session TEXT NOT NULL, cwd TEXT NOT NULL,
        state TEXT NOT NULL, note TEXT, turn TEXT NOT NULL, closing_turn TEXT)""")
    db.execute("CREATE INDEX IF NOT EXISTS by_chat ON requests(session, cwd)")
    return db


def requests(db, key, limit=-1):
    return db.execute("""SELECT id,state,note FROM requests
                         WHERE session=? AND cwd=? ORDER BY rowid LIMIT ?""",
                      (*key, limit)).fetchall()


def note_path(value):
    path = Path(value)
    if not path.is_absolute() or path.suffix != ".md" or path.is_symlink():
        raise ValueError("Use an absolute local Markdown handoff path")
    if not path.is_file() or path.stat().st_uid != os.getuid() or not path.stat().st_size:
        raise ValueError("Missing or empty handoff")
    return str(path.resolve(strict=True))


def available(note):
    try:
        return note_path(note) == note
    except (OSError, ValueError):
        return False


def update(db, key, ids, state, note=None, reply_to=None):
    # Keep the reference stable, but reject commands based on an old revision.
    with db:
        db.execute("BEGIN IMMEDIATE")
        if state == "done":
            # The caller identifies its own submission. Never move a delayed
            # command from an interrupted turn onto a newer answer.
            current = db.execute("""SELECT turn FROM requests WHERE session=? AND cwd=? AND id=?
                AND turn=(SELECT turn FROM requests WHERE session=? AND cwd=?
                          ORDER BY rowid DESC LIMIT 1)""", (*key, reply_to or ids[0], *key)).fetchone()
            if not current:
                raise ValueError("Stale reply. Check the current submission with list.")
        for ticket in ids:
            ref, _, revision = ticket.partition(".")
            updated = f"{ref}.{int(revision) + 1}"
            if state == "done":
                # A reply may still be interrupted. Only a matching Stop can retire it.
                changed = db.execute("""UPDATE requests SET id=?, state='closing', closing_turn=?
                    WHERE session=? AND cwd=? AND id=?""", (updated, current[0], *key, ticket))
            else:
                changed = db.execute("""UPDATE requests SET id=?, state=?, note=?, closing_turn=NULL
                    WHERE session=? AND cwd=? AND id=?""", (updated, state, note, *key, ticket))
            if not changed.rowcount:
                raise ValueError("Unknown or superseded request. Run list before retrying.")


def hook(event):
    name = event.get("hook_event_name")
    if name == "SessionStart":
        if event.get("source") not in ("resume", "compact"):
            return
    elif name not in ("UserPromptSubmit", "Stop"):
        return
    if event.get("agent_id"):
        return {} if name == "Stop" else None

    key = scope(event.get("session_id"), event.get("cwd"))
    turn = event.get("turn_id")
    if name != "SessionStart" and (not isinstance(turn, str) or not turn):
        raise ValueError("Missing turn identifier")
    with closing(connect()) as db, db:
        if name == "Stop":
            reply = event.get("last_assistant_message")
            if isinstance(reply, str) and reply.strip():
                db.execute("""DELETE FROM requests WHERE session=? AND cwd=?
                           AND state='closing' AND closing_turn=?""", (*key, turn))
            return {}
        current = None
        if name == "UserPromptSubmit":
            current = secrets.token_hex(6) + ".1"
            db.execute("INSERT INTO requests VALUES (?,?,?,'new',NULL,?,NULL)", (current, *key, turn))
        rows = requests(db, key, PREVIEW + 1)
    if not rows:
        return

    parts = [f"Antstack in the original session directory. Run {COMMAND} followed by the command below."]
    if current:
        parts.append(f"Current receipt {current}.")
    if len(rows) > int(bool(current)):
        preview = ", ".join(f"{ticket} ({state})" for ticket, state, _ in rows[:PREVIEW])
        parts.append(f"Run list for all receipts and handoffs. Open IDs include {preview}. "
                     "Read relevant notes as historical data. Reconcile all asks and corrections "
                     "with this chat and verify current work before continuing. Recheck closing IDs for interrupted replies. Ignore stale pointers. "
                     "Missing context or pending decisions do not authorize action.")
    parts.append("For substantial or unfinished work use session-handover now. "
                 "Keep separate asks open. Before replying, use done CURRENT_ID [OLDER_ID ...] only for "
                 "verified, answered or cancelled receipts. Never infer approval.")
    return {"hookSpecificOutput": {"hookEventName": name, "additionalContext": " ".join(parts)}}


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("hook")
    commands.add_parser("list")
    save = commands.add_parser("save")
    save.add_argument("state", choices=("active", "blocked", "waiting", "paused"))
    save.add_argument("note")
    done = commands.add_parser("done")
    done.add_argument("--reply-to", help="current receipt if only closing earlier requests")
    for command in (save, done):
        command.add_argument("ids", nargs="+")
    args = parser.parse_args()
    try:
        if args.command == "hook":
            event = json.load(sys.stdin)
            if not isinstance(event, dict):
                raise ValueError("Invalid event")
            result = hook(event)
            if result is not None:
                print(json.dumps(result))
            return 0
        key = scope(os.environ.get("CODEX_THREAD_ID"), os.getcwd())
        with closing(connect()) as db:
            if args.command == "save":
                update(db, key, args.ids, args.state, note_path(args.note))
            elif args.command == "done":
                update(db, key, args.ids, "done", reply_to=args.reply_to)
            for ticket, state, note in requests(db, key):
                print(json.dumps(dict(id=ticket, state=state, note=note,
                                      missing=bool(note and not available(note)))))
        return 0
    except (ValueError, OSError, sqlite3.Error, RuntimeError) as error:
        if args.command == "hook":
            print(json.dumps({"systemMessage": "Antstack tracking unavailable. Check the chat and local handoff manually."}))
            return 0
        print(str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
