import pandas as pd
import os

def generate_detailed_sar(row):
    """Converts a single row of data into a professional narrative."""
    # Logic for finding the primary red flag
    reasons = []
    if row['pep_flag'] == 1: reasons.append("Politically Exposed Person (PEP) status")
    if row['international_txn_count'] > 15: reasons.append("high volume of cross-border transfers")
    if row['cash_deposit_ratio'] > 0.8: reasons.append("excessive cash-to-digital ratio indicative of layering")
    if row['geo_change_flag'] == 1: reasons.append("rapid succession of logins from geographically disparate locations")

    narrative = f"""
    INVESTIGATIVE SUMMARY:
    The automated monitoring system flagged Customer {int(row['customer_id'])} with a Risk Score of {row['risk_score']:.2f}.
    The alert was primarily triggered due to {', '.join(reasons) if reasons else 'atypical transaction velocity'}. 
    The customer shows a monthly transaction count of {int(row['monthly_txn_count'])}, with {row['cash_deposit_ratio']:.0%} 
    of activity being cash-based. This behavior is inconsistent with the stated annual income of ${row['annual_income']:,.2f}.
    
    RECOMMENDATION:
    File SAR with FinCEN; initiate enhanced due diligence (EDD) and consider account restriction.
    """
    return narrative

def save_reports(df, threshold=0.85):
    """Filters data and saves individual text reports."""
    os.makedirs("data/reports", exist_ok=True)
    high_risk = df[df["risk_score"] >= threshold]
    
    for _, row in high_risk.iterrows():
        content = f"--- OFFICIAL SAR REPORT ---\nTarget ID: {int(row['customer_id'])}\n"
        content += generate_detailed_sar(row)
        
        with open(f"data/reports/SAR_{int(row['customer_id'])}.txt", "w") as f:
            f.write(content)
    return len(high_risk)