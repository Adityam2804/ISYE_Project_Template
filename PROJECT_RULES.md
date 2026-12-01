# Project Rules

## 1. Dataset choice

Each team chooses a public dataset within one of the approved project tracks:

- Healthcare
- Supply Chain and Logistics
- Humanitarian Operations

The dataset must be approved in Milestone 1 before the team proceeds to Milestone 2.

## 2. Student responsibility

Students are responsible for:

- understanding the dataset
- defining an intended user and recurring decision
- identifying relevant entities and relationships
- making and explaining cleaning decisions
- implementing required TODO functions
- designing a reasonable relational schema
- writing required SQL
- validating outputs
- documenting assumptions and limitations

## 3. Instructor-provided structure

The course provides:

- repository/folder structure
- required deliverables
- Python function signatures
- expected return types
- SQL file locations
- public tests
- database helpers where appropriate
- later application scaffolding

## 4. Code modification policy

You may add helper functions when useful.

You should not:

- rename required functions
- remove required parameters
- change required return types
- bypass TODO functions by hard-coding final outputs
- submit a pre-built external application instead of completing the provided scaffold

## 5. Reproducibility

Another person should be able to use the approved dataset at `milestone_1/dataset.xlsx`, rerun M2 to create `milestone_2/outputs/project.db`, and rerun M3 from that SQLite database without modifying it.


## 6. Milestone 3 — Decision model requirements

Teams must reuse their approved Milestone 1 decision and the validated Milestone 2 SQLite database. Each team writes analysis-oriented SQL, defines meaningful decision measures, and chooses **one** appropriate model: decision tree (classification), regression (prediction), resource allocation / transportation / logistics LP or MILP, or a transportation / logistics / supply-chain optimization model. The two optimization choices use the same `optimization` code pathway. Recommendations must be supported by evidence, evaluated against a baseline, and interpreted for the stakeholder.

**Classification/regression standard:** Students must configure at least three meaningful M2-derived numeric features and an observed historical target that was not fabricated from the proposed predictors. They implement a second project-specific model candidate and a code-executed, meaningful changed-input scenario in `src/modeling.py`. Use the same held-out records for model comparisons, include a naive baseline, and interpret classification rules/errors or regression coefficients/errors. A model that merely trains successfully without defensible inputs, evaluation, or stakeholder interpretation does not meet the standard. Avoid features not known when the decision would actually be made.

**Optimization standard:** Teams must derive parameters from M2 SQL evidence, formulate decision variables and an objective, implement at least **two substantively distinct operational constraint families**, produce a feasible baseline, and actually solve a changed-parameter scenario. A variable bound or nonnegativity condition alone is not an operational constraint family. The report must explain the mathematical formulation, units, assumptions, feasibility checks, comparison, sensitivity, and limitations. The instructor provides the solver interface, not the mathematical solution. Merely receiving an `Optimal` solver status does not demonstrate correctness.

## 7. Milestone 3 Streamlit boundary

The instructor supplies a minimal **static** Streamlit shell for M3. Teams run it, verify that displayed outputs match their model results, and briefly document an observation in the M3 report. Interface design, interactive filters, dashboards, and usability work belong to Milestone 4.
