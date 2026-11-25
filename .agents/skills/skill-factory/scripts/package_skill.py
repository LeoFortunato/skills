#!/usr/bin/env python3
"""Package a skill folder into a distributable .skill file (zip)."""

import sys
import zipfile
from pathlib import Path

from quick_validate import validate_skill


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
        with zipfile.ZipFile(skill_file, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for fp in skill_path.rglob('*'):
                if fp.is_file():
                    arcname = fp.relative_to(skill_path.parent)
                    zipf.write(fp, arcname)
                    print(f"  Added: {arcname}")
        print(f"\n[OK] Packaged: {skill_file}")
        return skill_file
    except Exception as e:
        print(f"[ERROR] {e}")
        return None


def main():
    if len(sys.argv) < 2:
        print("Usage: python package_skill.py <path/to/skill-folder> [output-directory]")
        sys.exit(1)
    result = package_skill(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    sys.exit(0 if result else 1)


if __name__ == "__main__":
    main()
