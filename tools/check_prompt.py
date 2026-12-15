#!/usr/bin/env python3
"""Check instruction and capability delivery in two fresh local Codex CLI contexts."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import tomllib


ROOT = Path(__file__).resolve().parents[1]
PROJECT_SEPARATOR = "\n--- project-doc ---\n"
REQUIRED_SKILLS = ("autopilot", "ux-consistency", "acceptance-testing")
REQUIRED_ROLES = ("architect", "code_reviewer", "qa_engineer", "ui_ux_designer", "ux_developer", "uat_tester")


def normalized(text):
    return "\n".join(line.rstrip() for line in text.splitlines()).strip("\n")


def render(directory):
    result = subprocess.run(
        ["codex", "debug", "prompt-input"], cwd=directory, capture_output=True, timeout=45
    )
    if result.returncode:
        raise ValueError(f"Codex prompt inspection exited with status {result.returncode}")
    try:
        payload = json.loads(result.stdout)
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ValueError("Codex returned an unreadable prompt") from None
    if not isinstance(payload, list) or not all(isinstance(item, dict) for item in payload):
        raise ValueError("Unrecognized Codex prompt envelope")
    return payload


def messages(payload, role, prefix):
    return [
        part["text"]
        for item in payload if item.get("type") == "message" and item.get("role") == role
        for part in item.get("content", [])
        if part.get("type") == "input_text" and part.get("text", "").startswith(prefix)
    ]


def verify(payload, directory, global_rules, project_rules, rule_snippet, roles):
    headers = messages(payload, "user", "# AGENTS.md instructions")
    title = "# AGENTS.md instructions"
    if project_rules is not None:
        title += f" for {directory}"
    header = f"{title}\n\n<INSTRUCTIONS>\n"
    contexts = messages(payload, "user", "<environment_context>")
    if len(contexts) != 1 or f"<cwd>{directory}</cwd>" not in contexts[0]:
        raise ValueError("Fresh prompt has a different working directory")
    end = "\n</INSTRUCTIONS>"
    if len(headers) != 1 or not headers[0].startswith(header) or not headers[0].rstrip().endswith(end):
        raise ValueError("Missing or unrecognized AGENTS.md instruction message for this directory")
    body = headers[0].rstrip()[len(header):-len(end)]
    sections = body.split(PROJECT_SEPARATOR)
    expected_count = 1 if project_rules is None else 2
    if len(sections) != expected_count:
        raise ValueError("Unexpected number of global and project instruction sections")
    if normalized(sections[0]) != normalized(global_rules):
        raise ValueError("Delivered global instructions differ from the installed AGENTS.md")
    if project_rules is not None:
        delivered = normalized(sections[1])
        if delivered != normalized(project_rules):
            raise ValueError("Delivered project instructions differ from the effective project file")
        if rule_snippet is not None and f"\n{normalized(rule_snippet)}\n" not in f"\n{delivered}\n":
            raise ValueError("Expected project rule is absent or differs from its source")

    catalogs = messages(payload, "developer", "<skills_instructions>")
    if len(catalogs) != 1 or not catalogs[0].rstrip().endswith("</skills_instructions>"):
        raise ValueError("Missing or incomplete skill catalog")
    roots_text, marker, entries = catalogs[0].partition("### Available skills\n")
    if not marker:
        raise ValueError("Missing available skills section")
    roots = re.findall(r"^- `([^`]+)` = `([^`]+)`$", roots_text, re.MULTILINE)
    for name in REQUIRED_SKILLS:
        lines = [line for line in entries.splitlines() if line.startswith(f"- {name}:")]
        if len(lines) != 1:
            raise ValueError(f"{name} missing or ambiguous in the skill catalog")
        match = re.search(r"\(file: ([^)]+)\)$", lines[0])
        if not match:
            raise ValueError(f"Unrecognized location for {name} in the skill catalog")
        location = Path(match[1])
        if not location.is_absolute():
            alias, *relative = location.parts
            paths = [path for key, path in roots if key == alias]
            if len(paths) != 1:
                raise ValueError(f"Missing or ambiguous skill root for {name}")
            location = Path(paths[0]).joinpath(*relative)
        if location != Path.home() / ".agents/skills" / name / "SKILL.md":
            raise ValueError(f"{name} resolves to another skill source")

    descriptions = [
        tool["parameters"]["properties"]["agent_type"].get("description", "")
        for item in payload if item.get("type") == "additional_tools" and item.get("role") == "developer"
        for group in item.get("tools", []) if group.get("name") == "collaboration"
        for tool in group.get("tools", []) if tool.get("name") == "spawn_agent"
    ]
    if len(descriptions) != 1:
        raise ValueError("Missing or ambiguous native spawn_agent role catalog")
    catalog = descriptions[0]
    for name in REQUIRED_ROLES:
        header = f"{name}: {{"
        if catalog.splitlines().count(header) != 1:
            raise ValueError(f"{name} missing or ambiguous in the native role catalog")
        if f"\n{header}\n{roles[name]}\n}}\n" not in f"\n{catalog}\n":
            raise ValueError(f"{name} description differs from its source")


def read_rules(path):
    text = path.read_text(encoding="utf-8")
    if not normalized(text).strip():
        raise ValueError(f"Empty rules file: {path.name}")
    return text


def effective_project_file(project):
    override = project / "AGENTS.override.md"
    if override.is_file() and override.read_text(encoding="utf-8").strip():
        return override
    return project / "AGENTS.md"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=ROOT, help="repository root (defaults to Antstack)")
    parser.add_argument("--project-rule-file", type=Path, help="also require these lines in the project rules")
    args = parser.parse_args()
    project = args.project.expanduser().resolve()
    codex_home = Path.home() / ".codex"
    try:
        configured_home = Path(os.environ.get("CODEX_HOME", codex_home)).expanduser().resolve()
        if configured_home != codex_home.resolve():
            raise ValueError("Unset the alternate CODEX_HOME to check the installed personal workflow")
        global_rules = read_rules(codex_home / "AGENTS.md")
        project_file = effective_project_file(project)
        project_rules = read_rules(project_file)
        snippet = read_rules(args.project_rule_file.expanduser()) if args.project_rule_file else None
        roles = {}
        for name in REQUIRED_ROLES:
            profile = tomllib.loads((ROOT / "roles" / f"{name}.toml").read_text())
            if profile["name"] != name:
                raise ValueError(f"Unexpected profile name in {name}.toml")
            roles[name] = profile["description"]
        with tempfile.TemporaryDirectory(prefix="antstack-prompt-") as temporary:
            outside = Path(temporary).resolve()
            if any((parent / ".git").exists() for parent in outside.parents):
                raise ValueError("Use a TMPDIR outside Git checkouts for the projectless inspection")
            verify(render(outside), outside, global_rules, None, None, roles)
        print("Projectless CLI prompt loaded global instructions and required skills and roles.")
        verify(render(project), project, global_rules, project_rules, snippet, roles)
        print(f"Project CLI prompt loaded global instructions, {project_file.name} and required skills and roles.")
        if snippet is not None:
            print("The delivered project rule matches the supplied source.")
    except (ValueError, OSError, subprocess.TimeoutExpired, KeyError, TypeError, AttributeError) as error:
        print(f"Prompt delivery check failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
