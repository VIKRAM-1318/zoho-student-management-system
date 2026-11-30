"""Unit tests for Zoho Creator Deluge static validator."""

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import validate_deluge


def test_production_ds_passes_validation() -> None:
    ds_path = REPO_ROOT / "Student_Management_System-production.ds"
    assert validate_deluge.validate_ds_file(ds_path) == []
    assert validate_deluge.main(["--input", str(ds_path)]) == 0


def test_detects_unbalanced_braces_and_missing_form(tmp_path: Path) -> None:
    bad = tmp_path / "bad.ds"
    bad.write_text('application "X" {\n  form Student {\n}\n', encoding="utf-8")
    errors = validate_deluge.validate_ds_file(bad)
    assert "unbalanced curly braces in Deluge script" in errors
    assert "missing expected form definition: Attendance" in errors


def test_detects_status_case_mismatch(tmp_path: Path) -> None:
    bad = tmp_path / "mismatch.ds"
    bad.write_text(
        'form Attendance {\nvalues = {"PRESENT","ABSENT"}\n'
        'value = if(STATUS == "Present",1,0)\n}\n'
        'form Faculty {}\nform Student {}\n',
        encoding="utf-8",
    )
    errors = validate_deluge.validate_ds_file(bad)
    assert any("expected 'PRESENT'" in e for e in errors)
