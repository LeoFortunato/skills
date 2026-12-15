#!/usr/bin/env python3
"""Package a skill folder into a distributable .skill file (zip)."""

import argparse
import sys
import zipfile
from pathlib import Path

from quick_validate import validate_skill

EXCLUDED_NAMES = {".DS_Store"}
EXCLUDED_PARTS = {"__pycache__"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo"}


def should_exclude(path, root):
    rel = path.relative_to(root)
    if path.name in EXCLUDED_NAMES or path.suffix in EXCLUDED_SUFFIXES:
        return True
    return any(part in EXCLUDED_PARTS for part in rel.parts)


def package_skill(skill_path, output_dir=None):
    skill_path = Path(skill_path).resolve()
    if not skill_path.is_dir():
        print(f"[ERROR] Skill folder not found: {skill_path}")
        return None
    if not (skill_path / "SKILL.md").exists():
        print(f"[ERROR] SKILL.md not found in {skill_path}")
        return None

    print("Validating skill...")
    valid, message = validate_skill(skill_path)
    if not valid:
        print(f"[ERROR] Validation failed: {message}")
        return None
    print(f"[OK] {message}\n")

    output_path = Path(output_dir).resolve() if output_dir else Path.cwd()
    output_path.mkdir(parents=True, exist_ok=True)
    skill_file = output_path / f"{skill_path.name}.skill"

    try:
        with zipfile.ZipFile(skill_file, "w", zipfile.ZIP_DEFLATED) as zipf:
            for fp in sorted(skill_path.rglob("*")):
                if fp.is_file() and not should_exclude(fp, skill_path):
                    arcname = fp.relative_to(skill_path.parent)
                    zipf.write(fp, arcname)
                    print(f"  Added: {arcname}")
        print(f"\n[OK] Packaged: {skill_file}")
        return skill_file
    except Exception as e:
        print(f"[ERROR] {e}")
        return None


def main():
    parser = argparse.ArgumentParser(
        description="Validate and package an Agent Skill directory into a .skill archive."
    )
    parser.add_argument("skill_folder", help="Path to the skill directory")
    parser.add_argument("output_directory", nargs="?", help="Optional output directory (defaults to CWD)")
    args = parser.parse_args()

    result = package_skill(args.skill_folder, args.output_directory)
    sys.exit(0 if result else 1)


if __name__ == "__main__":
    main()
