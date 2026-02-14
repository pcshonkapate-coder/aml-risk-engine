import shap
import joblib
import pandas as pd

def get_risk_factors(row_df):
    """Calculates SHAP values to explain a specific risk score."""
    model = joblib.load("models/xgb_model.pkl")
    # Remove non-feature columns
    X = row_df.drop(["aml_label", "customer_id", "risk_score", "risk_level"], axis=1, errors='ignore')
    
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(X)
    
    # Create a simple importance list
    factors = pd.DataFrame({
        "Feature": X.columns,
        "Impact": shap_values[0]
    }).sort_values("Impact", ascending=False)
    
    return factors