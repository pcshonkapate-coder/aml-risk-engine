import streamlit as st
import pandas as pd
from src.risk_aggregation import calculate_final_risk

st.set_page_config(page_title="AML Risk Engine", layout="wide")
st.title("🛡️ Continuous AML Risk Monitoring")

uploaded = st.file_uploader("Upload Transaction Dataset (CSV)", type="csv")

if uploaded:
    # Read the data
    df = pd.read_csv(uploaded)
    
    with st.spinner('Analyzing risk patterns...'):
        # Calculate scores (this now handles feature engineering internally)
        risk_scores = calculate_final_risk(df)
        df["risk_score"] = risk_scores
        
        # Add a visual risk rating
        df["risk_level"] = pd.qcut(df["risk_score"], 3, labels=["Low", "Medium", "High"])
    
    st.success("Analysis Complete!")
    
    # Show high-risk alerts first
    st.subheader("High Risk Alerts")
    st.dataframe(
        df.sort_values("risk_score", ascending=False)
        .style.background_gradient(subset=["risk_score"], cmap="Reds")
    )