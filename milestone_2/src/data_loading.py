"""Milestone 2: raw-data loading and inspection.

INSTRUCTOR-PROVIDED FILE
------------------------
Students normally do NOT modify this file.

Why?
Milestone 2 is about cleaning and relational thinking, not about rebuilding
basic file-loading/profiling utilities.

The approved Milestone 1 dataset is always:

    milestone_1/dataset.xlsx
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd


LEADING_ZERO_CODE = r"0\d+"


def _restore_numeric_columns(df):
    """Turn text columns back into numbers wherever nothing is lost.

    A column stays text when any value is a digit string with a leading
    zero, such as 0103, because that column holds identifier codes.
    Otherwise, a column whose every non-missing value is a number becomes
    numeric, as a plain read_excel would have made it.
    """
    result = df.copy()

    for column in result.columns:
        values = (
            result[column]
            .dropna()
            .astype(str)
            .str.strip()
        )

        if values.str.fullmatch(LEADING_ZERO_CODE).any():
            continue

        numeric = pd.to_numeric(
            result[column],
            errors="coerce",
        )

        if numeric.notna().sum() == result[column].notna().sum():
            result[column] = numeric

    return result


def load_raw_data(path):
    """Load the approved raw Excel dataset without cleaning it.

    Parameters
    ----------
    path : str or pathlib.Path
        Path to milestone_1/dataset.xlsx.

    Returns
    -------
    pandas.DataFrame
        Raw dataset exactly as read from the workbook.

    Notes
    -----
    - This function does NOT remove missing values.
    - This function does NOT remove duplicates.
    - This function does NOT change identifiers: codes with leading
      zeros, such as 0103 or 021, stay text.
    - Date columns arrive as text; list them in DATE_COLUMNS in
      clean_data() to convert them.
    - Major cleaning belongs in clean_data().
    """

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}"
        )

    if path.suffix.lower() != ".xlsx":
        raise ValueError(
            "Milestone 2 expects the approved dataset "
            "to be named dataset.xlsx."
        )

    try:
        # Read every cell as text first. Type guessing would turn the
        # codes 021 and 21 into the same number, merging two identifiers.
        df = pd.read_excel(
            path,
            engine="openpyxl",
            dtype=str,
        )
    except Exception as error:
        raise RuntimeError(
            f"Unable to read Excel dataset: {path}"
        ) from error

    df = _restore_numeric_columns(df)

    if df.empty:
        raise ValueError(
            "The approved dataset contains zero rows."
        )

    return df


def inspect_raw_data(df):
    """Summarize important raw-data characteristics.

    Returns
    -------
    dict
        Contains:
        - row_count
        - column_count
        - columns
        - dtypes
        - missing_by_column
        - duplicate_rows

    Students do not need to implement this profiling infrastructure.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError(
            "df must be a pandas DataFrame."
        )

    return {
        "row_count":
            int(len(df)),

        "column_count":
            int(len(df.columns)),

        "columns":
            [str(column) for column in df.columns],

        "dtypes": {
            str(column): str(dtype)
            for column, dtype
            in df.dtypes.items()
        },

        "missing_by_column": {
            str(column): int(count)
            for column, count
            in df.isna().sum().items()
        },

        "duplicate_rows":
            int(df.duplicated().sum()),
    }
