#!/usr/bin/env python3
"""Check whether the installed Antstack workflow matches its maintained sources."""

import argparse
import os
from pathlib import Path
import re
import sys


FILE_GROUPS = (
    ("roles", ".codex/agents"),
    ("skills", ".agents/skills"),
    ("codex-skills", ".codex/skills"),
)
SECTIONS = {
    "engineering-workflow.md": b"## Engineering workflow",
    "lead-agent.md": b"## Lead engineering agent",
}
RETIRED = (
    ".agents/skills/developer-style/SKILL.md",
    ".codex/skills/implementation-review/SKILL.md",
    ".codex/skills/visual-plan/SKILL.md",
    ".codex/skills/visual-plan-simplified/SKILL.md",
    ".codex/skills/visual-plan-3d/SKILL.md",
)


def owned_files(directory):
    if directory.name == "roles":
        return sorted(directory.glob("*.toml"))
    return sorted(
        path for path in directory.rglob("*")
        if path.is_file()
        and len(path.relative_to(directory).parts) >= 2
        and "__pycache__" not in path.relative_to(directory).parts
        and path.name != ".DS_Store"
        and path.suffix != ".pyc"
    )


def matches(source, installed, home):
    if source == installed:
        return True
    # Portable prose can name the same user configuration path with a tilde.
    # Binary files have no path substitution contract.
    if b"\x00" in source or b"\x00" in installed:
        return False
    for scope in (b"/.codex/", b"/.agents/"):
        prefix = os.fsencode(home) + scope
        installed = installed.replace(prefix, b"~" + scope)
        source = source.replace(prefix, b"~" + scope)
    return source == installed


def markdown_sections(document):
    """Find top-level sections, ignoring heading-shaped lines in fenced examples."""
    lines = document.splitlines(keepends=True)
    boundaries = []
    fence = b""
    for index, line in enumerate(lines):
        body = line.rstrip(b"\r\n")
        if fence:
            closing = body.lstrip(b" ").rstrip(b" \t")
            if closing.startswith(fence) and closing.strip(fence[:1]) == b"":
                fence = b""
            continue
        opening = re.match(rb"^ {0,3}(`{3,}|~{3,})", body)
        if opening:
            fence = opening.group(1)
        elif re.match(rb"^#{1,2}(?:\s|$)", body):
            boundaries.append((index, body))

    sections = {}
    for offset, (start, name) in enumerate(boundaries):
        end = boundaries[offset + 1][0] if offset + 1 < len(boundaries) else len(lines)
        sections.setdefault(name, []).append(b"".join(lines[start:end]).rstrip(b"\r\n"))
    return sections


def check(source_root, home):
    problems = []
    file_count = 0
    for folder, install_folder in FILE_GROUPS:
        source_dir = source_root / folder
        files = owned_files(source_dir)
        if not files:
            problems.append(f"No owned files in source group {folder}")
        for source in files:
            target = home / install_folder / source.relative_to(source_dir)
            file_count += 1
            try:
                if not matches(source.read_bytes(), target.read_bytes(), home):
                    problems.append(f"Changed installed file {target}")
            except OSError as error:
                problems.append(f"Cannot read {error.filename}: {error.strerror}")

    instructions = home / ".codex" / "AGENTS.md"
    try:
        sections = markdown_sections(instructions.read_bytes())
    except OSError as error:
        problems.append(f"Cannot read {error.filename}: {error.strerror}")
        sections = {}
    for filename, heading in SECTIONS.items():
        template = source_root / "templates" / filename
        try:
            expected = template.read_bytes().rstrip(b"\r\n")
        except OSError as error:
            problems.append(f"Cannot read {error.filename}: {error.strerror}")
            continue
        candidates = sections.get(heading, [])
        label = heading.decode("ascii")
        if len(candidates) != 1:
            problems.append(f"Expected one {label!r} in {instructions}, found {len(candidates)}")
        elif not matches(expected, candidates[0], home):
            problems.append(f"Changed section {label!r} in {instructions}")

    for retired in RETIRED:
        if os.path.lexists(home / retired):
            problems.append(f"Retired skill reappeared at {retired}")
    return file_count, problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path(__file__).resolve().parents[1],
                        help="Antstack source tree (defaults to this checkout)")
    parser.add_argument("--home", type=Path, default=Path.home(),
                        help="Home containing the installed personal workflow")
    args = parser.parse_args()
    count, problems = check(args.source.resolve(), args.home.expanduser().resolve())
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1
    print(f"Matched {count} owned files and {len(SECTIONS)} instruction sections. "
          f"Verified {len(RETIRED)} retired paths are absent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
