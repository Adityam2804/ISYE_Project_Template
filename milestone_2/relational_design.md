# Milestone 2 Relational Design

<!--
This document explains WHY your final relational database has the structure it
has. Complete it together with your ER diagram and schema.sql.
-->

## Original dataset row meaning

<!--
In 2–4 sentences, explain what one row in milestone_1/dataset.xlsx represents.
If the row mixes information about several entities, say so explicitly.
-->

## Candidate entities

| Entity | What one row would represent | Candidate identifier | Why it should be separate |
|---|---|---|---|
|  |  |  |  |

## Important functional dependencies

<!--
List important relationships of the form:

    determinant -> value(s) determined

Example shape only:
    hospital_id -> hospital_name, state

Use dependencies that actually make sense for your dataset.
-->

| Determinant | Determines | Why this dependency is reasonable |
|---|---|---|
|  |  |  |

## Redundancy and anomalies in the original data

### Repeated information

<!-- What information is repeated across many raw rows? -->

### Update anomaly

<!-- Give one realistic example where repeated data could become inconsistent. -->

### Insertion or deletion concern

<!-- Describe one relevant insertion/deletion issue, if present. -->

## Final relational design

| Table | What one row represents | Primary key | Foreign key(s) | Related table(s) |
|---|---|---|---|---|
|  |  |  |  |  |

## Normalization reasoning

<!--
Explain the major decomposition choices. You do not need a formal proof of every
normal form. Focus on why your design reduces unnecessary repetition and keeps
facts in appropriate tables.
-->

## Constraints used

<!--
Explain important PRIMARY KEY, FOREIGN KEY, NOT NULL, UNIQUE, or CHECK constraints
that you intentionally used in schema.sql.
-->

| Constraint | Table / field(s) | What rule it protects |
|---|---|---|
|  |  |  |

## View design

<!--
Name the SQL view you created in schema.sql. Explain what information it combines
or summarizes and why it is useful.
-->

- View name:
- Purpose:
- Tables used:
- Why this view is useful:

## ER diagram

Submit your ER diagram in this folder as either:

- `er_diagram.png`, or
- `er_diagram.pdf`

The diagram should show entities/tables, important attributes, primary keys,
foreign keys, relationships, and cardinalities.
