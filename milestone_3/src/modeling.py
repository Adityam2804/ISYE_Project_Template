"""Milestone 3 — choose ONE decision model. Students edit marked TODOs only.

Choose one model suited to your Milestone 1 recurring decision:
- decision_tree: classification of a known historical label
- regression: prediction of a quantitative historical target
- optimization: LP/MILP for allocation, transportation, logistics, supply chain

The instructor supplies training/evaluation and solver execution plumbing.
Students design features, two model candidates, a meaningful what-if scenario,
or build their own LP formulation, feasible baseline and sensitivity scenario.
"""
from __future__ import annotations

import pandas as pd


def student_model_config() -> dict:
    """STUDENT TODO: configure only ONE model family.

    For a tree or regression:
      FEATURES = at least THREE numeric, interpretable M2-derived measures known
      at the time a recommendation would be made (NEVER include the target).
      TARGET = a genuinely OBSERVED historical class or numeric outcome.
      No arbitrary label made solely from the features, no future-data leakage.
      Explain missing-row handling and data suitability in report.md.
      The comparison experiment and scenario are separate student-coded tasks.

    For an optimization:
      TOPIC explains the operational problem; LP/MILP variables, objectives,
      and constraints are written in build_optimization_problem() below.
    """
    MODEL_TYPE = ""  # "decision_tree", "regression", or "optimization"
    FEATURE_COLUMNS = []  # >=3 distinct numeric measures available at decision time
    TARGET_COLUMN = ""  # observed class or numerical outcome, when applicable
    TREE_MAX_DEPTH = 3  # simple, explainable; tree only
    OPTIMIZATION_TOPIC = ""  # "resource_allocation", "transportation", "logistics", "supply_chain"
    # OPTIMIZATION TEAMS: choose two or more named, distinct constraint families.
    # For example, ["supply_", "demand_"] requires constraints named
    # supply_warehouseA, demand_customerB, etc. Variable bounds do not count.
    OPTIMIZATION_CONSTRAINT_FAMILIES = []
    # OPTIMIZATION TEAMS: add clearly named scenario-sensitive parameters here,
    # e.g. {"capacity_factor": 1.0}. Derive your actual input data from M2.
    OPTIMIZATION_PARAMETERS = {}
    return {
        "model_type": MODEL_TYPE,
        "features": FEATURE_COLUMNS,
        "target": TARGET_COLUMN,
        "tree_max_depth": TREE_MAX_DEPTH,
        "optimization_topic": OPTIMIZATION_TOPIC,
        "optimization_constraint_families": OPTIMIZATION_CONSTRAINT_FAMILIES,
        **OPTIMIZATION_PARAMETERS,
    }


def build_predictive_comparison(config: dict) -> dict:
    """STUDENT TODO (TREE OR REGRESSION): design a SECOND model candidate.

    Return a dict with the same keys as student_model_config(), using a COPY of
    config. The instructor will train both candidates on EXACTLY the same
    training rows and evaluate them on the SAME held-out rows.

    Decision tree: change tree_max_depth (1..6), with the same feature set,
    to investigate complexity/overfitting. Your alternative MUST have a
    different depth. In your report, explain BOTH rule sets/performances.

    Regression: remove at least one input feature while retaining AT LEAST TWO,
    creating an explicitly simpler alternative model. Other keys unchanged.
    Explain WHY removing those features is a meaningful comparison.

    Examples (illustrate the return shape only; choose your own change):
       # changed = {**config, "tree_max_depth": 2}
       # changed = {**config, "features": config["features"][:-1]}
       # return changed

    Merely selecting a model family and pressing Run does not meet M3 standards.
    """
    raise NotImplementedError("Implement your second predictive model candidate.")


