"""Milestone 3: translate model results into human-readable decision support.

The output works for classification, regression and optimization without
pretending all models produce a 0–100 ranking score.
"""
from __future__ import annotations

import math
import pandas as pd

REQUIRED_RECOMMENDATION_COLUMNS = [
    "record_id", "recommended_action", "priority", "score_or_measure",
    "evidence", "expected_benefit", "limitation", "requires_review",
]
VALID_PRIORITIES = {"High", "Medium", "Low", "Review"}


def choose_action(row: pd.Series):
    """STUDENT TODO: turn the model output into an appropriate suggested action.

    Return (recommended_action, priority, expected_benefit, requires_review).
    Use row['model_type'], row['model_output'], row['score_or_measure'], and
    any project-specific measures in row.

    Classification: act on the predicted class, not on confidence alone.
    Regression: choose a defensible predicted-value threshold, if suitable.
    Optimization: interpret an allocated quantity or selected route.
    Do not claim a prediction or optimization result is a certain outcome.

    Example shape only:
        if row['model_type'] == 'optimization' and row['model_output'] > 0:
            return ('Review proposed allocation', 'High', 'Supports plan review', False)
    """
    raise NotImplementedError("Write project-specific choose_action() logic.")


def generate_recommendations(model_results: pd.DataFrame, metrics: dict):
    """Merge per-record SQL evidence and generate model-specific recommendations."""
    if not isinstance(model_results, pd.DataFrame) or model_results.empty:
        raise ValueError("Run the model before generating recommendations.")
    expected = {"record_id", "model_output", "score_or_measure", "requires_review", "model_type"}
    if not expected.issubset(model_results.columns):
        raise ValueError(f"Model results must contain {sorted(expected)}")
    entity_metrics = metrics.get("entity_metrics")
    if not isinstance(entity_metrics, pd.DataFrame) or "record_id" not in entity_metrics:
        raise ValueError("entity_metrics with record_id is required.")
    source = entity_metrics.copy()
    source["record_id"] = source["record_id"].astype(str)
    outputs = model_results.copy()
    outputs["record_id"] = outputs["record_id"].astype(str)
    if outputs["record_id"].duplicated().any():
        raise ValueError("Model results cannot contain duplicate record_id values.")
    merged = outputs.merge(
        source, on="record_id", how="left", validate="one_to_one",
        suffixes=("", "_source"),
    )

    # STUDENT TODO: list 1–3 numeric/meaningful evidence columns, not the target.
    EVIDENCE_COLUMNS = []  # e.g. ["demand", "available_capacity"]
    # STUDENT TODO: state one honest limitation that applies to every output.
    GENERAL_LIMITATION = ""
    if not EVIDENCE_COLUMNS or len(EVIDENCE_COLUMNS) > 3:
        raise NotImplementedError("List 1–3 EVIDENCE_COLUMNS from entity_metrics.")
    if any(c not in source.columns for c in EVIDENCE_COLUMNS):
        raise ValueError("Every EVIDENCE_COLUMNS entry must exist in entity_metrics.")
    if not GENERAL_LIMITATION.strip():
        raise NotImplementedError("Set GENERAL_LIMITATION for these recommendations.")
    records = []
    for _, row in merged.iterrows():
        evidence = "; ".join(f"{c}={row[c]}" for c in EVIDENCE_COLUMNS)
        evidence += f"; model result={row['model_output']}"
        if bool(row["requires_review"]):
            action, priority, benefit, review = (
                "Review missing or incomplete input evidence", "Review",
                "Avoid an unsupported automated recommendation", True,
            )
        else:
            action, priority, benefit, review = choose_action(row)
        if priority not in VALID_PRIORITIES:
            raise ValueError(f"Invalid priority '{priority}'.")
        if not all(isinstance(item, str) and item.strip() for item in (action, benefit)):
            raise ValueError("Action and expected benefit must be nonempty text.")
        records.append({
            "record_id": row["record_id"],
            "recommended_action": action,
            "priority": priority,
            "score_or_measure": row["score_or_measure"],
            "evidence": evidence,
            "expected_benefit": benefit,
            "limitation": GENERAL_LIMITATION,
            "requires_review": bool(review),
            "model_type": row["model_type"],
            "model_output": row["model_output"],
        })
    return pd.DataFrame(records)


def validate_recommendations(recommendations: pd.DataFrame):
    """Check structure and basic numerical safety; not analytical correctness."""
    if not isinstance(recommendations, pd.DataFrame):
        raise TypeError("recommendations must be a pandas DataFrame.")
    checks = {
        "not_empty": not recommendations.empty,
        "required_columns": set(REQUIRED_RECOMMENDATION_COLUMNS).issubset(recommendations.columns),
    }
    if checks["required_columns"]:
        checks["unique_ids"] = not recommendations["record_id"].astype(str).duplicated().any()
        checks["valid_priorities"] = recommendations["priority"].notna().all() and recommendations["priority"].isin(VALID_PRIORITIES).all()
        checks["text_present"] = all(
            recommendations[column].fillna("").astype(str).str.strip().ne("").all()
            for column in ("recommended_action", "evidence", "expected_benefit", "limitation")
        )
        checks["numeric_model_measure"] = pd.to_numeric(
            recommendations.loc[~recommendations["requires_review"].astype(bool), "score_or_measure"],
            errors="coerce",
        ).apply(lambda x: math.isfinite(x)).all()
    return {"checks": {key: bool(value) for key, value in checks.items()},
            "validation_passed": bool(all(checks.values())),
            "note": "Students must separately justify assumptions, evidence, baseline and sensitivity in report.md."}
