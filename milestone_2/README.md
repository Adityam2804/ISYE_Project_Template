# Milestone 2 — Prepare the Information

## Main question

**Can your approved Milestone 1 dataset be transformed into a trustworthy,
well-designed relational SQLite database that can answer meaningful questions?**

Milestone 2 is the major database and SQL stage of the semester project. It is
intentionally more substantial than Milestone 1 and is designed for a **team of
three**.

The challenge in this milestone should come from:

- understanding and cleaning your real dataset
- designing a defensible relational structure
- identifying keys, relationships, and functional dependencies
- implementing the structure correctly in SQLite
- writing and interpreting SQL across the major concepts covered in class
- validating that the resulting database is trustworthy

You are **not** expected to build generic Python/database infrastructure from
scratch. The provided Python code handles most mechanics so that your team can
focus on the data, relational design, and SQL.

---

## Starting point

Milestone 2 always begins with the dataset approved in Milestone 1:

```text
milestone_1/dataset.xlsx
```

Do not create another copy of the raw dataset for Milestone 2.

Your Milestone 1 stakeholder, recurring decision, and project scope should
remain consistent unless a change has been discussed with the instructor.

---

## Big-picture workflow

```text
Approved M1 dataset.xlsx
        ↓
Inspect raw data                         PROVIDED
        ↓
Clean and justify data-quality choices  STUDENT WORK
        ↓
Identify entities and dependencies      STUDENT WORK
        ↓
Create ER / relational design           STUDENT WORK
        ↓
Build relational DataFrames             GUIDED STUDENT PYTHON
        ↓
Implement schema + constraints          STUDENT SQL
        ↓
Create and load SQLite database         PROVIDED
        ↓
Validate database integrity             PROVIDED + STUDENT INTERPRETATION
        ↓
Write Q1–Q12 SQL                         MAJOR STUDENT WORK
        ↓
Interpret evidence and document design  STUDENT WORK
        ↓
Validated project.db for Milestone 3
```

---

# What the instructor provides

The starter already provides most generic mechanics:

- loading `milestone_1/dataset.xlsx`
- raw-data profiling
- common duplicate/text/date/numeric cleaning helpers
- database creation mechanics
- DataFrame-to-SQLite loading
- generic clean-data validation
- foreign-key validation
- SQL execution and output capture
- output saving
- interactive `main.py`
- public interface tests

You should normally **not** rewrite:

```text
src/data_loading.py
src/database.py
src/validation.py
main.py
```

Your team is responsible for the project-specific decisions and SQL.

---

# What your team must complete

## 1. Dataset-specific cleaning — `src/cleaning.py`

### `clean_data()`

Configure and justify the cleaning rules that are actually appropriate for
your dataset, including as needed:

- required non-missing fields
- text cleanup
- date conversion
- category standardization
- justified numeric validity rules
- one small custom rule when the provided helpers are insufficient

Do not remove values simply because they look unusual. Every important rule
must be defensible from the dataset meaning and documented in
`cleaning_report.md`.

### `split_into_tables()`

Create the relational DataFrames from the cleaned dataset.

Your final design should **normally contain at least three meaningful related
tables**. A simpler design may be acceptable only when it is genuinely
appropriate for the approved dataset and is discussed with the instructor.

Table names returned by this function must exactly match table names in
`sql/schema.sql`.

---

## 2. ER model, functional dependencies, and normalization

Complete `relational_design.md` and submit an ER diagram as either:

```text
er_diagram.png
```

or

```text
er_diagram.pdf
```

You may create the ER diagram using a diagramming tool, or draw it clearly by
hand and upload a readable image/photo.

Either notation is fine: the course's diagram style (rectangles for entity
sets, diamonds for relationships, arrows for "at most one") or a crow's-foot
table diagram. Add a one-line legend for the cardinality marks.

The ER diagram should show:

- entities / tables
- important attributes
- primary keys
- foreign keys
- relationships
- relationship cardinalities

In `relational_design.md`, explain:

- what one row in the original dataset represents
- the entities you identified
- important functional dependencies
- repeated information / redundancy in the original data
- important update, insertion, or deletion anomalies you are avoiding
- how and why the final relational design was chosen

You are not expected to provide a formal proof of every normal form, but your
team should be able to explain why the decomposition is sensible and avoids
obvious redundancy.

---

## 3. Relational schema — `sql/schema.sql`

Implement the final SQLite schema.

Your design should demonstrate appropriate use of:

- `PRIMARY KEY`
- `FOREIGN KEY`
- `NOT NULL` when a value is truly required
- `UNIQUE` where a field or field combination must be unique
- `CHECK` when a defensible domain rule can be enforced in the database
- meaningful SQLite data types

Not every project needs every possible constraint, but your schema should use
constraints where they meaningfully protect data integrity.

A foreign key may be a table constraint, `FOREIGN KEY (camp_id) REFERENCES
Camps(camp_id)`, or sit on the column itself, `camp_id INTEGER REFERENCES
Camps(camp_id)`, as in lecture. Both work.

You will also define **at least one useful SQL view** in `schema.sql`. The view
should simplify or organize information that is useful for later queries.

---

## 4. Database data dictionary — `database_dictionary.md`

Document the **final relational database**, not just the original Excel file.

For every table, describe:

- what one row represents
- each important field
- data type
- primary / foreign key role
- whether missing values are allowed
- source or transformation from the M1 dataset

This is different from the Milestone 1 data dictionary: M1 documented the raw
dataset; M2 documents the relational database your team built.

---

## 5. SQL work — `sql/required_queries.sql`

Milestone 2 is the primary SQL milestone. Complete **Q1–Q12**.

### Part A — database integrity

