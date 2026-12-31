
import csv
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "practice-data.csv"

REQUIRED_COLUMNS = {
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version",
}

VALID_STAGES = {"received", "processing", "shipped", "complete"}
VALID_STATUSES = {"pending", "open", "closed"}


def validate_rows(rows, columns):
    """Validate delivery pipeline records."""
    errors = []

    if not REQUIRED_COLUMNS.issubset(set(columns or [])):
        errors.append("Missing required columns.")
        return errors

    if not rows:
        errors.append("Dataset is empty.")
        return errors

    run_ids = [row.get("run_id", "").strip() for row in rows]

    if not all(run_ids) or len(run_ids) != len(set(run_ids)):
        errors.append("Run IDs must be present and unique.")

    for index, row in enumerate(rows, start=1):
        try:
            duration = float(row.get("duration_seconds", ""))
            if duration < 0:
                raise ValueError
        except (ValueError, TypeError):
            errors.append(f"Invalid duration at row {index}.")

        if row.get("stage", "").strip() not in VALID_STAGES:
            errors.append(f"Invalid stage at row {index}.")

        if row.get("status", "").strip() not in VALID_STATUSES:
            errors.append(f"Invalid status at row {index}.")

    return errors


def validate_data():
    print("Starting delivery pipeline validation...\n")

    if not DATA_FILE.exists():
        print("FAIL: Practice data file not found.")
        return False

    with open(DATA_FILE, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        columns = reader.fieldnames or []
        rows = list(reader)

    errors = validate_rows(rows, columns)

    checks = {
        "Required columns": REQUIRED_COLUMNS.issubset(set(columns)),
        "Dataset is not empty": bool(rows),
        "Unique run IDs": (
            bool(rows)
            and all(row.get("run_id", "").strip() for row in rows)
            and len({
                row.get("run_id", "").strip() for row in rows
            }) == len(rows)
        ),
        "Valid durations": not any(
            "Invalid duration" in error for error in errors
        ),
        "Valid stages": not any(
            "Invalid stage" in error for error in errors
        ),
        "Valid statuses": not any(
            "Invalid status" in error for error in errors
        ),
    }

    for number, (name, passed) in enumerate(checks.items(), start=1):
        print(f"Test {number} - {name}: {'PASS' if passed else 'FAIL'}")

    for error in errors:
        print("ERROR:", error)

    success = not errors

    print(
        "\nFinal result:",
        "VALIDATION PASSED" if success else "VALIDATION FAILED",
    )
    print("Total records:", len(rows))

    return success


if __name__ == "__main__":
    validate_data()
