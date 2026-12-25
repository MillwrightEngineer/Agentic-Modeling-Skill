#!/usr/bin/env python3
"""Check every skill in this repository.

Checks: SKILL.md frontmatter (name matches the folder, description present and
within 1024 characters), size, relative links, `backticked` skill names, and that
Python scripts compile. Standard library only.

Usage: python tools/check_repo.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
SKILL_REF_RE = re.compile(r"`((?:blender|agentic|tripo-character)-[a-z0-9-]+)`")
MAX_BYTES = 20_000


def frontmatter(text):
    if not text.startswith("---\n") or "\n---" not in text[4:]:
        return None
    fields = {}
    for line in text[4:text.index("\n---", 4)].splitlines():
        match = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if match:
            fields[match.group(1)] = match.group(2).strip().strip("\"'")
    return fields


def main():
    errors = []
    skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    names = {p.name for p in skills}
    for skill in skills:
        path = skill / "SKILL.md"
        if not path.is_file():
            errors.append(f"{skill.name}: no SKILL.md")
            continue
        text = path.read_text("utf-8")
        fields = frontmatter(text)
        if fields is None:
            errors.append(f"{skill.name}: no frontmatter")
            continue
        name, description = fields.get("name", ""), fields.get("description", "")
        if name != skill.name or not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{skill.name}: name '{name}' must match the folder")
        if not description or len(description) > 1024:
            errors.append(f"{skill.name}: description missing or over 1024 characters")
        if len(text.encode("utf-8")) > MAX_BYTES:
            errors.append(f"{skill.name}: SKILL.md over {MAX_BYTES} bytes")
        for doc in [path, *skill.glob("references/*.md")]:
            body = doc.read_text("utf-8")
            for target in LINK_RE.findall(body):
                if "://" in target or target.startswith("mailto:"):
                    continue
                if not (doc.parent / target).exists():
                    errors.append(f"{doc.relative_to(ROOT)}: broken link {target}")
            for ref in SKILL_REF_RE.findall(body):
                if ref not in names:
                    errors.append(f"{doc.relative_to(ROOT)}: names missing skill {ref}")
        for script in skill.glob("scripts/*.py"):
            try:
                compile(script.read_text("utf-8"), str(script), "exec")
            except SyntaxError as err:
                errors.append(f"{script.relative_to(ROOT)}: {err}")
    for line in errors:
        print(line)
    print(f"{len(skills)} skills checked, {len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
