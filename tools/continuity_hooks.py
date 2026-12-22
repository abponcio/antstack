#!/usr/bin/env python3
"""Check, append or remove just the three Antstack command hooks. Trust stays with Codex."""

import argparse
import json
import os
from pathlib import Path
import shlex
import shutil
import sys
import tempfile


def entries(home, python):
    script = home / ".agents/skills/session-handover/continuity.py"
    handler = dict(type="command", command=shlex.join([str(python), "-I", "-B", str(script), "hook"]),
                   timeout=4, statusMessage="Check Antstack requests")
    context = dict(handler, additionalContextLimit=400)
    return {"UserPromptSubmit": {"hooks": [context]},
            "Stop": {"hooks": [handler]},
            "SessionStart": {"matcher": "^(resume|compact)$", "hooks": [context]}}


def configure(home, python, action):
    path = home / ".codex/hooks.json"
    if path.is_symlink() or not path.parent.resolve().is_relative_to(home):
        raise ValueError("Review the hooks symlink manually")
    original = path.read_bytes() if path.exists() else None
    document = json.loads(original) if original is not None else {}
    hooks = document.setdefault("hooks", {})
    changed = False
    for name, expected in entries(home, python).items():
        groups = hooks.setdefault(name, [])
        found = [i for i, group in enumerate(groups)
                 if any("session-handover/continuity.py" in h.get("command", "")
                        for h in group["hooks"])]
        if found and (len(found) != 1 or groups[found[0]] != expected):
            raise ValueError(f"Review conflicting Antstack hook for {name}")
        if action == "remove":
            if found:
                if found[0] != len(groups) - 1:
                    raise ValueError("Removing this hook would renumber another hook")
                groups.pop()
                if not groups:
                    del hooks[name]
                changed = True
        elif not found:
            if action == "check":
                raise ValueError(f"Missing Antstack hook for {name}")
            groups.append(expected)
            changed = True
    if not changed:
        return
    if action == "apply":
        script = Path("skills/session-handover/continuity.py")
        if (home / ".agents" / script).resolve() != home / ".agents" / script:
            raise ValueError("Review the helper symlink manually")
        if (home / ".agents" / script).read_bytes() != (Path(__file__).resolve().parents[1] / script).read_bytes():
            raise ValueError("Install the reviewed helper first")
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
        tmp = Path(out.name)
        out.write((json.dumps(document, indent=2) + "\n").encode())
    try:
        if (path.read_bytes() if path.exists() else None) != original:
            raise ValueError("Hooks changed during installation")
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home", type=Path, default=Path.home())
    parser.add_argument("--python", type=Path, default=Path(shutil.which("python3") or sys.executable))
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--apply", action="store_true")
    actions.add_argument("--remove", action="store_true")
    args = parser.parse_args()
    try:
        configure(args.home.expanduser().resolve(), args.python.absolute(),
                  "apply" if args.apply else "remove" if args.remove else "check")
    except (ValueError, OSError, KeyError, TypeError, AttributeError) as error:
        sys.exit(f"Hook configuration check failed: {error}")
    print("Antstack hook configuration OK. Check native trust separately in /hooks.")
