import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from src.risk_aggregation import calculate_final_risk
from src.sar_generator import generate_detailed_sar, generate_batch_sar_zip
from src.explainability import get_risk_factors
from src.drift_monitoring import detect_drift
from src.feedback_handler import save_feedback

st.set_page_config(page_title="AML AI Command Center", layout="wide")
st.title("🛡️ AML AI Risk & Network Command Center")

uploaded = st.file_uploader("Upload Transaction Dataset", type="csv")

if uploaded:
    df = pd.read_csv(uploaded)
    
    # --- STEP 1: DRIFT MONITORING (Enterprise Health) ---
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
    
    high_risk_df = df[df["risk_score"] >= 0.6].sort_values("risk_score", ascending=False)

    # --- STEP 3: SUMMARY METRICS ---
    m1, m2, m3 = st.columns(3)
    m1.metric("Total Customers", len(df))
    m2.metric("High Risk Alerts", len(high_risk_df), delta_color="inverse")
    
    with m3:
        if not high_risk_df.empty:
            zip_data = generate_batch_sar_zip(df)
            st.download_button("📦 Export All SARs (.zip)", zip_data, "SAR_Batch.zip")

    # --- STEP 4: MAIN ALERTS TABLE ---
    st.subheader("🚩 Active High-Risk Alerts")
    st.dataframe(
        high_risk_df.style.background_gradient(cmap="Reds", subset=["risk_score"]), 
        use_container_width=True
    )

    # --- STEP 5: DEEP-DIVE INVESTIGATION (The "Why" + Feedback) ---
    st.divider()
    if not high_risk_df.empty:
        st.subheader("🔍 Deep-Dive Investigative View")
        selected_id = st.selectbox("Select Customer to Investigate:", high_risk_df["customer_id"])
        
        # Split into two main columns
        col_left, col_right = st.columns([1, 1])
        row_data = high_risk_df[high_risk_df["customer_id"] == selected_id].iloc[0]

        with col_left:
            st.write("### 📝 Case Narrative")
            st.info(generate_detailed_sar(row_data))
            
            st.write("---")
            st.write("### ⚖️ Investigator Decision (Human-in-the-Loop)")
            btn1, btn2 = st.columns(2)
            
            if btn1.button("✅ Confirm Fraud", use_container_width=True):
                save_feedback(selected_id, 1)
                st.success(f"Customer {selected_id} confirmed. Pattern added to training queue.")

            if btn2.button("❌ Dismiss Alert", use_container_width=True):
                save_feedback(selected_id, 0)
                st.warning(f"Customer {selected_id} dismissed. Marked as False Positive.")
        
        with col_right:
            st.write("### 📊 Risk Factor Contribution (SHAP)")
            # We pass the full row as a DataFrame to get_risk_factors
            single_row_df = high_risk_df[high_risk_df["customer_id"] == selected_id]
            factors = get_risk_factors(single_row_df)
            
            # Display bar chart of factors
            st.bar_chart(factors.set_index("Feature"))
            
            with st.expander("View Raw Feature Impact"):
                st.table(factors)
    
    st.success("System Operational: Monitoring Active")
else:
    st.info("Please upload a transaction CSV to begin.")