def build_predictive_scenario(entity_metrics: pd.DataFrame, config: dict) -> tuple[pd.DataFrame, str]:
    """STUDENT TODO (TREE OR REGRESSION): CODE one realistic what-if case.

    Return (changed_dataframe, short_scenario_label). Start with a COPY of
    entity_metrics, change numeric values in at least one chosen FEATURE column,
    and retain EVERY record_id and the historical TARGET unmodified.
    Example: a 10% reduction in a capacity measure if operationally sensible.

    The instructor checks that you changed input features (not historical
    labels/targets), that the input values are numeric and finite, and that
    at least one change actually occurred. The fitted base model then makes
    predictions for the changed inputs, without retraining.

    Do NOT edit the M2 database or claim a what-if prediction is causal proof.
    Explain why your scenario could occur and interpret unchanged results too.
    """
    raise NotImplementedError("Implement your project-specific predictive scenario.")


def build_optimization_problem(entity_metrics: pd.DataFrame, config: dict):
    """STUDENT TODO (OPTIMIZATION TEAMS ONLY): create LP or MILP with PuLP.

    Return (problem, decision_variables). The mapping's keys MUST match
    entity_metrics['record_id']. The variables may represent allocation
    quantities, shipments on a lane, number of items chosen, etc.

    Sketch (NOT a complete model):
        import pulp
        problem = pulp.LpProblem("my_decision", pulp.LpMinimize)
        variables = {
            str(r.record_id): pulp.LpVariable(f"x_{i}", lowBound=0)
            for i, r in enumerate(entity_metrics.itertuples())
        }
        # STUDENT: add a meaningful objective and feasible constraints.
        # Use cat="Integer" or cat="Binary" only when needed.
        return problem, variables

    For a transportation problem, a record_id may identify an origin-destination
    arc. Formulate conservation, supply/demand and any route capacities.
    For allocation, define limited-resource or budget constraints.
    """
    raise NotImplementedError(
        "Complete build_optimization_problem() for your chosen LP/MILP."
    )


def build_feasible_baseline(entity_metrics: pd.DataFrame, config: dict) -> dict:
    """STUDENT TODO (OPTIMIZATION TEAMS ONLY): write a SIMPLE, FEASIBLE plan.

    Implement a defensible rule such as an existing operating policy, FIFO,
    minimum-cost lane heuristic, or equal allocation adjusted for constraints.
    Return {str(record_id): numeric_decision_quantity} for EVERY decision variable.
    It is NOT enough to return all zeros unless zero satisfies your requirements.

    The supplied runner verifies your baseline against the SAME mathematical
    constraints as your optimization model and evaluates its objective value.
    Students must explain why the chosen baseline is realistic in report.md.
    """
    raise NotImplementedError("Write a feasible, project-specific baseline policy.")


def build_optimization_scenario(config: dict) -> tuple[dict, str]:
    """STUDENT TODO (OPTIMIZATION TEAMS ONLY): make ONE meaningful what-if case.

    Return (modified_config, scenario_label), where modified_config is a COPY
    of config with a resource limit, demand, budget, cost, or another relevant
    operational parameter changed. Your build_optimization_problem() MUST read
    the changed value and construct a genuinely different objective/constraint.

    Example for a model that actually uses capacity_factor in its constraints:
        changed = {**config, "capacity_factor": 0.85}
        return changed, "15% lower available capacity"

    Do not edit the M2 database or hard-code a solved result.
    """
    raise NotImplementedError("Construct a changed-parameter optimization scenario.")


