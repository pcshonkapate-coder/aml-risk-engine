import pandas as pd
import os
import io
import zipfile

def generate_detailed_sar(row):
    """Converts a single row of data into a professional narrative."""
    reasons = []
    if row['pep_flag'] == 1: reasons.append("Politically Exposed Person (PEP) status")
    if row.get('international_txn_count', 0) > 15: reasons.append("high volume of cross-border transfers")
    if row.get('cash_deposit_ratio', 0) > 0.8: reasons.append("excessive cash-to-digital ratio indicative of layering")
    if row.get('geo_change_flag', 0) == 1: reasons.append("rapid succession of logins from disparate locations")

    narrative = f"""
    INVESTIGATIVE SUMMARY:
    The automated monitoring system flagged Customer {int(row['customer_id'])} with a Risk Score of {row['risk_score']:.4f}.
    The alert was primarily triggered due to {', '.join(reasons) if reasons else 'atypical transaction velocity'}. 
    The customer shows a monthly transaction count of {int(row.get('monthly_txn_count', 0))}, with {row.get('cash_deposit_ratio', 0):.0%} 
    of activity being cash-based.
    
    RECOMMENDATION:
    File SAR with FinCEN; initiate enhanced due diligence (EDD).
    """
    return narrative

def generate_batch_sar_zip(df, threshold=0.8):
    """Creates a ZIP file containing text reports for all customers above threshold."""
    high_risk = df[df["risk_score"] >= threshold]
    
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
        for _, row in high_risk.iterrows():
            content = f"--- OFFICIAL SAR REPORT ---\nTarget ID: {int(row['customer_id'])}\n"
            content += generate_detailed_sar(row)
            # Add file to zip
            zip_file.writestr(f"SAR_Customer_{int(row['customer_id'])}.txt", content)
    
    return zip_buffer.getvalue()