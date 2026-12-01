"""Public contracts and example mechanics (NOT tests of your project decisions)."""
from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd
import pytest

from milestone_3.src.analysis import (
    load_analysis_data, calculate_metrics, validate_analysis_results,
)
from milestone_3.src.modeling import (
    student_model_config, build_predictive_comparison, build_predictive_scenario,
    build_optimization_problem, build_feasible_baseline,
    build_optimization_scenario, run_decision_model,
)
from milestone_3.src.decision_support import (
    choose_action, generate_recommendations, validate_recommendations,
)
from milestone_3.src.sql_runner import (
    load_numbered_query, run_analysis_queries, display_sql_results,
)


def test_required_interfaces_are_callable():
    assert all(callable(fn) for fn in (
        load_analysis_data, calculate_metrics, validate_analysis_results,
        student_model_config, build_predictive_comparison, build_predictive_scenario,
        build_optimization_problem, build_feasible_baseline,
        build_optimization_scenario, run_decision_model,
        choose_action, generate_recommendations, validate_recommendations,
        load_numbered_query, run_analysis_queries, display_sql_results,
    ))


def test_sql_runner_reports_unfinished_queries(tmp_path):
    path = tmp_path / "queries.sql"
    path.write_text("-- Q1. one\n-- Q2. two\n-- Q3. three\n-- Q4. four\n")
    with sqlite3.connect(":memory:") as con:
        results = run_analysis_queries(con, path)
    assert list(results) == ["Q1", "Q2", "Q3", "Q4"]
    assert all(result["status"] == "FAIL" for result in results.values())


def test_sql_queries_are_read_only(tmp_path):
    db_path = tmp_path / "test.db"
    with sqlite3.connect(db_path) as connection:
        connection.execute("CREATE TABLE items (id INTEGER)")
        connection.execute("INSERT INTO items VALUES (1)")
    path = tmp_path / "queries.sql"
    path.write_text(
        "-- Q1. safe\nSELECT id FROM items;\n"
        "-- Q2. not safe\nDELETE FROM items;\n"
        "-- Q3. safe CTE\nWITH s AS (SELECT id FROM items) SELECT * FROM s;\n"
        "-- Q4. safe\nSELECT COUNT(*) AS n FROM items;\n"
    )
    with sqlite3.connect(db_path) as connection:
        connection.execute("PRAGMA query_only = ON")
        results = run_analysis_queries(connection, path)
        assert results["Q1"]["status"] == "PASS"
        assert results["Q2"]["status"] == "FAIL"
        assert results["Q3"]["status"] == "PASS"
        assert connection.execute("SELECT COUNT(*) FROM items").fetchone()[0] == 1


def _example_metrics():
    # Synthetic data is for testing the provided machinery, NOT a student solution.
    n = 40
    frame = pd.DataFrame({
        "record_id": [str(i) for i in range(n)],
        "demand": [i * 2 + 1 for i in range(n)],
        "capacity": [(i % 4) + 1 for i in range(n)],
        "delay": [i % 9 for i in range(n)],
        "observed_class": ["high" if i >= 20 else "low" for i in range(n)],
        "observed_cost": [i * 3.5 + (i % 3) for i in range(n)],
    })
    return {"entity_metrics": frame}


def _demo_predictive_config(family: str):
    return {
        "model_type": family, "features": ["demand", "capacity", "delay"],
        "target": "observed_class" if family == "decision_tree" else "observed_cost",
        "tree_max_depth": 3,
    }


def _demo_comparison(config):
    if config["model_type"] == "decision_tree":
        return {**config, "tree_max_depth": 2}
    return {**config, "features": ["demand", "delay"]}


def _demo_scenario(frame, config):
    changed = frame.copy()
    changed["capacity"] *= 1.2
    return changed, "illustrative 20 percent change in capacity"


@pytest.mark.parametrize("family", ["decision_tree", "regression"])
def test_instructor_supplied_predictive_study_mechanics(family):
    """Synthetic comparison/scenario only; not a model for real student projects."""
    output, evaluation = run_decision_model(
        _example_metrics(), config=_demo_predictive_config(family),
        predictive_comparison_builder=_demo_comparison,
        predictive_scenario_builder=_demo_scenario,
    )
    assert len(output) == 40
    assert output["model_output"].notna().all()
    assert output["scenario_model_output"].notna().all()
    assert not output["requires_review"].any()
    assert evaluation["training_rows"] + evaluation["holdout_rows"] == 40
    assert evaluation["scenario_changed_input_values"] == 40
    assert "scenario_changed_prediction_count" in evaluation
    if family == "decision_tree":
        assert set(evaluation) >= {
            "accuracy", "comparison_accuracy", "majority_class_baseline_accuracy",
            "tree_rules", "confusion_matrix", "per_class_recall",
        }
        assert evaluation["comparison_tree_depth"] != evaluation["base_tree_depth"]
        assert len(evaluation["tree_rules"]) >= 1
    else:
        assert set(evaluation) >= {
            "mean_absolute_error", "root_mean_squared_error",
            "comparison_mae", "comparison_rmse", "mean_only_baseline_mae",
            "coefficients", "largest_errors",
        }
        assert len(evaluation["comparison_features"]) == 2
        assert len(evaluation["largest_errors"]) > 0


def test_reject_predictive_just_configure_and_run():
    """Students must implement comparison and scenario instead of only inputs."""
    with pytest.raises(NotImplementedError, match="second predictive"):
        run_decision_model(_example_metrics(), config=_demo_predictive_config("regression"))


def test_reject_predictive_fewer_than_three_features():
    config = _demo_predictive_config("regression")
    config["features"] = ["demand", "capacity"]
    with pytest.raises(ValueError, match="THREE"):
        run_decision_model(
            _example_metrics(), config=config,
            predictive_comparison_builder=_demo_comparison,
            predictive_scenario_builder=_demo_scenario,
        )


def test_reject_predictive_comparison_without_a_real_change():
    for kind in ("decision_tree", "regression"):
        config = _demo_predictive_config(kind)
        with pytest.raises(ValueError, match="comparison|Tree depth|Regression"):
            run_decision_model(
                _example_metrics(), config=config,
                predictive_comparison_builder=lambda config: dict(config),
                predictive_scenario_builder=_demo_scenario,
            )


def test_reject_predictive_scenario_that_changes_target():
    def invalid_scenario(frame, config):
        changed = frame.copy()
        changed[config["target"]] = -999
        return changed, "invalid target manipulation"

    with pytest.raises(ValueError, match="may not modify"):
        run_decision_model(
            _example_metrics(), config=_demo_predictive_config("regression"),
            predictive_comparison_builder=_demo_comparison,
            predictive_scenario_builder=invalid_scenario,
        )


def test_reject_predictive_scenario_without_changes():
    with pytest.raises(ValueError, match="change at least one"):
        run_decision_model(
            _example_metrics(), config=_demo_predictive_config("decision_tree"),
            predictive_comparison_builder=_demo_comparison,
            predictive_scenario_builder=lambda frame, config: (frame.copy(), "unchanged"),
        )


def test_prevent_target_leakage():
    with pytest.raises(ValueError, match="target"):
        run_decision_model(_example_metrics(), config={
            "model_type": "regression", "features": ["observed_cost", "demand", "capacity"],
            "target": "observed_cost",
        })


def test_analysis_validation_needs_three_measures():
    metrics = {
        "headline_metrics": {},
        "entity_metrics": pd.DataFrame({"record_id": ["a", "b"], "one": [1, 2]}),
        "grouped_comparison": pd.DataFrame({"group": ["X"]}),
        "time_analysis": pd.DataFrame({"period": ["2026"]}),
        "decision_indicator": "one", "risk_indicator": "risk",
    }
    report = validate_analysis_results(metrics)
    assert report["checks"]["three_numeric_measures"] is False
    assert report["validation_passed"] is False


def test_recommendation_contract_and_invalid_priority():
    base = pd.DataFrame({
        "record_id": ["X"], "recommended_action": ["Review"],
        "priority": ["High"], "score_or_measure": [2.0],
        "evidence": ["demand=5"], "expected_benefit": ["Inform planning"],
        "limitation": ["Historical data"], "requires_review": [False],
    })
    assert validate_recommendations(base)["validation_passed"]
    base.loc[0, "priority"] = "Critical"
    assert not validate_recommendations(base)["validation_passed"]


def test_streamlit_shell_is_provided():
    assert (Path(__file__).parents[1] / "app" / "app.py").exists()


def test_optimization_needs_two_named_constraint_families():
    from milestone_3.src.modeling import _check_constraint_families

    class _SmallProblem:
        constraints = {"supply_A": object(), "demand_B": object()}

    with pytest.raises(ValueError, match="TWO distinct"):
        _check_constraint_families(_SmallProblem(), {"optimization_constraint_families": ["supply_"]})
    assert _check_constraint_families(_SmallProblem(), {
        "optimization_constraint_families": ["supply_", "demand_"]
    }) == ["supply_", "demand_"]


def test_optimization_baseline_scenario_plumbing(monkeypatch):
    """Instructor plumbing tested on invented data; students implement their own model."""
    pulp = pytest.importorskip("pulp")
    if not pulp.PULP_CBC_CMD(msg=False).available():
        pytest.skip("CBC solver unavailable")
    import milestone_3.src.modeling as mod
    frame = pd.DataFrame({"record_id": ["A", "B"], "cost": [3, 2]})
    config = {
        "model_type": "optimization", "optimization_topic": "transportation",
        "optimization_constraint_families": ["supply_", "demand_"],
        "capacity_factor": 1.0,
    }

    def builder(frame, config):
        p = pulp.LpProblem("allocation", pulp.LpMinimize)
        x = {str(row.record_id): pulp.LpVariable("x_" + str(row.record_id), lowBound=0)
             for row in frame.itertuples()}
        p += 3 * x["A"] + 2 * x["B"]
        p += x["A"] <= 3, "supply_A"
        p += x["B"] <= 6 * config["capacity_factor"], "supply_B"
        p += x["A"] + x["B"] >= 5, "demand_total"
        return p, x

    monkeypatch.setattr(mod, "build_feasible_baseline", lambda frame, config: {"A": 3, "B": 3})
    monkeypatch.setattr(mod, "build_optimization_scenario", lambda config: (
        {**config, "capacity_factor": 2 / 3}, "lower source B capacity"
    ))
    output, evaluation = mod.run_decision_model({"entity_metrics": frame}, config=config,
                                                  optimization_builder=builder)
    assert len(output) == 2
    assert evaluation["objective_value"] == pytest.approx(10)
    assert evaluation["baseline_objective"] == pytest.approx(15)
    assert evaluation["scenario_objective"] == pytest.approx(11)
    assert evaluation["changed_decision_count"] >= 1
    assert set(output.columns) >= {"baseline_quantity", "scenario_quantity"}

    monkeypatch.setattr(mod, "build_feasible_baseline", lambda frame, config: {"A": 3, "B": 10})
    with pytest.raises(ValueError, match="Baseline is infeasible"):
        mod.run_decision_model({"entity_metrics": frame}, config=config,
                               optimization_builder=builder)
