# Milestone 2 Validation Report

<!--
Use the generated JSON outputs and your SQL results to explain whether the
cleaned relational database is technically trustworthy and ready for M3.
Do not simply write PASS/FAIL; interpret important evidence.
-->

## Clean-data validation

- Validation passed:
- Raw rows:
- Clean rows:
- Rows removed:
- Percent removed:
- Remaining exact duplicates:

### Remaining missing values

<!--
List important missing values that remain and explain whether they are
acceptable for the approved project.
-->

## Final relational tables

| Table | What one row represents | Row count | Primary key | Important foreign key(s) |
|---|---|---:|---|---|
|  |  |  |  |  |

## Database integrity

- Validation passed:
- Number of tables:
- Foreign-key violations:
- Empty tables:

### Constraint / relationship observations

<!--
Summarize anything important you learned when checking PK/FK relationships,
uniqueness, required values, or other constraints.
-->

## Required SQL results

### Part A — Database integrity

| Query | Requirement | Passed? | Important result / interpretation |
|---|---|---|---|
| Q1 | Table row counts | | |
| Q2 | Primary-key uniqueness | | |
| Q3 | Foreign-key / orphan check | | |
| Q4 | Project-specific integrity check | | |

### Part B — Core relational SQL

| Query | Requirement | Passed? | Important result / interpretation |
|---|---|---|---|
| Q5 | INNER JOIN | | |
| Q6 | LEFT JOIN | | |
| Q7 | Filtering + NULL logic | | |
| Q8 | GROUP BY + aggregate | | |
| Q9 | HAVING | | |

### Part C — Advanced / project-specific SQL

| Query | Requirement | Passed? | Important result / interpretation |
|---|---|---|---|
| Q10 | Subquery | | |
| Q11 | UNION / INTERSECT / EXCEPT | | |
| Q12 | Query a VIEW | | |

## Connection to the Milestone 1 decision

<!--
Identify at least two Q8-Q12 queries that are meaningfully connected to the
approved stakeholder or recurring decision. Explain that connection briefly.
-->

- Query:
  - Connection:
- Query:
  - Connection:

## Ready for Milestone 3?

<!--
In 3–5 sentences, state whether project.db is trustworthy enough to become the
primary data source for M3 analysis. Mention any remaining limitations that M3
must respect.
-->
