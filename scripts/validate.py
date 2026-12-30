import csv
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "practice-data.csv"

REQUIRED_COLUMNS = {
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version"
}


def validate_data():
    print("Starting delivery pipeline validation...\n")

    if not DATA_FILE.exists():
        print("FAIL: Practice data file not found.")
        return False

    with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        # Test 1: Required columns
        columns_ok = REQUIRED_COLUMNS.issubset(set(reader.fieldnames or []))
        print(f"Test 1 - Required columns: {'PASS' if columns_ok else 'FAIL'}")

        if not columns_ok:
            return False

        rows = list(reader)

    # Test 2: Data is not empty
    data_ok = len(rows) > 0
    print(f"Test 2 - Dataset is not empty: {'PASS' if data_ok else 'FAIL'}")

    # Test 3: Run IDs are unique and present
    run_ids = [row["run_id"].strip() for row in rows]
    unique_ok = all(run_ids) and len(run_ids) == len(set(run_ids))
    print(f"Test 3 - Unique run IDs: {'PASS' if unique_ok else 'FAIL'}")

    # Test 4: Duration values are valid
    duration_ok = True

    for row in rows:
        try:
            duration = float(row["duration_seconds"])
            if duration < 0:
                duration_ok = False
        except (ValueError, TypeError):
            duration_ok = False

    print(f"Test 4 - Valid durations: {'PASS' if duration_ok else 'FAIL'}")

    success = columns_ok and data_ok and unique_ok and duration_ok

    print("\nFinal result:", "VALIDATION PASSED" if success else "VALIDATION FAILED")
    print("Total records:", len(rows))

    return success


if __name__ == "__main__":
    validate_data()
