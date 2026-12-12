"""Schema tests for insurance_us.csv (data committed in this repository)."""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "insurance_us.csv"
EXPECTED_COLUMNS = ["Gender", "Age", "Salary", "Family members", "Insurance benefits"]


def load_rows():
    with DATA.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        return reader.fieldnames, list(reader)


def test_insurance_file_exists_and_has_expected_schema():
    assert DATA.is_file()
    fieldnames, rows = load_rows()
    assert fieldnames == EXPECTED_COLUMNS
    assert len(rows) > 0


def test_numeric_columns_are_parseable_and_plausible():
    _, rows = load_rows()
    for row in rows:
        assert 0 < float(row["Age"]) < 120
        assert float(row["Salary"]) >= 0
        assert float(row["Family members"]) >= 0
        assert float(row["Insurance benefits"]) >= 0  # benefit count, not a binary flag
