# ISE 2530 Course Project — Student Repository

## Overview

This repository contains the starter code for the ISE 2530 semester project.

The project is completed in four milestones:

```text
M1 — Define the dataset, user, and recurring decision
M2 — Clean the data and build a relational database
M3 — Analyze the database and build explainable decision support
M4 — Present the analysis and recommendations in a user-facing interface
```

The starter code is intentionally scaffolded. Complete the clearly marked student tasks; do not rebuild instructor-provided infrastructure unless instructed.

## Repository Structure

```text
project/
├── README.md
├── PROJECT_RULES.md
├── requirements.txt
├── milestone_1/
│   ├── dataset.xlsx
│   ├── project_proposal.docx
│   ├── dataset_description.docx
│   ├── data_dictionary.docx
│   ├── decision_definition.docx
│   ├── feasibility_preview.docx
│   └── ai_use_log.docx
├── milestone_2/
│   ├── main.py
│   ├── cleaning_report.docx
│   ├── validation_report.docx
│   ├── src/
│   ├── sql/
│   ├── tests/
│   └── outputs/
├── milestone_3/
│   ├── main.py
│   ├── README.md
│   ├── report.md
│   ├── src/             # SQL analysis, model, recommendations
│   ├── sql/
│   ├── app/             # instructor-supplied static Streamlit shell
│   ├── tests/
│   └── outputs/
└── milestone_4/
    ├── app.py
    ├── project_config.py
    ├── evaluation.docx
    ├── src/
    └── tests/
```

Do not rename required files or folders.

## Setup

### Requirements

- Python 3.10+
- pip
- VS Code or another editor
- Microsoft Word or another `.docx` editor

Create a virtual environment:

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Typical dependencies include `pandas`, `openpyxl`, `pytest`, `streamlit`, `scikit-learn`, and `PuLP`.

## Milestone 1 — Project Definition and Dataset Suitability

### Goal

Determine whether the chosen dataset can support a meaningful recurring decision-support project.

### Student Tasks

- choose an appropriate dataset
- save it as exactly `milestone_1/dataset.xlsx`
- define the intended user
- define a recurring decision
- identify the decision object
- describe the dataset and important fields
- identify likely entities and relational tables
- identify possible measures
- discuss data-quality concerns
- discuss limitations
- assess feasibility for M2–M4

### Required Files

```text
milestone_1/
├── dataset.xlsx
├── project_proposal.docx
├── dataset_description.docx
├── data_dictionary.docx
├── decision_definition.docx
├── feasibility_preview.docx
└── ai_use_log.docx
```

Complete the provided Word templates without deleting required headings or tables.

## Milestone 2 — Data Cleaning and Relational Database

### Goal

Transform the approved dataset into a trustworthy relational SQLite database.

### Student Tasks

Complete the marked sections in:

```text
milestone_2/src/cleaning.py
```

Make dataset-specific choices for:

- required non-missing fields
- text cleanup
- date conversion
- category standardization
- justified numeric validity rules
- relational table creation

Also complete:

```text
milestone_2/sql/schema.sql
milestone_2/sql/required_queries.sql
milestone_2/cleaning_report.docx
milestone_2/validation_report.docx
```

Table names returned from `split_into_tables()` must match `CREATE TABLE` names in `schema.sql`.

Run:

```bash
python milestone_2/main.py
```

Expected outputs normally include:

```text
milestone_2/outputs/
├── raw_data_inspection.json
├── cleaned_data.csv
├── cleaning_summary.json
├── clean_data_validation.json
├── table_summary.json
├── tables/
├── project.db
├── database_load_summary.json
├── database_validation.json
└── sql_results.json
```

## Milestone 3 — Analyze and Support a Decision

### Goal

Use `milestone_2/outputs/project.db` as the **read-only** source of evidence for the recurring decision approved in Milestone 1. Do not reopen `dataset.xlsx` as the primary M3 data source or start a new project. Refer to [`milestone_3/README.md`](milestone_3/README.md) for detailed student TODOs.

### Student Tasks

Complete guided work in:

```text
milestone_3/sql/analysis_queries.sql    # four analytical SQL queries
milestone_3/src/analysis.py             # measures, comparisons, indicators
milestone_3/src/modeling.py             # select and implement one model
milestone_3/src/decision_support.py     # recommendations and evidence
milestone_3/report.md                   # justification and evaluation
```

