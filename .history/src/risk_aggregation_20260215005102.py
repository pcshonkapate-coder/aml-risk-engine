import joblib
import pandas as pd
from src.feature_engineering import engineer_features

def calculate_final_risk(df):
    # 1. Apply feature engineering to create the missing columns
    df_processed = engineer_features(df.copy())
    
    # 2. Drop columns the model wasn't trained on
    # We use errors='ignore' in case 'aml_label' isn't in the uploaded file
    X = df_processed.drop(["aml_label", "customer_id"], axis=1, errors='ignore')

    xgb_model = joblib.load("models/xgb_model.pkl")
    iso_model = joblib.load("models/isolation_model.pkl")

    # 3. Predict
    xgb_score = xgb_model.predict_proba(X)[:, 1]
    iso_score = -iso_model.decision_function(X)

    final_score = (0.6 * xgb_score + 0.4 * iso_score)
    return final_score