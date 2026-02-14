import joblib
import pandas as pd
from src.feature_engineering import engineer_features

def calculate_final_risk(df):
    model = joblib.load("models/xgb_model.pkl")
    
    # 1. Transform raw 14 cols into 17 engineered cols
    df_engineered = engineer_features(df)
    
    # 2. Match column order exactly
    expected_features = model.get_booster().feature_names
    X = df_engineered[expected_features]
    
    # 3. Predict probability
    return model.predict_proba(X)[:, 1]