1. **Q1 — Table row counts** for all major tables
2. **Q2 — Primary-key uniqueness** check
3. **Q3 — Foreign-key / orphan-record** check
4. **Q4 — Project-specific integrity / required-value** check

### Part B — core relational SQL

5. **Q5 — INNER JOIN** returning a meaningful result
6. **Q6 — LEFT JOIN** that can reveal unmatched/missing related records
7. **Q7 — Filtering + NULL logic** using multiple conditions
8. **Q8 — GROUP BY + aggregate**
9. **Q9 — HAVING** to filter grouped results

### Part C — advanced / project-specific SQL

10. **Q10 — Subquery**
11. **Q11 — Set operation** using `UNION`, `INTERSECT`, or `EXCEPT`
12. **Q12 — Query a view** defined in `schema.sql`

At least **two of Q8–Q12** must answer questions that are meaningfully connected
to your approved Milestone 1 stakeholder or recurring decision. These are still
M2 database/SQL questions—not the full decision model that belongs in M3.

Each numbered query must contain one executable SQL statement and end with a
semicolon so the provided runner can execute it.

---

## 6. Cleaning and validation documentation

### `cleaning_report.md`

Explain why the important cleaning rules were applied and how much data was
affected.

### `validation_report.md`

Use generated outputs to explain whether:

- cleaning was successful
- relational tables contain the intended records
- keys and relationships are valid
- Q1–Q12 run correctly
- the SQL results make sense
- the final database is ready for Milestone 3

Do not simply write "PASS." Interpret important results.

---

# Required Milestone 2 files

Your Milestone 2 folder should include:

```text
milestone_2/
│
├── README.md
├── main.py                         PROVIDED
│
├── src/
│   ├── data_loading.py             PROVIDED
│   ├── cleaning.py                 STUDENT WORK IN MARKED AREAS
│   ├── database.py                 PROVIDED
│   └── validation.py               PROVIDED
│
├── sql/
│   ├── schema.sql                  MAJOR STUDENT WORK
│   └── required_queries.sql        MAJOR STUDENT WORK
│
├── relational_design.md            STUDENT
├── database_dictionary.md          STUDENT
├── cleaning_report.md              STUDENT
├── validation_report.md            STUDENT
├── ai_use_log.md                   STUDENT
├── er_diagram.png OR er_diagram.pdf
│
├── tests/
│   └── test_public.py              PROVIDED
│
└── outputs/                        GENERATED BY THE PIPELINE
```

Do not rename required files.

---

# Submission and accountability

- **Due:** Friday, October 23, 11:59 pm, committed and pushed to your team
  repository
- **Check-in I, October 19 to 22:** bring your ER diagram, `schema.sql`, and
  Q1 to Q4 running
- **AI-use log:** complete `ai_use_log.md`, or write its no-AI line; the log is
  read for honesty
- **Attestation:** every member types their name in `ai_use_log.md`,
  confirming that they understand the submission and any AI assistance used
- **Peer evaluation, round 1:** each member completes the form posted with this
  milestone
- **Environment check:** `main.py` runs end to end in your Codespace

---

# Assessment emphasis

The milestone is evaluated primarily on the quality of the data/database work,
not on how much Python code your team writes. A useful breakdown of the M2
assessment is:

| Area | Emphasis |
|---|---:|
| Data cleaning and quality reasoning | 20% |
| ER model, dependencies, and relational design | 20% |
| Schema, keys, constraints, and database integrity | 20% |
| SQL Q1–Q12 and interpretation | 25% |
| Validation and documentation | 10% |
| Reproducibility and team understanding | 5% |

A technically running database is not enough by itself. Your team should be able
to explain why the design, cleaning rules, constraints, and SQL are appropriate
for the approved project.

---

# Suggested team organization

This milestone contains enough work for three students, but all three students
remain responsible for understanding the complete submission.

One possible division is:

- **Student A:** cleaning investigation, cleaning implementation, cleaning report
- **Student B:** ER diagram, functional dependencies, normalization reasoning,
  schema and constraints
- **Student C:** required SQL queries and SQL-result interpretation
- **All three:** review the final database, verify relationships, run the complete
  pipeline, complete the database dictionary and validation report, and be able
  to explain any part of the work

This is only an example. Your team may divide work differently.

---

# Run Milestone 2

From the project root:

```bash
python milestone_2/main.py
```

or from inside `milestone_2/`:

```bash
python main.py
```

During execution:

- **Yes** = run/re-run the step
- **No** = skip that step and continue

When possible, existing outputs are reused.

After any change to `cleaning.py` or `schema.sql`, answer **Yes** to every
step. A skipped step reuses older outputs. A failed step blocks the steps that
depend on it, and `main.py` then exits with an error.

---

# Important principles

### Missing values are not automatically errors

A missing value may be legitimate if the field is not required for the approved
use case.

### Negative numbers are not automatically invalid

A negative value may represent a return, correction, reversal, or another real
event. Check the data definition before removing it.

### More tables are not automatically better

The goal is a defensible relational design—not the largest possible number of
tables.

### Constraints should reflect meaning

Do not add `NOT NULL`, `UNIQUE`, or `CHECK` constraints merely to demonstrate
syntax. They should protect a real rule in your data.

### SQL should demonstrate understanding

Q1–Q12 are not syntax-copying exercises. Your table names, fields, joins,
filters, aggregates, and interpretations must make sense for your project.

### Do not silently remove large amounts of data

If cleaning removes a substantial portion of the dataset, explain why the
remaining data still supports the approved M1 project.

### M2 should produce the trusted source for M3

Normal Milestone 3 analysis should use the validated SQLite database—not return
to the original Excel file.
