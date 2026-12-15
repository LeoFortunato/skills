#!/usr/bin/env python3
"""Quick validation for Agent Skills - frontmatter, naming, budgets, and TODOs."""

import argparse
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Missing dependency: pyyaml (run with `uv run --with pyyaml ...` or install pyyaml)")
    sys.exit(2)

ALLOWED_PROPERTIES = {
    "name",
    "description",
    "license",
    "compatibility",
    "allowed-tools",
    "metadata",
    "disable-slash-command",
}
MAX_NAME_LENGTH = 64
MAX_DESCRIPTION_LENGTH = 1024
MAX_COMPATIBILITY_LENGTH = 500
MAX_LINES = 500
MAX_BODY_BYTES = 24_000


def has_unfinished_todo(body):
    """Return True if the Markdown body has an unfinished [TODO:...] outside code fences."""
    fence_marker = None
    fence_length = 0
    for line in body.splitlines():
        fence = re.match(r"^[ \t]*(?:(?:[-+*]|\d+[.)])[ \t]+)?(`{3,}|~{3,})(.*)$", line)
        if fence:
            marker = fence.group(1)
            if fence_marker is None:
                fence_marker = marker[0]
                fence_length = len(marker)
            elif (
                marker[0] == fence_marker
                and len(marker) >= fence_length
                and not fence.group(2).strip()
            ):
                fence_marker = None
                fence_length = 0
            continue

        if fence_marker is None and re.fullmatch(r"[ ]{0,3}(?:#+[ \t]+)?\[TODO:[^\n]*\][ \t]*", line):
            return True
    return False


def validate_skill(skill_path):
    skill_path = Path(skill_path)
    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        return False, "SKILL.md not found"

    content = skill_md.read_text(encoding="utf-8")
    if not content.startswith("---"):
        return False, "No YAML frontmatter found"

    match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return False, "Invalid frontmatter format"

    try:
        frontmatter = yaml.safe_load(match.group(1))
        if not isinstance(frontmatter, dict):
            return False, "Frontmatter must be a YAML dictionary"
    except yaml.YAMLError as e:
        return False, f"Invalid YAML: {e}"

    unexpected = set(frontmatter.keys()) - ALLOWED_PROPERTIES
    if unexpected:
        return (
            False,
            f"Unexpected key(s): {', '.join(sorted(unexpected))}. "
            f"Allowed: {', '.join(sorted(ALLOWED_PROPERTIES))}",
        )

    if "name" not in frontmatter:
        return False, "Missing 'name' in frontmatter"
    if "description" not in frontmatter:
        return False, "Missing 'description' in frontmatter"

    name = frontmatter.get("name", "")
    if not isinstance(name, str) or not name.strip():
        return False, "Name must be a non-empty string"
    name = name.strip()
    if not re.match(r"^[a-z0-9-]+$", name):
        return False, f"Name '{name}' must be hyphen-case (lowercase, digits, hyphens)"
    if name.startswith("-") or name.endswith("-") or "--" in name:
        return False, f"Name '{name}' cannot start/end with hyphen or contain '--'"
    if len(name) > MAX_NAME_LENGTH:
        return False, f"Name too long ({len(name)}). Max {MAX_NAME_LENGTH}."
    if name != skill_path.name:
        return False, f"Name '{name}' must match directory name '{skill_path.name}'"

    desc = frontmatter.get("description", "")
    if not isinstance(desc, str) or not desc.strip():
        return False, "Description must be a non-empty string"
    desc = desc.strip()
    if desc.startswith("TODO:") or desc.startswith("[TODO:"):
        return False, "Description contains an unfinished TODO placeholder"
    if "<" in desc or ">" in desc:
        return False, "Description cannot contain < or >"
    if len(desc) > MAX_DESCRIPTION_LENGTH:
        return False, f"Description too long ({len(desc)}). Max {MAX_DESCRIPTION_LENGTH}."

    if "compatibility" in frontmatter:
        compat = frontmatter["compatibility"]
        if not isinstance(compat, str) or len(compat.strip()) > MAX_COMPATIBILITY_LENGTH:
            return (
                False,
                f"Compatibility must be a string <= {MAX_COMPATIBILITY_LENGTH} chars",
            )

    if "disable-slash-command" in frontmatter:
        if not isinstance(frontmatter["disable-slash-command"], bool):
            return False, "disable-slash-command must be a boolean (true/false)"

    lines = content.splitlines()
    if len(lines) > MAX_LINES:
        return False, f"SKILL.md has {len(lines)} lines. Keep under {MAX_LINES}; move detail to references/."

    body = content[match.end() :]
    body_bytes = len(body.encode("utf-8"))
    if body_bytes > MAX_BODY_BYTES:
        return (
            False,
            f"SKILL.md body is {body_bytes} bytes. Keep under {MAX_BODY_BYTES} bytes (24 KB) to avoid preloaded truncation.",
        )

    if has_unfinished_todo(body):
        return False, "SKILL.md body contains an unfinished [TODO:...] placeholder"

    return True, "Skill is valid!"


def main():
    parser = argparse.ArgumentParser(
        description="Validate an Agent Skill directory against OpenAI, Google Antigravity, and Agent Skills spec rules."
    )
    parser.add_argument("skill_directory", help="Path to the skill directory containing SKILL.md")
    args = parser.parse_args()

    valid, message = validate_skill(args.skill_directory)
    print(message)
    sys.exit(0 if valid else 1)


if __name__ == "__main__":
    main()
