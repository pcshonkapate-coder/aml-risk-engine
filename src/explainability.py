import shap
import joblib
import pandas as pd
from src.feature_engineering import engineer_features

def get_risk_factors(row_df):
    model = joblib.load("models/xgb_model.pkl")
    
    # IMPORTANT: You must engineer features so 14 becomes 17!
    engineered_df = engineer_features(row_df)
    
    # Get the exact feature names the model was trained on
    expected_features = model.get_booster().feature_names
    
    # Select only those features in the correct order
    X = engineered_df[expected_features]
    
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(X)
    
    factors = pd.DataFrame({
        "Feature": expected_features,
        "Impact": shap_values[0]
    }).sort_values("Impact", ascending=False)
    
    return factors