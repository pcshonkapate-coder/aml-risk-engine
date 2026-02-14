import pandas as pd
import os

def generate_sar_reports(df, threshold=0.8):
    """Generates SAR text files for entities above the risk threshold."""
    # Ensure the reports directory exists
    os.makedirs("data/reports", exist_ok=True)
    
    # Filter for high-risk individuals
    high_risk_entities = df[df["risk_score"] >= threshold]
    
    for _, row in high_risk_entities.iterrows():
        report_content = f"""
        SUSPICIOUS ACTIVITY REPORT (SAR)
        --------------------------------
        Target Customer ID: {int(row['customer_id'])}
        Risk Score: {row['risk_score']:.4f}
        Risk Level: HIGH
        
        RED FLAG INDICATORS:
        - PEP Status: {'Yes' if row['pep_flag'] == 1 else 'No'}
        - International Transactions: {row['international_txn_count']}
        - Cash Deposit Ratio: {row['cash_deposit_ratio']:.2%}
        - Geographic Change: {'Yes' if row['geo_change_flag'] == 1 else 'No'}
        
        SUMMARY:
        The automated AML engine has flagged this account due to 
        atypical transaction behavior and/or high-risk demographic 
        attributes. Manual review is recommended.
        --------------------------------
        """
        
        file_name = f"data/reports/SAR_Customer_{int(row['customer_id'])}.txt"
        with open(file_name, "w") as f:
            f.write(report_content)
            
    return len(high_risk_entities)

if __name__ == "__main__":
    # Test run
    try:
        df = pd.read_csv("data/processed/scored_data.csv") # Assuming you save scores here
        count = generate_sar_reports(df)
        print(f"✅ Generated {count} SAR reports in data/reports/")
    except FileNotFoundError:
        print("❌ Error: No scored data found. Run the pipeline first.")