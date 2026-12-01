"""Public Milestone 2 interface and starter-structure tests.

These tests confirm the common interfaces and required milestone structure exist.
Additional instructor tests may evaluate student behavior, schema quality, SQL
correctness, outputs, and documentation.
"""

from pathlib import Path

from milestone_2.src.data_loading import (
    load_raw_data,
    inspect_raw_data,
)
from milestone_2.src.cleaning import (
    clean_data,
    split_into_tables,
)
from milestone_2.src.database import (
    create_database,
    load_clean_data,
)
from milestone_2.src.validation import (
    validate_clean_data,
    validate_database,
)


MILESTONE_DIR = Path(__file__).resolve().parents[1]


def test_required_functions_are_callable():
    required = [
        load_raw_data,
        inspect_raw_data,
        clean_data,
        split_into_tables,
        create_database,
        load_clean_data,
        validate_clean_data,
        validate_database,
    ]

    assert all(
        callable(function)
        for function in required
    )


def test_required_student_files_exist():
    required_paths = [
        MILESTONE_DIR / "sql" / "schema.sql",
        MILESTONE_DIR / "sql" / "required_queries.sql",
        MILESTONE_DIR / "cleaning_report.md",
        MILESTONE_DIR / "relational_design.md",
        MILESTONE_DIR / "database_dictionary.md",
        MILESTONE_DIR / "validation_report.md",
    ]

    missing = [
        str(path.relative_to(MILESTONE_DIR))
        for path in required_paths
        if not path.exists()
    ]

    assert not missing, (
        "Required Milestone 2 files are missing: "
        + ", ".join(missing)
    )


def test_required_sql_has_q1_through_q12_sections():
    path = MILESTONE_DIR / "sql" / "required_queries.sql"
    text = path.read_text(encoding="utf-8")

    missing = [
        f"Q{number}."
        for number in range(1, 13)
        if f"-- Q{number}." not in text
    ]

    assert not missing, (
        "Do not remove the required Q1-Q12 headings from "
        "sql/required_queries.sql. Missing: "
        + ", ".join(missing)
    )
