"""Static validator for Zoho Creator Deluge (.ds) application export."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

FORM_RE = re.compile(r"^\s*form\s+([A-Za-z_][A-Za-z0-9_]*)\s*$", re.M)
PICKLIST_STATUS_RE = re.compile(r'values\s*=\s*\{\s*"PRESENT"\s*,\s*"ABSENT"\s*\}')
PRESENT_FLAG_RE = re.compile(r'if\s*\(\s*STATUS\s*==\s*"([^"]+)"\s*,\s*1\s*,\s*0\s*\)')


def check_balanced_braces(text: str) -> bool:
    """Verify curly braces are balanced outside double-quoted strings."""
    depth = 0
    in_str = False
    escaped = False
    for ch in text:
        if escaped:
            escaped = False
            continue
        if ch == "\\" and in_str:
            escaped = True
            continue
        if ch == '"':
            in_str = not in_str
            continue
        if not in_str:
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth < 0:
                    return False
    return depth == 0


def validate_ds_file(path: Path) -> list[str]:
    """Validate Deluge export structure and rule consistency."""
    if not path.exists():
        return [f"file not found: {path}"]
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    if not check_balanced_braces(text):
        errors.append("unbalanced curly braces in Deluge script")

    forms = set(FORM_RE.findall(text))
    for required in ("Attendance", "Faculty", "Student"):
        if required not in forms:
            errors.append(f"missing expected form definition: {required}")

    if PICKLIST_STATUS_RE.search(text):
        m = PRESENT_FLAG_RE.search(text)
        if m and m.group(1) != "PRESENT":
            errors.append(
                f"Present_Flag compares STATUS == {m.group(1)!r}, expected 'PRESENT' to match picklist"
            )

    return errors


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="Validate Zoho Creator .ds export.")
    parser.add_argument(
        "--input",
        default="Student_Management_System-production.ds",
        help="Path to .ds file",
    )
    args = parser.parse_args(argv)
    path = Path(args.input)
    errors = validate_ds_file(path)
    if errors:
        print(f"VALIDATION FAILED: {len(errors)} error(s)")
        for err in errors:
            print(f"  - {err}")
        return 1
    forms = FORM_RE.findall(path.read_text(encoding="utf-8"))
    print(f"VALIDATION OK: {path.name} ({len(forms)} forms: {', '.join(forms)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
