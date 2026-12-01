-- ============================================================
-- Milestone 2 Relational Schema
-- ============================================================
--
-- STUDENT FILE — MAJOR MILESTONE 2 DELIVERABLE
--
-- Translate your ER / relational design into SQLite.
-- You do NOT write Python database-creation code. src/database.py
-- reads and executes this file for you.
--
-- BEFORE WRITING THIS FILE:
-- 1. Review Milestone 1 feasibility_preview.md.
-- 2. Complete the main reasoning in relational_design.md.
-- 3. Identify entities, primary keys, foreign keys, and cardinalities.
-- 4. Identify important functional dependencies and repeated information.
-- 5. Make sure table names exactly match the dictionary returned by
--    split_into_tables().
--
-- EXPECTATION:
-- Your design should normally contain at least THREE meaningful related
-- tables. A simpler design may be acceptable only when it is genuinely
-- appropriate and discussed with the instructor.
--
-- SQLite types commonly used:
--   TEXT       names, identifiers, categories, ISO date strings
--   INTEGER    counts, whole numbers, integer IDs
--   REAL       decimal numeric values
--
-- Use constraints when they represent real rules:
--   PRIMARY KEY
--   FOREIGN KEY
--   NOT NULL
--   UNIQUE
--   CHECK
--
-- Do not add constraints only to demonstrate syntax.
-- Do not store every field as TEXT without a reason.
-- ============================================================

PRAGMA foreign_keys = ON;


-- ============================================================
-- STUDENT TASK 3A — Entity / parent table
-- ============================================================
--
-- Example SHAPE only:
--
-- CREATE TABLE entities (
--     entity_id TEXT PRIMARY KEY,
--     entity_name TEXT NOT NULL,
--     category TEXT
-- );
--
-- Replace with YOUR table.

-- STUDENT SQL HERE



-- ============================================================
-- STUDENT TASK 3B — Second meaningful table
-- ============================================================
--
-- Example SHAPE only:
--
-- CREATE TABLE events (
--     event_id TEXT PRIMARY KEY,
--     entity_id TEXT NOT NULL,
--     event_date TEXT,
--     numeric_value REAL,
--
--     FOREIGN KEY (entity_id)
--         REFERENCES entities(entity_id)
-- );
--
-- Replace with YOUR table.

-- STUDENT SQL HERE



-- ============================================================
-- STUDENT TASK 3C — Third meaningful table
-- ============================================================
--
-- This may be another entity table, transaction/detail table,
-- relationship table, measure table, location table, etc.
-- It should exist because it improves the relational design,
-- not merely because three tables are requested.

-- STUDENT SQL HERE



-- ============================================================
-- STUDENT TASK 3D — Additional tables if appropriate
-- ============================================================
--
-- Add any additional CREATE TABLE statements below.
-- More tables are not automatically better.

-- OPTIONAL ADDITIONAL STUDENT SQL HERE



-- ============================================================
-- STUDENT TASK 3E — Create at least one useful VIEW
-- ============================================================
--
-- The view should combine or organize information in a way that is
-- useful for querying the database. You will query this view in Q12.
--
-- Example SHAPE only:
--
-- CREATE VIEW entity_event_summary AS
-- SELECT
--     e.entity_id,
--     e.entity_name,
--     COUNT(v.event_id) AS event_count
-- FROM entities AS e
-- LEFT JOIN events AS v
--     ON e.entity_id = v.entity_id
-- GROUP BY e.entity_id, e.entity_name;
--
-- Replace with YOUR project-specific view.

-- STUDENT SQL HERE
