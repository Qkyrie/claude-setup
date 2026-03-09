#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["python-frontmatter"]
# ///
"""List all installed Claude Code skills (global + project-local)."""

import json
import os
import subprocess
import sys
from pathlib import Path

import frontmatter


def find_skills(skills_dir: Path, source: str) -> list[dict]:
    skills = []
    if not skills_dir.is_dir():
        return skills
    for skill_file in skills_dir.rglob("SKILL.md"):
        try:
            post = frontmatter.load(skill_file)
        except Exception as e:
            print(f"Warning: failed to parse {skill_file}: {e}", file=sys.stderr)
            continue
        meta = dict(post.metadata)
        if "name" not in meta:
            continue
        meta["path"] = str(skill_file)
        meta["source"] = source
        skills.append(meta)
    return skills


def git_root() -> Path | None:
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True, text=True, check=True,
        )
        return Path(result.stdout.strip())
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def main():
    # Global skills directory
    if len(sys.argv) > 1:
        global_dir = Path(sys.argv[1])
    elif "CLAUDE_SKILLS_DIR" in os.environ:
        global_dir = Path(os.environ["CLAUDE_SKILLS_DIR"])
    else:
        global_dir = Path.home() / ".claude" / "skills"

    skills = find_skills(global_dir, "global")

    # Project-local skills directory
    root = git_root()
    if root:
        project_dir = root / ".claude" / "skills"
        if project_dir.is_dir() and project_dir.resolve() != global_dir.resolve():
            skills.extend(find_skills(project_dir, "project"))

    skills.sort(key=lambda s: (s["source"], s["name"]))
    print(json.dumps(skills, indent=2))


if __name__ == "__main__":
    main()