def _evaluate_baseline(problem, variables, baseline, ids, tolerance=1e-6):
    """Instructor helper: check student baseline feasibility, report its objective."""
    import math
    from numbers import Real
    import pulp

    if not isinstance(baseline, dict) or set(baseline) != set(ids):
        raise ValueError("Baseline must give one quantity for each record_id decision variable.")
    original = {var: var.varValue for var in problem.variables()}
    try:
        by_var = {var: baseline[key] for key, var in variables.items()}
        if set(problem.variables()) != set(by_var):
            raise ValueError(
                "Baseline verification requires every model variable in the returned "
                "decision_variables mapping. Avoid unreported auxiliary variables."
            )
        for var, value in by_var.items():
            if isinstance(value, bool) or not isinstance(value, Real) or not math.isfinite(float(value)):
                raise ValueError(f"Baseline value for {var.name} must be a finite number.")
            value = float(value)
            if var.lowBound is not None and value < var.lowBound - tolerance:
                raise ValueError(f"Baseline violates lower bound on {var.name}.")
            if var.upBound is not None and value > var.upBound + tolerance:
                raise ValueError(f"Baseline violates upper bound on {var.name}.")
            if var.cat == pulp.LpInteger and abs(value - round(value)) > tolerance:
                raise ValueError(f"Baseline violates integer requirement on {var.name}.")
            var.varValue = value
        for name, constraint in problem.constraints.items():
            residual = float(constraint.value())
            if (constraint.sense == -1 and residual > tolerance) or (constraint.sense == 1 and residual < -tolerance) or (constraint.sense == 0 and abs(residual) > tolerance):
                raise ValueError(f"Baseline is infeasible: violates constraint {name}.")
        return float(pulp.value(problem.objective))
    finally:
        for var, value in original.items():
            var.varValue = value


def _check_constraint_families(problem, config):
    prefixes = config.get("optimization_constraint_families", [])
    if not isinstance(prefixes, list) or len(prefixes) < 2 or len(set(prefixes)) != len(prefixes):
        raise ValueError("Name at least TWO distinct operational constraint families in config.")
    if any(not isinstance(prefix, str) or not prefix.strip() for prefix in prefixes):
        raise ValueError("Constraint family names must be nonempty strings.")
    for prefix in prefixes:
        if not any(name.startswith(prefix) for name in problem.constraints):
            raise ValueError(f"No named constraints found for family '{prefix}'.")
    if any(a.startswith(b) for a in prefixes for b in prefixes if a != b):
        raise ValueError("Constraint family prefixes must not overlap.")
    return prefixes


def _problem_signature(problem):
    """Compare formulated LP text so relabeling a scenario does not count."""
    return str(problem)


def _check_features(frame: pd.DataFrame, config: dict, minimum: int = 3):
    """Instructor checks common structural rules; humans check data leakage."""
    import numpy as np

    features = config.get("features", [])
    target = config.get("target", "")
    if not isinstance(features, list) or len(features) < minimum or len(set(features)) != len(features):
        raise ValueError(f"Select at least {minimum} distinct numeric features for this model (THREE for the base model).")
    if not isinstance(target, str) or not target or target not in frame.columns:
        raise ValueError("TARGET_COLUMN must exist in entity_metrics as an observed outcome.")
    if target in features or "record_id" in features:
        raise ValueError("Do not use the target or record_id as an input feature.")
    missing = [column for column in features if column not in frame.columns]
    if missing:
        raise ValueError(f"Unknown feature columns: {missing}")
    for column in features:
        if not pd.api.types.is_numeric_dtype(frame[column]) or pd.api.types.is_bool_dtype(frame[column]):
            raise ValueError(f"Feature '{column}' must be numeric; convert categories first.")
        present = frame[column].dropna()
        if not np.isfinite(present.to_numpy(dtype=float)).all():
            raise ValueError(f"Feature '{column}' contains infinite/nonfinite values.")
    return features, target


def _check_predictive_comparison(config: dict, changed: dict) -> dict:
    """The alternative must answer a REAL model-design question."""
    if not isinstance(changed, dict):
        raise TypeError("Predictive comparison must return a configuration dict.")
    if changed.get("model_type") != config.get("model_type") or changed.get("target") != config.get("target"):
        raise ValueError("The comparison must use the same model family and observed target.")
    if config["model_type"] == "decision_tree":
        if changed.get("features") != config["features"]:
            raise ValueError("Tree depth comparison must keep the same feature set.")
        depth = changed.get("tree_max_depth")
        if type(depth) is not int or not 1 <= depth <= 6 or depth == config.get("tree_max_depth"):
            raise ValueError("Tree comparison needs a DIFFERENT depth between 1 and 6.")
    else:
        base = config["features"]
        alternate = changed.get("features")
        if (not isinstance(alternate, list) or len(alternate) < 2
                or len(set(alternate)) != len(alternate) or not set(alternate) < set(base)):
            raise ValueError("Regression comparison must use a proper subset of >=2 original features.")
    return changed


def _check_predictive_scenario(frame: pd.DataFrame, changed: pd.DataFrame, config: dict, label: str):
    """Only provided feature values can change; protect labels and case identity."""
    import numpy as np

    if not isinstance(changed, pd.DataFrame) or not isinstance(label, str) or not label.strip():
        raise TypeError("Scenario must return (dataframe, nonempty label).")
    if changed is frame:
        raise ValueError("Return a COPY of the input data for the scenario.")
    if not changed.index.equals(frame.index) or list(changed.columns) != list(frame.columns):
        raise ValueError("Scenario must preserve the exact rows, index and columns.")
    features = config["features"]
    untouched = [column for column in frame.columns if column not in features]
    for column in untouched:
        if not changed[column].equals(frame[column]):
            raise ValueError(f"Scenario may not modify '{column}' (record ID, target, or other evidence).")
    change_count = 0
    for column in features:
        if not pd.api.types.is_numeric_dtype(changed[column]):
            raise ValueError(f"Changed feature '{column}' must remain numeric.")
        original_missing = frame[column].isna()
        if not changed[column].isna().equals(original_missing):
            raise ValueError("Scenario may not add/drop missing values.")
        present = changed.loc[~original_missing, column].to_numpy(dtype=float)
        if not np.isfinite(present).all():
            raise ValueError("Scenario feature values must be finite.")
        change_count += int((changed[column].loc[~original_missing] != frame[column].loc[~original_missing]).sum())
    if not change_count:
        raise ValueError("Scenario must change at least one numeric input feature value.")
    return change_count


def _representative_tree_rules(model, feature_names: list[str], max_rules: int = 2) -> list[str]:
    """Instructor-generated interpretable root-to-leaf rules (not student-written)."""
    from sklearn.tree import _tree
    tree = model.tree_
    rules: list[str] = []

    def visit(node, conditions):
        if len(rules) >= max_rules:
            return
        if tree.feature[node] == _tree.TREE_UNDEFINED:
            class_idx = int(tree.value[node][0].argmax())
            predicted = str(model.classes_[class_idx])
            rules.append(" AND ".join(conditions or ["all cases"]) + f" => {predicted}")
            return
        feat = feature_names[tree.feature[node]]
        threshold = float(tree.threshold[node])
        visit(tree.children_left[node], conditions + [f"{feat} <= {threshold:.3g}"])
        visit(tree.children_right[node], conditions + [f"{feat} > {threshold:.3g}"])

    visit(0, [])
    return rules


