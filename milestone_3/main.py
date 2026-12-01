"""ISE 2530 Milestone 3 guided runner (instructor-provided; no edits needed).

Run from repository root: python milestone_3/main.py
An existing M2 database is opened READ-ONLY. Skipping a step reuses output if found.
"""
from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

import pandas as pd
from src.analysis import describe_database_schema, load_analysis_data, calculate_metrics, validate_analysis_results
from src.modeling import run_decision_model
from src.decision_support import generate_recommendations, validate_recommendations
from src.sql_runner import run_analysis_queries, display_sql_results

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR.parent / "milestone_2" / "outputs" / "project.db"
OUTPUT_DIR = BASE_DIR / "outputs"
ANALYSIS_OUTPUT_DIR = OUTPUT_DIR / "analysis"
DECISION_OUTPUT_DIR = OUTPUT_DIR / "decision"
SQL_PATH = BASE_DIR / "sql" / "analysis_queries.sql"
METRICS_JSON = ANALYSIS_OUTPUT_DIR / "analysis_summary.json"
MODEL_RESULTS_CSV = DECISION_OUTPUT_DIR / "model_results.csv"
MODEL_EVALUATION_JSON = DECISION_OUTPUT_DIR / "model_evaluation.json"
RECOMMENDATIONS_CSV = DECISION_OUTPUT_DIR / "recommendations.csv"


def ask(message):
    while True:
        answer = input(f"\n{message} [y/n]: ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please answer y or n.")


def save_json(value, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, default=str), encoding="utf-8")


def save_metrics(metrics):
    ANALYSIS_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    summary = {}
    for key, value in metrics.items():
        if isinstance(value, pd.DataFrame):
            value.to_csv(ANALYSIS_OUTPUT_DIR / f"{key}.csv", index=False)
        else:
            summary[key] = value
    save_json(summary, METRICS_JSON)


def existing_metrics():
    names = ("entity_metrics", "grouped_comparison", "time_analysis")
    paths = [ANALYSIS_OUTPUT_DIR / f"{name}.csv" for name in names]
    if not METRICS_JSON.exists() or not all(p.exists() for p in paths):
        return None
    try:
        return {
            **json.loads(METRICS_JSON.read_text(encoding="utf-8")),
            **{name: pd.read_csv(path) for name, path in zip(names, paths)},
        }
    except (ValueError, OSError, json.JSONDecodeError) as error:
        print(f"[FAIL] Cannot reuse earlier metrics: {error}")
        return None


def attempt(name, callback):
    """Keep the guided runner usable while surfacing task errors."""
    try:
        result = callback()
        print(f"[COMPLETE] {name}")
        return result
    except Exception as error:
        print(f"[FAIL] {name}: {error}")
        return None


def main():
    print("=" * 60)
    print("ISE 2530 — MILESTONE 3: SQL EVIDENCE → DECISION MODEL")
    print("=" * 60)
    print(f"M2 database: {DATABASE_PATH}")
    if not DATABASE_PATH.is_file():
        print("[ERROR] Run Milestone 2 first to create milestone_2/outputs/project.db.")
        return 1

    ANALYSIS_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    DECISION_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Opening by URI with mode=ro plus PRAGMA query_only protects M2.
    with sqlite3.connect(f"{DATABASE_PATH.resolve().as_uri()}?mode=ro", uri=True) as conn:
        conn.execute("PRAGMA query_only = ON")
        print("\nM2 database schema:")
        for table, cols in describe_database_schema(conn).items():
            print(f"  {table}: {', '.join(cols)}")

        if ask("Step 1: Run four analytical SQL queries (Q1–Q4)?"):
            def run_sql():
                results = run_analysis_queries(conn, SQL_PATH)
                display_sql_results(results)
                save_json(results, OUTPUT_DIR / "sql_results.json")
                if not all(item["status"] == "PASS" for item in results.values()):
                    raise ValueError("Complete the failed SQL questions above.")
                return results
            attempt("SQL analysis", run_sql)

        data = None
        if ask("Step 2: Load Q4 decision data from SQLite?"):
            data = attempt("Load analysis data", lambda: load_analysis_data(conn))

        metrics = None
        if ask("Step 3: Calculate three or more decision measures?"):
            if data is None:
                data = attempt("Load Q4", lambda: load_analysis_data(conn))
            if data is not None:
                metrics = attempt("Calculate measures", lambda: calculate_metrics(data))
                if metrics is not None:
                    save_metrics(metrics)
        else:
            metrics = existing_metrics()
            if metrics is not None:
                print("[INFO] Reusing saved measures.")

        if ask("Step 4: Validate decision measures?"):
            if metrics is None:
                metrics = existing_metrics()
            if metrics is not None:
                report = attempt("Validate measures", lambda: validate_analysis_results(metrics))
                if report is not None:
                    save_json(report, ANALYSIS_OUTPUT_DIR / "analysis_validation.json")
                    print("  validation_passed:", report["validation_passed"])
            else:
                print("[SKIP] First generate measures.")

        model_results = None
        if ask("Step 5: Build ONE decision model and evaluate it?"):
            if metrics is None:
                metrics = existing_metrics()
            if metrics is None:
                print("[SKIP] Model requires decision measures.")
            else:
                def run_model():
                    result, evaluation = run_decision_model(metrics)
                    result.to_csv(MODEL_RESULTS_CSV, index=False)
                    save_json(evaluation, MODEL_EVALUATION_JSON)
                    print(f"  Model: {evaluation['model_type']}; evaluation: {evaluation}")
                    return result
                model_results = attempt("Build decision model", run_model)
        elif MODEL_RESULTS_CSV.exists():
            model_results = pd.read_csv(MODEL_RESULTS_CSV)
            print("[INFO] Reusing saved model results.")

        recommendations = None
        if ask("Step 6: Convert model output into recommendations?"):
            if model_results is None and MODEL_RESULTS_CSV.exists():
                model_results = pd.read_csv(MODEL_RESULTS_CSV)
            if metrics is None:
                metrics = existing_metrics()
            if model_results is None or metrics is None:
                print("[SKIP] Generate model results and measures first.")
            else:
                recommendations = attempt(
                    "Generate recommendations",
                    lambda: generate_recommendations(model_results, metrics),
                )
                if recommendations is not None:
                    recommendations.to_csv(RECOMMENDATIONS_CSV, index=False)
        elif RECOMMENDATIONS_CSV.exists():
            recommendations = pd.read_csv(RECOMMENDATIONS_CSV)
            print("[INFO] Reusing saved recommendations.")

        if ask("Step 7: Validate recommendation structure?"):
            if recommendations is None and RECOMMENDATIONS_CSV.exists():
                recommendations = pd.read_csv(RECOMMENDATIONS_CSV)
            if recommendations is None:
                print("[SKIP] Generate recommendations first.")
            else:
                report = attempt(
                    "Validate recommendations", lambda: validate_recommendations(recommendations)
                )
                if report is not None:
                    save_json(report, DECISION_OUTPUT_DIR / "recommendation_validation.json")
                    print("  validation_passed:", report["validation_passed"])

    print("\nComplete report.md with a baseline, one changed-parameter scenario, and limitations.")
    print("Start provided app shell: streamlit run milestone_3/app/app.py")
    print(f"Outputs: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
