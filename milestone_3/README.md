# Milestone 3 — Analyze and Support a Decision (6 project points)

**Main goal:** use the validated Milestone 2 SQLite database to answer the recurring decision approved in Milestone 1. Do not start a different project or return to the original Excel file for analysis.

Milestone 3 is about **SQL evidence → decision measures → ONE explainable decision model → recommendation → human judgment**. Your team chooses **one** of the following model options that suits its decision:

1. **Decision tree (classification)** — classify a record into a meaningful historical category.
2. **Regression (prediction)** — predict a meaningful numerical outcome from available measurements.
3. **Resource allocation, transportation, or logistics optimization** formulated as a linear or mixed-integer linear program (LP/MILP).
4. **Transportation, logistics, and/or supply chain optimization** — formulate the appropriate operational objective and constraints. This may also be an LP/MILP; you do not need a second optimization model.

There are three implementation families: `decision_tree`, `regression`, and `optimization` (options 3 and 4 share the PuLP solver scaffold). **Complete only your chosen family**.

## Student tasks

| Task | What your team contributes | Instructor supplies |
|---|---|---|
| 1. SQL evidence | Q1–Q4 in `sql/analysis_queries.sql`, including meaningful aggregation, group comparison, investigation, and a Q4 model-input query | SQL execution, database connection, schema inspection |
| 2. Decision measures | Three useful measures per decision object, grouped and time/approved alternative analysis in `src/analysis.py` | Standard outputs and helpers |
| 3. Select and build ONE model | **Tree/regression:** 3+ justified features, genuine historical target, student-coded second candidate and changed-input scenario. **Optimization:** project-specific decision variables, objective, two substantive constraint families, coded feasible baseline and scenario in `src/modeling.py` | scikit-learn training, shared holdout evaluation, result extraction, or PuLP solver plumbing |
| 4. Recommendation | Convert model output into cautious stakeholder actions using `choose_action()` and source-specific evidence fields in `src/decision_support.py` | CSV schema, evidence merge, basic validation |
| 5. Evaluate and explain | Inspect and interpret **executed** base-vs-candidate, baseline, and scenario results; inspect tree rules/misclassifications or regression coefficients/errors, or optimization feasibility | Model-specific computed metrics and report prompts |
| 6. M4 handoff | Run the supplied Streamlit shell and verify it displays a useful summary | Complete static `app/app.py` — no UI design required yet |

**Important:** The code templates are helpers, not complete solutions. Choose variables/features based on your stakeholder's recurring decision, not on what gives the best-looking output. For tree/regression, include a genuinely observed historical outcome and avoid using fields that would not be known at decision time. For optimization, show the mathematical formulation, explain the unit and meaning of every variable and constraint, and implement a feasible baseline and scenario in code. More advanced models are **not** inherently better.

## Run from the repository root

```bash
python -m pip install -r requirements.txt
python milestone_3/main.py
python -m pytest milestone_3/tests/test_public.py -q
streamlit run milestone_3/app/app.py
```

Database: `milestone_2/outputs/project.db`. The runner opens it **read-only**; the SQL file must contain only SELECT statements (a WITH...SELECT is fine). On the first run, complete Q4 before choosing to load analysis data, and complete the other SQL questions before running SQL validation. On later runs you can skip earlier steps to reuse saved outputs.

**Q4 is the analysis input:** write it once in `sql/analysis_queries.sql`; `src/analysis.py` loads the same query. Use the real table and column names in your M2 database, not sample names.

## Model guide

