# Milestone 3 — Analytical Decision Support Report

<!-- Keep this concise: approximately 1–2 pages, plus a brief mathematical
formulation appendix if your optimization model needs one. Write plain English
and use a small equation/table when helpful. -->

## 1. Stakeholder, recurring decision, and decision object
<!-- Restate your M1-approved decision. What does one record_id represent? -->

## 2. SQL evidence and decision measures
<!-- Summarize Q1–Q4, including the relevant M2 tables/fields. Explain three
measures: formula, units, interpretation, and why each matters. Include one
interesting grouped comparison and time pattern (or approved alternative). -->

| Measure | Source tables/fields | Calculation and units | Why it matters |
|---|---|---|---|
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## 3. Chosen model (complete only ONE)
<!-- Specify decision tree classification, regression prediction, or an LP/MILP
resource allocation/transportation/logistics/supply chain optimization problem.
Explain why it fits the same M1 decision and M2 evidence. -->

### Model inputs and assumptions
<!-- Classification/regression: identify at least three M2-derived features
available BEFORE the decision and a genuinely observed historical target.
Explain units, missing/excluded records, any leakage risks, and why the target
is not just an arbitrary label manufactured from model inputs. State why the
prediction is actionable for the stakeholder, without assuming causality.
Optimization: write a SHORT mathematical formulation showing sets/indices,
decision variables (with units), objective equation, and AT LEAST TWO distinct
operational constraint families with equations. Nonnegativity does not count.
Explain why each parameter comes from SQL/M2, integer/continuous choices,
and how your scenario parameter enters the equations. -->

## 4. Check the model and compare to a baseline
<!-- Tree: report holdout accuracy of TWO tree depths, majority-class baseline,
confusion matrix and which error type matters. Explain TWO extracted rules
(or explain why the fitted tree could not split) and a mistaken case (or why
no errors occurred). Explain overfitting risk.
Regression: report holdout MAE/RMSE of TWO feature sets, mean-only baseline,
and a large error. Explain at least two fitted coefficients in context, units,
and why the coefficients do not establish causal effects.
Optimization: report base objective, solver status, and independently check
one constraint using input data and solved variable values. State your CODED
feasible baseline rule, its objective, and why it is a legitimate comparison.
An all-zero baseline is unacceptable unless zero satisfies all requirements. -->

## 5. Change one parameter or assumption
<!-- All teams: RUN a changed-input/parameter experiment in CODE and report
what changed, what stayed the same, and why. Tree/regression: use the student
build_predictive_scenario() function; report the number of changed predictions
and one example (or explain why changes had no effect). Clearly distinguish
what-if associations from causal effects. Optimization: implement and SOLVE
changed mathematical coefficients/constraints; report objective difference and
at least one changed decision quantity (or why plan stayed unchanged).
Do not rewrite the app. -->

| Original setting and result | Changed setting and result | Interpretation |
|---|---|---|
|  |  |  |

## 6. One traceable recommendation and human review
<!-- Show record_id → Q4/measure evidence → model output → suggested action.
Explain why a human might override it. List at least two limitations. -->

## 7. Static app output verification
<!-- Open the supplied Streamlit app after running M3. Identify one
recommendation/measure shown in the app and confirm it matches the
CSV or JSON output. Note any missing or confusing evidence. M4 covers
interactive design; do not build new UI features for M3. -->