def _predictive_model(frame: pd.DataFrame, config: dict,
                      comparison_builder=None, scenario_builder=None):
    """Instructor machinery; students construct a valid comparison and scenario."""
    import numpy as np
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import (
        accuracy_score, confusion_matrix, recall_score,
        mean_absolute_error, mean_squared_error,
    )
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.linear_model import LinearRegression

    kind = config["model_type"]
    features, target = _check_features(frame, config)
    known = frame.dropna(subset=features + [target]).copy()
    if len(known) < 12:
        raise ValueError("Need at least 12 complete historical cases for holdout comparisons.")
    if kind == "decision_tree":
        if known[target].nunique() < 2:
            raise ValueError("Decision tree requires at least two observed target classes.")
        depth = config.get("tree_max_depth", 3)
        if type(depth) is not int or not 1 <= depth <= 6:
            raise ValueError("TREE_MAX_DEPTH must be an integer between 1 and 6.")
        counts = known[target].value_counts()
        test_size = max(1, int(np.ceil(len(known) * 0.25)))
        if counts.min() < 2 or min(test_size, len(known) - test_size) < len(counts):
            raise ValueError("Need at least two rows per class and enough holdout rows for every class; consult instructor for very small/rare-label data.")
    elif not pd.api.types.is_numeric_dtype(known[target]):
        raise ValueError("Regression target must be numeric, not a category.")
    elif not np.isfinite(known[target].to_numpy(dtype=float)).all():
        raise ValueError("Regression target contains nonfinite values.")

    # Calling a STUDENT TODO is intentional: neither alternative experiment
    # nor scenario analysis can be skipped by only configuring model columns.
    comparison_fn = comparison_builder or build_predictive_comparison
    scenario_fn = scenario_builder or build_predictive_scenario
    comparison = _check_predictive_comparison(config, comparison_fn(dict(config)))
    _check_features(frame, comparison, minimum=2 if kind == "regression" else 3)
    changed_frame, scenario_label = scenario_fn(frame.copy(), dict(config))
    input_changes = _check_predictive_scenario(frame, changed_frame, config, scenario_label)

    stratification = known[target] if kind == "decision_tree" else None
    train_ids, test_ids = train_test_split(
        known.index, test_size=0.25, random_state=42, stratify=stratification,
    )
    X_train, X_test = known.loc[train_ids, features], known.loc[test_ids, features]
    y_train, y_test = known.loc[train_ids, target], known.loc[test_ids, target]

    if kind == "decision_tree":
        model = DecisionTreeClassifier(max_depth=config["tree_max_depth"], random_state=42)
        candidate = DecisionTreeClassifier(max_depth=comparison["tree_max_depth"], random_state=42)
    else:
        model = LinearRegression()
        candidate = LinearRegression()

    model.fit(X_train, y_train)
    test_predictions = model.predict(X_test)
    alt_features = comparison["features"]
    candidate.fit(known.loc[train_ids, alt_features], y_train)
    candidate_test = candidate.predict(known.loc[test_ids, alt_features])

    evaluation = {
        "model_type": kind,
        "labeled_rows": int(len(known)),
        "excluded_missing_rows": int(len(frame) - len(known)),
        "training_rows": int(len(train_ids)),
        "holdout_rows": int(len(test_ids)),
        "base_features": list(features),
        "comparison_features": list(alt_features),
        "scenario_label": scenario_label.strip(),
        "scenario_changed_input_values": input_changes,
    }
    if kind == "decision_tree":
        labels = sorted(set(y_train) | set(y_test), key=str)
        majority = y_train.mode().iloc[0]
        evaluation.update({
            "base_tree_depth": config["tree_max_depth"],
            "comparison_tree_depth": comparison["tree_max_depth"],
            "accuracy": float(accuracy_score(y_test, test_predictions)),
            "comparison_accuracy": float(accuracy_score(y_test, candidate_test)),
            "majority_class_baseline_accuracy": float(accuracy_score(y_test, [majority] * len(y_test))),
            "confusion_matrix_labels": [str(label) for label in labels],
            "confusion_matrix": confusion_matrix(y_test, test_predictions, labels=labels).tolist(),
            "per_class_recall": {
                str(label): float(recall_score(y_test, test_predictions, labels=[label], average="macro", zero_division=0))
                for label in labels
            },
            "misclassified_cases": [
                {"record_id": str(known.loc[index, "record_id"]), "actual": str(actual), "predicted": str(predicted)}
                for index, actual, predicted in zip(test_ids, y_test, test_predictions)
                if actual != predicted
            ][:3],
        })
    else:
        majority = float(y_train.mean())
        loss = lambda actual, predicted: {
            "mae": float(mean_absolute_error(actual, predicted)),
            "rmse": float(np.sqrt(mean_squared_error(actual, predicted))),
        }
        base_errors = loss(y_test, test_predictions)
        other_errors = loss(y_test, candidate_test)
        baseline_errors = loss(y_test, [majority] * len(y_test))
        errors = [
            {"record_id": str(known.loc[index, "record_id"]),
             "actual": float(actual), "predicted": float(predicted),
             "absolute_error": abs(float(actual) - float(predicted))}
            for index, actual, predicted in zip(test_ids, y_test, test_predictions)
        ]
        evaluation.update({
            "mean_absolute_error": base_errors["mae"],
            "root_mean_squared_error": base_errors["rmse"],
            "comparison_mae": other_errors["mae"],
            "comparison_rmse": other_errors["rmse"],
            "mean_only_baseline_mae": baseline_errors["mae"],
            "mean_only_baseline_rmse": baseline_errors["rmse"],
            "largest_errors": sorted(errors, key=lambda e: -e["absolute_error"])[:3],
        })

    # Fit final base model on known observations only AFTER holdout evaluation.
    model.fit(known[features], known[target])
    if kind == "decision_tree":
        evaluation["tree_rules"] = _representative_tree_rules(model, features)
    else:
        evaluation["coefficients"] = {
            feature: float(coefficient)
            for feature, coefficient in zip(features, model.coef_)
        }
        evaluation["intercept"] = float(model.intercept_)

    complete = frame[features].notna().all(axis=1)
    result = frame[["record_id"]].copy()
    result["model_output"] = None
    result["scenario_model_output"] = None
    result["score_or_measure"] = float("nan")
    result["requires_review"] = ~complete
    if complete.any():
        original_predictions = model.predict(frame.loc[complete, features])
        scenario_predictions = model.predict(changed_frame.loc[complete, features])
        result.loc[complete, "model_output"] = list(original_predictions)
        result.loc[complete, "scenario_model_output"] = list(scenario_predictions)
        if kind == "decision_tree":
            # Predicted-class frequency in leaf, not calibrated probability.
            result.loc[complete, "score_or_measure"] = model.predict_proba(
                frame.loc[complete, features]
            ).max(axis=1)
        else:
            result.loc[complete, "score_or_measure"] = original_predictions
        # Ignore floating-point noise in regression; changed input is not
        # automatically a material change in the stakeholder's prediction.
        differing = (original_predictions != scenario_predictions) if kind == "decision_tree" else (
            ~np.isclose(original_predictions, scenario_predictions, rtol=1e-6, atol=1e-8)
        )
        evaluation["scenario_changed_prediction_count"] = int(np.count_nonzero(differing))
        evaluation["scenario_prediction_examples"] = [
            {"record_id": str(ident), "original": str(before), "scenario": str(after)}
            for ident, before, after, differs in zip(
                frame.loc[complete, "record_id"], original_predictions, scenario_predictions, differing
            ) if differs
        ][:5]
    else:
        evaluation["scenario_changed_prediction_count"] = 0
        evaluation["scenario_prediction_examples"] = []
    evaluation["important_note"] = (
        "Explain historical target validity, feature availability, both candidates, "
        "baseline, holdout evidence, coded scenario, limitations, and stakeholder actions. "
        "Scenario predictions are not causal estimates."
    )
    result["model_type"] = kind
    return result, evaluation


