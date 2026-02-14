import streamlit as st
import pandas as pd
from src.risk_aggregation import calculate_final_risk
from src.sar_generator import generate_detailed_sar

st.set_page_config(page_title="AML Risk Engine", layout="wide")
st.title("🛡️ Continuous AML Risk Monitoring")

uploaded = st.file_uploader("Upload Transaction Dataset (CSV)", type="csv")

if uploaded:
    # 1. Load and Process Data
    df = pd.read_csv(uploaded)
    
    with st.spinner('Analyzing risk patterns...'):
        risk_scores = calculate_final_risk(df)
        df["risk_score"] = risk_scores
        df["risk_level"] = pd.qcut(df["risk_score"], 3, labels=["Low", "Medium", "High"])
    
    st.success("Analysis Complete!")
    
    # 2. Display Risk Table
    st.subheader("High Risk Alerts")
    st.dataframe(
        df.sort_values("risk_score", ascending=False)
        .style.background_gradient(subset=["risk_score"], cmap="Reds")
    )

    # 3. SAR Narrative Section (Moved inside the 'if uploaded' block)
    st.divider()
    st.subheader("📝 SAR Narrative Preview")

    # Filter for high-risk users
    high_risk_users = df[df["risk_score"] >= 0.8].sort_values("risk_score", ascending=False)

    if not high_risk_users.empty:
        col1, col2 = st.columns([1, 2])
        
        with col1:
            selected_id = st.selectbox("Select Customer to Review:", high_risk_users["customer_id"])
            report_data = high_risk_users[high_risk_users["customer_id"] == selected_id].iloc[0]
            
            # Action buttons
            st.warning(f"Risk Score: {report_data['risk_score']:.4f}")
            
        with col2:
            # Generate and display the narrative
            narrative_text = generate_detailed_sar(report_data)
            st.text_area(label="Generated Narrative", value=narrative_text, height=300)
            
            # Download Button for the specific report
            st.download_button(
                label="📥 Download Official SAR (.txt)",
                data=narrative_text,
                file_name=f"SAR_Customer_{int(selected_id)}.txt",
                mime="text/plain"
            )
    else:
        st.info("No high-risk entities (Score > 0.8) detected for reporting.")

else:
    st.info("Please upload a CSV file to begin risk analysis.")