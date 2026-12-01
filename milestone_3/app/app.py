"""INSTRUCTOR-PROVIDED M3 Streamlit shell. M4 is for interactive design."""
from pathlib import Path
import json

import pandas as pd
import streamlit as st

M3_DIR = Path(__file__).resolve().parents[1]
ANALYSIS_DIR = M3_DIR / "outputs" / "analysis"
DECISION_DIR = M3_DIR / "outputs" / "decision"

st.set_page_config(page_title="ISE 2530 — Decision Support", layout="wide")
st.title("Milestone 3 — Decision Support Preview")
st.caption("Static summary provided by the instructor. Interactive design belongs in Milestone 4.")
summary_path = ANALYSIS_DIR / "analysis_summary.json"
metrics_path = ANALYSIS_DIR / "entity_metrics.csv"
recommendations_path = DECISION_DIR / "recommendations.csv"

if not summary_path.exists() or not metrics_path.exists():
    st.info("First run python milestone_3/main.py to generate the analysis outputs.")
    st.stop()

summary = json.loads(summary_path.read_text(encoding="utf-8"))
headlines = summary.get("headline_metrics", {})
columns = st.columns(3)
columns[0].metric("Analysis rows", headlines.get("analysis_rows", "—"))
columns[1].metric("Decision objects", headlines.get("decision_object_count", "—"))
columns[2].metric("Database fields", headlines.get("analysis_columns", "—"))

st.subheader("Decision measures")
st.dataframe(pd.read_csv(metrics_path).head(100), use_container_width=True, hide_index=True)

st.subheader("Model recommendations")
if recommendations_path.exists():
    st.dataframe(pd.read_csv(recommendations_path).head(100), use_container_width=True, hide_index=True)
else:
    st.info("Recommendations appear after you run the decision-model steps.")
