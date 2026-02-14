import streamlit as st
import pandas as pd
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.risk_aggregation import calculate_final_risk

st.title("Continuous AML Risk Monitoring Dashboard")

uploaded = st.file_uploader("Upload transaction dataset")

if uploaded:
    df = pd.read_csv(uploaded)
    risk_scores = calculate_final_risk(df)
    df["risk_score"] = risk_scores
    st.dataframe(df.sort_values("risk_score", ascending=False))
