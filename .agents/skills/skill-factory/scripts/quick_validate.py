#!/usr/bin/env python3
"""Quick validation for Agent Skills - frontmatter, naming, structure."""

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Missing dependency: pyyaml (pip install pyyaml)")
    sys.exit(2)

ALLOWED_PROPERTIES = {'name', 'description', 'license', 'compatibility', 'allowed-tools', 'metadata'}


def validate_skill(skill_path):
    skill_path = Path(skill_path)
    skill_md = skill_path / 'SKILL.md'
    if not skill_md.exists():
        return False, "SKILL.md not found"

    content = skill_md.read_text(encoding='utf-8')
    if not content.startswith('---'):
        return False, "No YAML frontmatter found"

    match = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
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
        return False, f"Unexpected key(s): {', '.join(sorted(unexpected))}. Allowed: {', '.join(sorted(ALLOWED_PROPERTIES))}"

    if 'name' not in frontmatter:
        return False, "Missing 'name' in frontmatter"
    if 'description' not in frontmatter:
        return False, "Missing 'description' in frontmatter"

    name = frontmatter.get('name', '')
    if not isinstance(name, str) or not name.strip():
        return False, "Name must be a non-empty string"
    name = name.strip()
    if not re.match(r'^[a-z0-9-]+$', name):
        return False, f"Name '{name}' must be hyphen-case (lowercase, digits, hyphens)"
    if name.startswith('-') or name.endswith('-') or '--' in name:
        return False, f"Name '{name}' cannot start/end with hyphen or contain '--'"
    if len(name) > 64:
        return False, f"Name too long ({len(name)}). Max 64."
    if name != skill_path.name:
        return False, f"Name '{name}' must match directory name '{skill_path.name}'"

    desc = frontmatter.get('description', '')
    if not isinstance(desc, str) or not desc.strip():
        return False, "Description must be a non-empty string"
    desc = desc.strip()
    if '<' in desc or '>' in desc:
        return False, "Description cannot contain < or >"
    if len(desc) > 1024:
        return False, f"Description too long ({len(desc)}). Max 1024."

    lines = content.splitlines()
    if len(lines) > 500:
        return False, f"SKILL.md has {len(lines)} lines. Keep under 500; move detail to references/."

    return True, "Skill is valid!"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python quick_validate.py <skill_directory>")
        sys.exit(1)
    valid, message = validate_skill(sys.argv[1])
    print(message)
    sys.exit(0 if valid else 1)
