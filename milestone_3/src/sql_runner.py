"""Instructor-provided analytical SQL runner; reads, never changes, the M2 database."""
from __future__ import annotations

import re
from pathlib import Path

REQUIRED_QUERIES = ("Q1", "Q2", "Q3", "Q4")
_HEADER = re.compile(r"^\s*--\s*(Q[1-4])\.\s*(.*)$", re.IGNORECASE)


def _parse_numbered_queries(sql_text: str) -> dict[str, dict]:
    """Return all four question bodies, including blanks for unfinished work."""
    queries = {name: {"description": "", "sql": ""} for name in REQUIRED_QUERIES}
    current = None
    lines = []

    def save():
        if current:
            queries[current]["sql"] = "\n".join(lines).strip()

    for line in sql_text.splitlines():
        match = _HEADER.match(line)
        if match:
            save()
            current = match.group(1).upper()
            queries[current]["description"] = match.group(2).strip()
            lines = []
        elif current and line.strip() and not line.lstrip().startswith("--"):
            lines.append(line)
    save()
    return queries


def load_numbered_query(sql_path, name: str) -> str:
    """Obtain a student's project-specific query for use by analysis.py."""
    if name not in REQUIRED_QUERIES:
        raise ValueError(f"Unknown analytical SQL query: {name}")
    query = _parse_numbered_queries(Path(sql_path).read_text(encoding="utf-8"))[name]["sql"]
    validate_read_query(query)
    return query


def validate_read_query(sql: str) -> None:
    """Require one read-only SELECT (or SELECT CTE); SQLite is also opened read-only."""
    statement = sql.strip()
    if not statement or not re.match(r"^(SELECT|WITH)\b", statement, re.IGNORECASE):
        raise ValueError("Write a SELECT query (WITH ... SELECT is also allowed).")
    if ";" in statement.rstrip(";"):
        raise ValueError("Only one SQL statement is allowed per question.")


def run_analysis_queries(connection, sql_path):
    """Execute Q1-Q4 and report unfinished or invalid SQL as failures."""
    path = Path(sql_path)
    if not path.is_file():
        raise FileNotFoundError(f"SQL file not found: {path}")
    questions = _parse_numbered_queries(path.read_text(encoding="utf-8"))
    # A caller may hand us a writable connection: protect it here as well.
    connection.execute("PRAGMA query_only = ON")
    results = {}
    for name, question in questions.items():
        sql = question["sql"]
        try:
            validate_read_query(sql)
            cursor = connection.execute(sql)
            if cursor.description is None:
                raise ValueError("Query must return result columns.")
            # A preview is enough for checking SQL logic. Avoid multi-MB JSON
            # and huge terminal output for teams using large retail datasets.
            raw_preview = cursor.fetchmany(101)
            truncated = len(raw_preview) > 100
            rows = [list(row) for row in raw_preview[:100]]
            results[name] = {
                "description": question["description"],
                "status": "PASS",
                "columns": [col[0] for col in cursor.description],
                "preview_row_count": len(rows),
                "truncated": truncated,
                "rows": rows,
            }
        except Exception as error:
            results[name] = {
                "description": question["description"],
                "status": "FAIL",
                "error": str(error),
            }
    return results


def display_sql_results(results):
    print("\nMILESTONE 3 ANALYTICAL SQL")
    for name, result in results.items():
        print(f"  {name}: {result['status']}", end="")
        if result["status"] == "FAIL":
            print(f" — {result['error']}")
        else:
            suffix = "+" if result["truncated"] else ""
            print(f" — previewed {result['preview_row_count']}{suffix} rows; columns: {result['columns']}")
            for row in result["rows"][:3]:
                print(f"    {row}")
