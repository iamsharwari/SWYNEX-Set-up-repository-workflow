
import pytest

from scripts.validate import REQUIRED_COLUMNS, validate_rows


VALID_ROW = {
    "run_id": "RUN-0001",
    "stage": "processing",
    "status": "pending",
    "duration_seconds": "41",
    "version": "Version 1",
}


def test_valid_dataset():
    rows = [VALID_ROW.copy()]

    errors = validate_rows(rows, REQUIRED_COLUMNS)

    assert errors == []


def test_missing_required_column():
    columns = REQUIRED_COLUMNS - {"run_id"}

    errors = validate_rows([VALID_ROW.copy()], columns)

    assert "Missing required columns." in errors


def test_empty_dataset():
    errors = validate_rows([], REQUIRED_COLUMNS)

    assert "Dataset is empty." in errors


def test_duplicate_run_ids():
    rows = [
        VALID_ROW.copy(),
        VALID_ROW.copy(),
    ]

    errors = validate_rows(rows, REQUIRED_COLUMNS)

    assert "Run IDs must be present and unique." in errors


@pytest.mark.parametrize("duration", ["-5", "invalid", ""])
def test_invalid_duration(duration):
    row = VALID_ROW.copy()
    row["duration_seconds"] = duration

    errors = validate_rows([row], REQUIRED_COLUMNS)

    assert any("Invalid duration" in error for error in errors)


def test_invalid_stage():
    row = VALID_ROW.copy()
    row["stage"] = "unknown"

    errors = validate_rows([row], REQUIRED_COLUMNS)

    assert any("Invalid stage" in error for error in errors)


def test_invalid_status():
    row = VALID_ROW.copy()
    row["status"] = "unknown"

    errors = validate_rows([row], REQUIRED_COLUMNS)

    assert any("Invalid status" in error for error in errors)
