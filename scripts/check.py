"""Check every template in templates/: the files Managed Deep Agents needs, playbook shape,
shared files kept identical, and README listings.

Usage: python3 scripts/check.py. Exits 1 on any problem.
"""

from __future__ import annotations

import re
import sys
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"
REQUIRED = ["agent.py", "instructions.md", "pyproject.toml", "README.md", "AGENTS.md", ".env.example",
            "memory.py", "identity.py", "channels/slack.py", "tools/schedules.py", "tools/mcp.py",
            "skills/playbooks/SKILL.md"]
SHARED = ["memory.py", "identity.py", "sandbox/__init__.py", "tools/__init__.py", "tools/mcp.py",
          "tools/schedules.py", "skills/playbooks/SKILL.md"]
FIELDS = ["**Needs:**", "**Default schedule:**", "**Never:**", "**Preferences:**", "**State:**"]
SECTIONS = ["## Each run", "## What it sends", "## Learns"]
CRON_PART = re.compile(r"^[\d*/,\-]+$")


def front_matter(text: str) -> dict[str, str]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    out = {}
    for line in (m.group(1).splitlines() if m else []):
        key, _, value = line.partition(":")
        out[key.strip()] = value.strip().strip('"')
    return out


def check_playbook(path: Path) -> list[str]:
    text = path.read_text()
    meta = front_matter(text)
    problems = []
    if meta.get("name") != path.parent.name:
        problems.append(f"name '{meta.get('name')}' must match its folder")
    if not meta.get("description", "").startswith("Playbook:"):
        problems.append("description must start with 'Playbook:'")
    if "Follow the playbooks skill" not in text:
        problems.append("missing the line that hands scheduling to the playbooks skill")
    problems += [f"missing {f}" for f in FIELDS if f not in text]
    problems += [f"missing {s}" for s in SECTIONS if s not in text]
    cron = re.search(r"\*\*Default schedule:\*\* `([^`]+)`", text)
    if cron and (len(cron.group(1).split()) != 5 or not all(CRON_PART.match(p) for p in cron.group(1).split())):
        problems.append(f"default schedule '{cron.group(1)}' is not a five-part cron")
    return problems


def main() -> int:
    problems: list[str] = []
    root_readme = (ROOT / "README.md").read_text()
    templates = sorted(d for d in TEMPLATES.iterdir() if d.is_dir())
    playbooks = 0
    for t in templates:
        for src in t.rglob("*.py"):
            if not any(part.startswith(".") for part in src.relative_to(t).parts):
                ast.parse(src.read_text(), filename=str(src))
        say = lambda msg: problems.append(f"{t.name}: {msg}")
        say_missing = [say(f"missing {f}") for f in REQUIRED if not (t / f).exists()]
        if f'name="{t.name}"' not in (t / "agent.py").read_text():
            say(f'agent.py must set name="{t.name}"')
        if f"templates/{t.name}" not in root_readme:
            say("not listed in README.md")
        for f in SHARED:
            if (t / f).exists() and (t / f).read_text() != (templates[0] / f).read_text():
                say(f"{f} differs from {templates[0].name}; shared files must stay identical")
        instructions = (t / "instructions.md").read_text()
        for skill in sorted((t / "skills").glob("*/SKILL.md")):
            name = skill.parent.name
            if name == "playbooks":
                continue
            playbooks += 1
            problems += [f"{t.name}/{name}: {p}" for p in check_playbook(skill)]
            if f"(skills/{name}/SKILL.md)" not in (t / "README.md").read_text():
                say(f"README.md doesn't list the {name} playbook")
            if f"({name})" not in instructions:
                say(f"instructions.md doesn't name the {name} playbook")
    print("\n".join(problems))
    print(f"checked {len(templates)} templates, {playbooks} playbooks, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