Choose **one** of these model options, based on the team's M1 decision and M2 evidence:

1. **Decision tree** — classification of a meaningful, observed category.
2. **Regression** — prediction of a meaningful numerical outcome.
3. **Resource allocation, transportation, or logistics optimization** as an LP/MILP.
4. **Transportation, logistics, and/or supply-chain optimization** with a justified operational objective and constraints.

Options 3 and 4 share the `optimization` implementation pathway; students build **one model**, not two.

All teams must define at least three decision measures, evaluate their model against a simple baseline, run a changed-input/parameter scenario **in code**, and explain assumptions, limitations, and recommendations for the stakeholder.

**Decision tree and regression teams must do more than configure `scikit-learn`:** select at least three justified SQL-derived numeric features and a real observed target; implement a second candidate (`build_predictive_comparison()`) and a realistic changed-feature scenario (`build_predictive_scenario()`). Compare both candidates on the same holdout data, inspect model-specific errors/rules or coefficients, and explain why any recommendation is useful and limited. Training and evaluation plumbing is provided, but analytical choices and scenario logic are student work.

**Optimization teams have additional implementation requirements:** formulate decision variables and the objective, implement at least **two distinct substantive operational constraint families**, construct a **feasible baseline** in code, and create a **mathematically changed scenario** that is solved in code. Identify SQL-derived parameters, explain the mathematical equations and units, check feasibility, and interpret the baseline and scenario results. Simply running the provided solver does not satisfy the project requirements.

### Run from the repository root

```bash
python -m pip install -r requirements.txt
python milestone_3/main.py
python -m pytest milestone_3/tests/test_public.py -q
python -m streamlit run milestone_3/app/app.py
```

### Main Outputs

```text
milestone_3/outputs/
├── sql_results.json
├── analysis/
│   ├── analysis_summary.json
│   ├── entity_metrics.csv
│   ├── grouped_comparison.csv
│   ├── time_analysis.csv
│   └── analysis_validation.json
└── decision/
    ├── model_results.csv
    ├── model_evaluation.json
    ├── recommendations.csv
    └── recommendation_validation.json
```

The instructor supplies the basic, **static Streamlit preview** in M3. Students should confirm that it displays their saved results and briefly describe what they verified in `report.md`; building an interactive interface belongs to **M4**.

## Milestone 4 — Decision-Support Interface

### Goal

Present M3 evidence and recommendations clearly to the intended user.

M4 is intentionally heavily scaffolded and is not primarily a frontend-programming assignment.

### Main Student File

Edit:

```text
milestone_4/project_config.py
```

Configure:

- project title
- intended user
- recurring decision
- decision object
- visualization source
- chart type
- X column
- Y column
- chart title
- project-specific limitations

Complete:

```text
milestone_4/evaluation.docx
```

The evaluation should cover:

- intended user
- recurring decision
- interface choices
- visualization
- required test cases
- baseline comparison
- limitations
- final reflection

Run:

```bash
streamlit run milestone_4/app.py
```

## Public Tests

Run all available tests:

```bash
pytest -q
```

Or individually:

```bash
python -m pytest milestone_2/tests/test_public.py -q
python -m pytest milestone_3/tests/test_public.py -q
python -m pytest milestone_4/tests/test_public.py -q
```

Passing public tests does not automatically guarantee full credit.

## Important Rules

- do not change required function names
- do not rename required files
- preserve the M1 → M2 → M3 → M4 dependency chain
- keep decision logic explainable
- document assumptions
- treat recommendations as decision support, not automatic decisions
- do not remove validation code merely to hide an error

## Before Submission

Check that:

- all required files exist
- Word templates are complete
- no `STUDENT TODO` text remains
- code runs successfully
- public tests pass
- expected outputs exist
- schema and table names match
- documentation matches the actual implementation

Do not submit temporary artifacts such as `.venv/`, `__pycache__/`, `.pytest_cache/`, or Word lock files beginning with `~$`.

## Team Expectations

The project is designed for a three-person team. Each member should contribute to both technical work and interpretation/documentation across the semester.
