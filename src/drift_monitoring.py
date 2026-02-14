from scipy.stats import ks_2samp
import pandas as pd

def detect_drift(current_df, baseline_path="data/raw/aml_data.csv"):
    try:
        baseline = pd.read_csv(baseline_path)
        numerical_cols = ["annual_income", "avg_txn_amount", "monthly_txn_count"]
        drift_report = {}
        
        for col in numerical_cols:
            stat, p_value = ks_2samp(baseline[col], current_df[col])
            drift_report[col] = "⚠️ Drift Detected" if p_value < 0.05 else "✅ Stable"
        return drift_report
    except:
        return None