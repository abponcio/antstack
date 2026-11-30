#!/usr/bin/env python3
"""Check optional skills against Antstack routing policy. Use --apply to install changes."""
import argparse
import fcntl
import json
import os
import sys
import tempfile
import tomllib
from pathlib import Path

MANIFEST = Path(__file__).resolve().parents[1] / "routing.json"
MANUAL_POLICY = b"policy:\n  allow_implicit_invocation: false\n"


class Conflict(Exception):
    pass


def require_local(home, path):
    if not path.parent.resolve().is_relative_to(home.resolve()):
        raise Conflict(f"Routing destination escapes the selected home: {path}")
    if path.is_symlink():
        raise Conflict(f"Refusing to follow a symbolic link at {path}")


def read_optional(home, path):
    require_local(home, path)
    try:
        return path.read_bytes()
    except FileNotFoundError:
        return None


def apply_change(home, path, expected, desired):
    """Create missing files exclusively. Update existing config by appending only."""
    require_local(home, path)
    if expected is None:
        path.parent.mkdir(parents=True, exist_ok=True)
        require_local(home, path)
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".antstack-", delete=False) as tmp:
            temporary = Path(tmp.name)
            try:
                tmp.write(desired)
                tmp.flush()
                require_local(home, path)
                os.link(temporary, path)
            finally:
                temporary.unlink(missing_ok=True)
        return

    if not desired.startswith(expected):
        raise Conflict(f"Config update must append to the existing settings: {path}")
    suffix = desired[len(expected):]
    fd = os.open(path, os.O_RDWR | os.O_APPEND | os.O_NOFOLLOW)
    with os.fdopen(fd, "r+b", buffering=0) as config:
        # Serialize cooperating applies. Other editors can still save while we hold this fd.
        fcntl.flock(fd, fcntl.LOCK_EX)
        identity = os.fstat(fd)
        if not os.path.samestat(identity, path.lstat()) or config.read() != expected:
            raise Conflict(f"File changed during routing update: {path}. Rerun the check.")
        # O_APPEND preserves concurrent writes, and an atomic editor save retains its new inode.
        require_local(home, path)
        if os.write(fd, suffix) != len(suffix):
            raise Conflict(f"Incomplete append at {path}. Inspect the config before retrying.")
        os.fsync(fd)
        config.seek(0)
        if config.read() != desired or not os.path.samestat(identity, path.lstat()):
            raise Conflict(f"Concurrent config update at {path}. Changes were preserved; rerun the check.")


def plan(home, manifest):
    """Compute all changes before performing any writes."""
    config_path = home / ".codex/config.toml"
    original = read_optional(home, config_path)
    data = tomllib.loads((original or b"").decode())
    overrides = data.get("skills", {}).get("config", [])
    pending = []
    changes = []
    for route in manifest["disabled_plugins_skills"]:
        plugin_id, skill = route["plugin_id"], route["skill"]
        if data.get("plugins", {}).get(plugin_id, {}).get("enabled") is False:
            continue
        plugin, market = plugin_id.split("@")
        cache = home / ".codex/plugins/cache" / market / plugin
        for path in sorted(cache.glob(f"*/skills/{skill}/SKILL.md")):
            if not path.is_file():
                continue
            entries = [entry for entry in overrides if entry.get("path") == str(path)]
            if entries:
                if any(entry.get("enabled") is not False for entry in entries):
                    raise Conflict(f"Existing explicit skill setting conflicts with policy: {path}")
            else:
                pending.append(path)
    if pending:
        # Preserve existing config bytes, comments, formatting and other owners' records.
        # Entries for older cache revisions remain inert after those files disappear.
        newline = b"\r\n" if original and b"\r\n" in original else b"\n"
        lines = ["", "# Antstack exact-path skill overrides"]
        for path in sorted(set(pending)):
            lines.extend(["[[skills.config]]", "path = " + json.dumps(str(path), ensure_ascii=False),
                          "enabled = false", ""])
        addition = newline.join(line.encode() for line in lines) + newline
        desired = (original or b"") + addition
        tomllib.loads(desired.decode())
        changes.append((config_path, original, desired, f"disable {len(set(pending))} cached skill paths"))
    for relative in manifest["explicit_only"]:
        skill_root = home / relative
        require_local(home, skill_root / "SKILL.md")
        if not (skill_root / "SKILL.md").is_file():
            continue
        path = skill_root / "agents/openai.yaml"
        previous = read_optional(home, path)
        if previous is None:
            changes.append((path, None, MANUAL_POLICY, "require explicit skill invocation"))
        elif previous != MANUAL_POLICY:
            raise Conflict(f"Preserve the existing agent policy at {path}. Merge and verify it separately.")
    return changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Apply the reported changes")
    parser.add_argument("--home", type=Path, default=Path.home(), help="Use a different user home")
    args = parser.parse_args()
    try:
        changes = plan(args.home.resolve(), json.loads(MANIFEST.read_text()))
        for path, previous, desired, reason in changes:
            if args.apply:
                apply_change(args.home.resolve(), path, previous, desired)
            print(f"{'Applied' if args.apply else 'Pending'}: {reason} at {path}")
        if not changes:
            print("Installed optional skills match routing policy.")
        return 1 if changes and not args.apply else 0
    except (Conflict, OSError, ValueError) as exc:
        print(f"Routing check stopped: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
