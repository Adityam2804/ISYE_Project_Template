-- ============================================================
-- Milestone 2 Required SQL Work
-- ============================================================
--
-- STUDENT FILE — MAJOR MILESTONE 2 DELIVERABLE
--
-- Complete Q1-Q12 using YOUR final relational database.
--
-- IMPORTANT FOR THE PROVIDED RUNNER:
-- - Keep the numbered Q1-Q12 heading comments.
-- - Put exactly ONE executable SQL statement under each question.
-- - End every SQL statement with a semicolon.
-- - Do not place a second SQL statement under the same Q number.
--
-- Q1-Q4 focus on database integrity.
-- Q5-Q9 exercise core relational SQL.
-- Q10-Q12 exercise advanced/project-specific SQL.
--
-- At least TWO of Q8-Q12 must be meaningfully connected to the
-- stakeholder / recurring decision approved in Milestone 1.
-- ============================================================


-- ============================================================
-- PART A — DATABASE INTEGRITY
-- ============================================================

-- Q1. Show the row count for each major table.
--
-- TASK:
-- Return one result containing counts for all major project tables.
--
-- Helpful pattern:
-- SELECT 'table_a' AS table_name, COUNT(*) AS row_count FROM table_a
-- UNION ALL
-- SELECT 'table_b', COUNT(*) FROM table_b;
--
-- STUDENT SQL BELOW:



-- Q2. Check primary-key uniqueness for one important table.
--
-- TASK:
-- Return identifiers that appear more than once. A correct result may
-- return ZERO rows.
--
-- Helpful pattern:
-- SELECT entity_id, COUNT(*) AS occurrence_count
-- FROM entities
-- GROUP BY entity_id
-- HAVING COUNT(*) > 1;
--
-- STUDENT SQL BELOW:



-- Q3. Check for orphan foreign-key records.
--
-- TASK:
-- Choose an important parent-child relationship and return child rows
-- whose parent does not exist. A correct result may return ZERO rows.
--
-- Helpful pattern:
-- SELECT c.parent_id
-- FROM child_table AS c
-- LEFT JOIN parent_table AS p
--     ON c.parent_id = p.parent_id
-- WHERE p.parent_id IS NULL;
--
-- STUDENT SQL BELOW:



-- Q4. Write a project-specific required-value or integrity check.
--
-- TASK:
-- Check one additional condition that matters for YOUR database.
-- Examples include a required value, impossible range, invalid category,
-- duplicate combination, or another defensible rule.
-- A correct result may return ZERO rows.
--
-- STUDENT SQL BELOW:



-- ============================================================
-- PART B — CORE RELATIONAL SQL
-- ============================================================

-- Q5. Use an INNER JOIN to return a meaningful relational result.
--
-- TASK:
-- Join at least two project tables through a valid relationship and
-- return useful columns from both sides of the relationship.
--
-- STUDENT SQL BELOW:



-- Q6. Use a LEFT JOIN to investigate unmatched or missing relationships.
--
-- TASK:
-- Use LEFT JOIN in a way that preserves all rows from one side. The
-- result should help reveal unmatched records, missing related detail,
-- or another meaningful project condition.
--
-- STUDENT SQL BELOW:



-- Q7. Use filtering with multiple conditions and NULL logic.
--
-- TASK:
-- Write a query using a meaningful combination of WHERE conditions.
-- Include IS NULL or IS NOT NULL where appropriate for your project.
-- The conditions should have an interpretable purpose.
--
-- STUDENT SQL BELOW:



-- Q8. Use GROUP BY and aggregate functions to produce a useful summary.
--
-- TASK:
-- Use GROUP BY with one or more of COUNT, SUM, AVG, MIN, or MAX.
-- Prefer a summary that is relevant to understanding your M1 problem.
--
-- STUDENT SQL BELOW:



-- Q9. Use HAVING to filter grouped results.
--
-- TASK:
-- Build on aggregation by using HAVING to retain groups that satisfy a
-- meaningful aggregate condition.
--
-- STUDENT SQL BELOW:



-- ============================================================
-- PART C — ADVANCED / PROJECT-SPECIFIC SQL
-- ============================================================

-- Q10. Use a subquery to answer a meaningful question.
--
-- TASK:
-- Use a subquery in WHERE, FROM, or another appropriate location.
-- The subquery should contribute meaningfully to the result rather than
-- being added only to demonstrate syntax.
--
-- STUDENT SQL BELOW:



-- Q11. Use a set operation: UNION, INTERSECT, or EXCEPT.
--
-- TASK:
-- Combine or compare compatible result sets using a meaningful set
-- operation. Choose the operation that makes sense for your data.
--
-- STUDENT SQL BELOW:



-- Q12. Query the project VIEW created in schema.sql.
--
-- TASK:
-- Use the view you defined in schema.sql and return a result that shows
-- why the view is useful. You may filter, sort, or aggregate the view,
-- but this Q number must contain one executable SQL statement.
--
-- STUDENT SQL BELOW:
