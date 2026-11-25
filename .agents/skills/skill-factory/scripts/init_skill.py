#!/usr/bin/env python3
"""
Skill Factory Initializer - Creates a new skill from template.

Usage:
    init_skill.py <skill-name> --path <path> [--resources scripts,references,assets] [--examples] [--interface key=value]

Examples:
    init_skill.py my-new-skill --path skills/public
    init_skill.py my-new-skill --path skills/public --resources scripts,references
    init_skill.py my-api-helper --path skills/private --resources scripts --examples
"""

import argparse
import re
import sys
from pathlib import Path

try:
    from generate_openai_yaml import write_openai_yaml
    HAS_OPENAI_YAML = True
except ImportError:
    HAS_OPENAI_YAML = False

MAX_SKILL_NAME_LENGTH = 64
ALLOWED_RESOURCES = {"scripts", "references", "assets"}

SKILL_TEMPLATE = """---
name: {skill_name}
description: "TODO: What the skill does AND when to trigger it. Include numbered trigger conditions."
---

# {skill_title}

## Overview

[TODO: 1-2 sentences explaining what this skill enables]

## Structuring This Skill

[TODO: Pick workflow-based (sequential steps), task-based (operations),
reference/guidelines (standards) or capabilities-based (features). Delete this section when done.]

## [TODO: First main section]

[TODO: Core workflow, decision trees, gotchas. Keep under 500 lines.
Move detail to references/ and link it with when-to-read guidance.]

## Resources (optional)

Create only the resource directories this skill actually needs.

### scripts/
Executable code run directly (automation, conversions, API calls).
Note: scripts may execute without loading into context, but can still be
read by the agent for patching or environment adjustments.

### references/
Docs loaded on demand (schemas, API docs, long guides).

### assets/
Files used in output, never loaded into context (templates, images, fonts).
"""

EXAMPLE_SCRIPT = '''#!/usr/bin/env python3
"""Example helper script for {skill_name}. Replace or delete."""

def main():
    print("This is an example script for {skill_name}")

if __name__ == "__main__":
    main()
'''

EXAMPLE_REFERENCE = """# Reference Documentation for {skill_title}

Replace with actual reference content or delete if not needed.

Ideal for: API docs, schemas, detailed workflows, content too long
for SKILL.md or needed only for specific cases.
"""

EXAMPLE_ASSET = """# Example Asset File
Replace with actual asset files (templates, images, fonts) or delete.
Assets are used in output, never loaded into context.
"""


def normalize_skill_name(skill_name):
    normalized = skill_name.strip().lower()
    normalized = re.sub(r"[^a-z0-9]+", "-", normalized)
    normalized = normalized.strip("-")
    normalized = re.sub(r"-{2,}", "-", normalized)
    return normalized


def title_case_skill_name(skill_name):
    return " ".join(word.capitalize() for word in skill_name.split("-"))


def parse_resources(raw_resources):
    if not raw_resources:
        return []
    resources = [i.strip() for i in raw_resources.split(",") if i.strip()]
    invalid = sorted({i for i in resources if i not in ALLOWED_RESOURCES})
    if invalid:
        print(f"[ERROR] Unknown resource(s): {', '.join(invalid)}")
        sys.exit(1)
    seen, out = set(), []
    for r in resources:
        if r not in seen:
            out.append(r)
            seen.add(r)
    return out


def create_resource_dirs(skill_dir, skill_name, skill_title, resources, include_examples):
    for resource in resources:
        d = skill_dir / resource
        d.mkdir(exist_ok=True)
        if include_examples:
            if resource == "scripts":
                p = d / "example.py"
                p.write_text(EXAMPLE_SCRIPT.format(skill_name=skill_name))
                p.chmod(0o755)
            elif resource == "references":
                (d / "api_reference.md").write_text(EXAMPLE_REFERENCE.format(skill_title=skill_title))
            elif resource == "assets":
                (d / "example_asset.txt").write_text(EXAMPLE_ASSET)
        print(f"[OK] Created {resource}/")


def init_skill(skill_name, path, resources, include_examples, interface_overrides):
    skill_dir = Path(path).resolve() / skill_name
    if skill_dir.exists():
        print(f"[ERROR] Skill directory already exists: {skill_dir}")
        return None
    try:
        skill_dir.mkdir(parents=True, exist_ok=False)
    except Exception as e:
        print(f"[ERROR] {e}")
        return None

    title = title_case_skill_name(skill_name)
    (skill_dir / "SKILL.md").write_text(SKILL_TEMPLATE.format(skill_name=skill_name, skill_title=title))
    print("[OK] Created SKILL.md")

    if interface_overrides:
        if not HAS_OPENAI_YAML:
            print("[ERROR] generate_openai_yaml.py not found; skipping agents/openai.yaml")
        else:
            if not write_openai_yaml(skill_dir, skill_name, interface_overrides):
                return None

    if resources:
        create_resource_dirs(skill_dir, skill_name, title, resources, include_examples)

    print(f"\n[OK] Skill '{skill_name}' at {skill_dir}")
    print("Next: edit SKILL.md TODOs, delete unneeded placeholders, run quick_validate.py")
    return skill_dir


def main():
    parser = argparse.ArgumentParser(description="Create a new skill directory.")
    parser.add_argument("skill_name", help="Skill name (normalized to hyphen-case)")
    parser.add_argument("--path", required=True, help="Output directory")
    parser.add_argument("--resources", default="", help="Comma list: scripts,references,assets")
    parser.add_argument("--examples", action="store_true", help="Create example files")
    parser.add_argument("--interface", action="append", default=[],
                        help="UI metadata key=value (creates agents/openai.yaml). Repeatable.")
    args = parser.parse_args()

    skill_name = normalize_skill_name(args.skill_name)
    if not skill_name or len(skill_name) > MAX_SKILL_NAME_LENGTH:
        print("[ERROR] Invalid skill name.")
        sys.exit(1)
    if skill_name != args.skill_name:
        print(f"Note: normalized '{args.skill_name}' -> '{skill_name}'.")

    resources = parse_resources(args.resources)
    if args.examples and not resources:
        print("[ERROR] --examples requires --resources.")
        sys.exit(1)

    result = init_skill(skill_name, args.path, resources, args.examples, args.interface)
    sys.exit(0 if result else 1)


if __name__ == "__main__":
    main()