def _optimization_model(frame: pd.DataFrame, config: dict, builder):
    import pulp
    topics = {"resource_allocation", "transportation", "logistics", "supply_chain"}
    if config.get("optimization_topic") not in topics:
        raise ValueError(f"Select an OPTIMIZATION_TOPIC from: {sorted(topics)}")
    ids = [str(value) for value in frame["record_id"]]

    def formulate_and_solve(parameters, scenario=False):
        problem, variables = builder(frame.copy(), parameters)
        if not isinstance(problem, pulp.LpProblem) or not isinstance(variables, dict):
            raise TypeError("Return (pulp.LpProblem, dict[record_id, pulp.LpVariable]).")
        if set(variables) != set(ids) or len(variables) != len(ids):
            raise ValueError("Provide one decision variable per unique record_id.")
        if not all(isinstance(variable, pulp.LpVariable) for variable in variables.values()):
            raise TypeError("Every decision variable must be a pulp.LpVariable.")
        if problem.objective is None or not problem.constraints:
            raise ValueError("Your model needs an objective and meaningful constraints.")
        families = _check_constraint_families(problem, config)
        signature = _problem_signature(problem)
        solver = pulp.PULP_CBC_CMD(msg=False)
        if not solver.available():
            raise RuntimeError("PuLP CBC solver unavailable; check requirements and installation.")
        status = pulp.LpStatus[problem.solve(solver)]
        if status != "Optimal":
            raise ValueError(f"{'Scenario' if scenario else 'Base'} model status: {status}. Check feasibility.")
        values = [pulp.value(variables[record_id]) for record_id in ids]
        if any(value is None for value in values):
            raise ValueError("Solver did not return a value for every decision variable.")
        return problem, variables, values, float(pulp.value(problem.objective)), signature, families

    problem, variables, values, objective, signature, families = formulate_and_solve(config)

    # Required student-built baseline. Structural and mathematical checks are supplied.
    baseline = build_feasible_baseline(frame.copy(), config)
    baseline_objective = _evaluate_baseline(problem, variables, baseline, ids)

    # Required student-built what-if model. Students must implement the changed
    # parameter INSIDE the objective or constraints, not just change the label.
    changed_config, label = build_optimization_scenario(dict(config))
    if not isinstance(changed_config, dict) or not isinstance(label, str) or not label.strip():
        raise ValueError("Scenario must return (modified_config: dict, nonempty_label: str).")
    if changed_config == config:
        raise ValueError("Scenario parameters cannot be identical to base parameters.")
    _, _, scenario_values, scenario_objective, scenario_signature, _ = formulate_and_solve(changed_config, scenario=True)
    if scenario_signature == signature:
        raise ValueError("Scenario did not change the mathematical model; use the changed parameter in the formulation.")

    result = pd.DataFrame({
        "record_id": ids,
        "model_output": values,
        "score_or_measure": values,
        "baseline_quantity": [baseline[record_id] for record_id in ids],
        "scenario_quantity": scenario_values,
        "requires_review": [False] * len(ids),
        "model_type": ["optimization"] * len(ids),
    })
    evaluation = {
        "model_type": "optimization",
        "optimization_topic": config["optimization_topic"],
        "solver_status": "Optimal",
        "objective_value": objective,
        "baseline_objective": baseline_objective,
        "scenario_label": label.strip(),
        "scenario_objective": scenario_objective,
        "changed_decision_count": sum(abs(a - b) > 1e-6 for a, b in zip(values, scenario_values)),
        "decision_variable_count": len(variables),
        "constraint_count": len(problem.constraints),
        "constraint_families": families,
        "important_note": "Explain model equations, SQL parameter sources, operational feasibility, baseline and sensitivity in report.md.",
    }
    return result, evaluation


def run_decision_model(metrics: dict, config=None, optimization_builder=None,
                       predictive_comparison_builder=None, predictive_scenario_builder=None):
    """Instructor-provided model runner, returning (per-object results, evaluation)."""
    config = student_model_config() if config is None else config
    frame = metrics.get("entity_metrics")
    if not isinstance(frame, pd.DataFrame) or frame.empty or "record_id" not in frame:
        raise ValueError("Calculate entity_metrics with record_id before modeling.")
    if frame["record_id"].isna().any() or frame["record_id"].astype(str).duplicated().any():
        raise ValueError("Each decision object needs a unique nonmissing record_id.")
    kind = config.get("model_type")
    if kind in ("decision_tree", "regression"):
        return _predictive_model(
            frame, config, predictive_comparison_builder, predictive_scenario_builder,
        )
    if kind == "optimization":
        return _optimization_model(
            frame, config,
            build_optimization_problem if optimization_builder is None else optimization_builder,
        )
    raise NotImplementedError(
        "Choose MODEL_TYPE: 'decision_tree', 'regression', or 'optimization'."
    )
