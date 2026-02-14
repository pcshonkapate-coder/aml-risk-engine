import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from src.risk_aggregation import calculate_final_risk
from src.sar_generator import generate_detailed_sar, generate_batch_sar_zip
from src.explainability import get_risk_factors
from src.drift_monitoring import detect_drift

st.set_page_config(page_title="AML AI Command Center", layout="wide")
st.title("🛡️ AML AI Risk & Network Command Center")

uploaded = st.file_uploader("Upload Transaction Dataset", type="csv")

if uploaded:
    df = pd.read_csv(uploaded)
    
    # --- STEP 1: DRIFT MONITORING ---
    drift_status = detect_drift(df)
    if drift_status:
        with st.expander("📊 Data Health & Drift Report"):
            cols = st.columns(len(drift_status))
            for i, (feat, status) in enumerate(drift_status.items()):
                cols[i].metric(feat, status)

    # --- STEP 2: RISK SCORING ---
    with st.spinner('Calculating Neural Risk Scores...'):
        df["risk_score"] = calculate_final_risk(df)
        df["risk_level"] = pd.qcut(df["risk_score"], 3, labels=["Low", "Medium", "High"])
    
    high_risk_df = df[df["risk_score"] >= 0.8].sort_values("risk_score", ascending=False)

    # --- STEP 3: SUMMARY METRICS ---
    m1, m2, m3 = st.columns(3)
    m1.metric("Total Customers", len(df))
    m2.metric("High Risk Alerts", len(high_risk_df), delta_color="inverse")
    
    with m3:
        if not high_risk_df.empty:
            st.download_button("📦 Export All SARs (.zip)", generate_batch_sar_zip(df), "SAR_Batch.zip")

    # --- STEP 4: MAIN ALERTS TABLE ---
    st.subheader("🚩 Active High-Risk Alerts")
    st.dataframe(high_risk_df.style.background_gradient(cmap="Reds", subset=["risk_score"]), use_container_width=True)

    # --- STEP 5: INVESTIGATOR VIEW (The "Why") ---
    st.divider()
    if not high_risk_df.empty:
        st.subheader("🔍 Deep-Dive Investigative View")
        selected_id = st.selectbox("Select Customer to Investigate:", high_risk_df["customer_id"])
        
        c1, c2 = st.columns([1, 1])
        row_data = high_risk_df[high_risk_df["customer_id"] == selected_id]

        with c1:
            st.write("**Narrative Summary**")
            st.info(generate_detailed_sar(row_data.iloc[0]))
        
        with c2:
            st.write("**Risk Factor Contribution (SHAP)**")
            factors = get_risk_factors(row_data)
            st.bar_chart(factors.set_index("Feature"))
    
    st.success("System Operational: Monitoring Active")