- **Decision tree:** configure `MODEL_TYPE = "decision_tree"`, **at least three numeric SQL-derived features** available at decision time, an **observed** categorical `TARGET_COLUMN`, and a starting `TREE_MAX_DEPTH` (1–6). **Implement** `build_predictive_comparison()` to choose and justify a different tree depth, and `build_predictive_scenario()` to change a realistic numeric input without changing the label. The runner trains both candidates on the same training cases and checks holdout accuracy, majority-class baseline, class-specific recall, and confusion matrix. In the report, interpret **two actual tree rules** and a misclassification (or explain if none), compare both trees, and state why classification supports your M1 decision. The predicted-class proportion is *not* a calibrated probability or a priority rank.
- **Regression:** configure `MODEL_TYPE = "regression"`, **at least three numeric SQL-derived features** and an **observed numeric target**. **Implement** `build_predictive_comparison()` by removing at least one feature but keeping two or more, and `build_predictive_scenario()` to change a meaningful predictor value. The runner evaluates both regressions on the same holdout cases; it reports MAE, RMSE, a mean-only baseline, coefficients, and the largest errors. Explain what coefficients mean (not a causal claim), investigate a large error, and interpret whether changing a feature changes predicted outcomes. Do not call a fit to historical records a valid future forecast without supporting evidence.
- **Optimization:** set `MODEL_TYPE = "optimization"` and `OPTIMIZATION_TOPIC`, then complete THREE project-specific functions: `build_optimization_problem()`, `build_feasible_baseline()`, and `build_optimization_scenario()` in `src/modeling.py`. Derive model inputs from your M2-backed decision measures, write your own objective, and implement **at least two substantively different operational constraint families** (such as `supply_` and `demand_`, or `capacity_` and `budget_`). Identify the family prefixes in `OPTIMIZATION_CONSTRAINT_FAMILIES`; variable bounds and nonnegativity do **not** count as separate families. Each decision variable is keyed by `record_id` (which may represent a shipment arc). The runner automatically checks that your baseline is feasible under the base-model constraints and resolves your changed-parameter scenario. A changed label without changed mathematical coefficients does not count. Explain objective/constraint equations and units, solver status, baseline objective, scenario results, and practical recommendations. LP uses continuous variables; integrality is required only if justified. Do not hard-code the optimal solution.

In `src/decision_support.py`, complete `choose_action()`, `EVIDENCE_COLUMNS`, and `GENERAL_LIMITATION`. This is intentionally model-specific. For optimization, `score_or_measure` is a solution quantity; for regression, it is a numeric prediction; for classification, it is predicted-class confidence (0–1). **These values are not interchangeable ranking scores.**

## Outputs and documentation

The generated `milestone_3/outputs/` directory includes:

- `sql_results.json` — the four analysis query results;
- `analysis/entity_metrics.csv`, `grouped_comparison.csv`, `time_analysis.csv`, `analysis_summary.json`, and validation;
- `decision/model_results.csv`, `model_evaluation.json`, `recommendations.csv`, and validation. Predictive results include `scenario_model_output`, while evaluation JSON contains base/comparison/naive-baseline results, tree rules or regression coefficients/errors, and scenario differences. Optimization results include `baseline_quantity` and `scenario_quantity`; evaluation JSON includes objective values and constraint-family checks.

The recommendation columns are `record_id`, `recommended_action`, `priority`, `score_or_measure`, `evidence`, `expected_benefit`, `limitation`, and `requires_review`, with additional model-specific fields when useful. Priorities represent **review or action urgency chosen by your team**, not probabilities. Include SQL values in evidence, make no guaranteed-benefit claims, and identify cases requiring human review.

Fill out **`report.md`**, approximately 1–2 pages (optimization teams may include a brief mathematical appendix): stakeholder/decision, SQL evidence, measures, why this model fits, inputs/assumptions, holdout/solver checks as appropriate, a baseline, one executed changed-parameter scenario (optimization), two limitations, and one example recommendation traced to M2 evidence. Do not claim the public tests prove model quality; they check contracts and basic mechanics.

## M3 vs. M4

The instructor has already supplied a working **static Streamlit shell** that reads your outputs and shows a summary. Verify it starts, but do **not** build interactive filters, parameter controls, dashboards, or navigation for M3. **Milestone 4** is where you design and evaluate the stakeholder-facing interactive Streamlit experience.

Suggested six-point rubric: SQL evidence 1.5; measures 1.0; chosen model and reasoning 1.5; evaluation 1.0; app shell 0.5; documentation and handoff 0.5.

**Academic standard for tree/regression:** The model choice cannot be completed by entering features/target and clicking Run. You must implement two predictive-study functions (comparison and scenario), provide a valid historical target, compare two justified candidates on the same holdout data, interpret errors/rules/coefficients and explain the operational implications. Missing or overly small datasets, nonsensical target definitions, and features unavailable at decision time require discussion with the instructor, not fabricated labels. Test metrics alone do not establish sound decisions.

**Academic standard for optimization:** A solver reporting “Optimal” is not sufficient evidence of a sound model. Students must present a mathematical formulation (sets/indices, decision variables, objective, constraints and units), justify at least two interacting operational constraint families, trace their parameters to SQL/M2, construct a feasible baseline, run and interpret a changed-parameter scenario, and verify a real-world operational implication. The instructor grades formulation and interpretation; automated tests can check only structural contracts and numerical consistency.
