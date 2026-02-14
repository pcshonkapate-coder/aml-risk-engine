import streamlit as st
import pandas as pd
from src.risk_aggregation import calculate_final_risk
from src.sar_generator import generate_detailed_sar, generate_batch_sar_zip # Added zip import

st.set_page_config(page_title="AML Risk Engine", layout="wide")
st.title("🛡️ Continuous AML Risk Monitoring")

uploaded = st.file_uploader("Upload Transaction Dataset (CSV)", type="csv")

if uploaded:
    df = pd.read_csv(uploaded)
    
    with st.spinner('Analyzing risk patterns...'):
        risk_scores = calculate_final_risk(df)
        df["risk_score"] = risk_scores
        df["risk_level"] = pd.qcut(df["risk_score"], 3, labels=["Low", "Medium", "High"])
    
    st.success("Analysis Complete!")
    
    # 1. Summary Metrics for Score > 0.8
    high_risk_df = df[df["risk_score"] >= 0.8]
    col_a, col_b = st.columns(2)
    col_a.metric("High Risk Entities (>0.8)", len(high_risk_df))
    
    # 2. Batch Download Button
    with col_b:
        if not high_risk_df.empty:
            zip_data = generate_batch_sar_zip(df, threshold=0.8)
            st.download_button(
                label="📦 Download All High-Risk SARs (.zip)",
                data=zip_data,
                file_name="Batch_SAR_Reports.zip",
                mime="application/zip",
                help="Download individual text reports for all entities with risk > 0.8"
            )

    # 3. Display Risk Table
    st.subheader("High Risk Alerts")
    st.dataframe(
        df.sort_values("risk_score", ascending=False)
        .style.background_gradient(subset=["risk_score"], cmap="Reds")
    )

    # 4. Individual SAR Preview
    st.divider()
    st.subheader("📝 Individual SAR Narrative Preview")
    if not high_risk_df.empty:
        c1, c2 = st.columns([1, 2])
        with c1:
            selected_id = st.selectbox("Select Customer:", high_risk_df["customer_id"])
            report_data = high_risk_df[high_risk_df["customer_id"] == selected_id].iloc[0]
        with c2:
            narrative = generate_detailed_sar(report_data)
            st.text_area("Narrative", narrative, height=200)
    else:
        st.info("No high-risk entities detected.")