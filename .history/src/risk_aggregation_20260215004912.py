import joblib
import numpy as np
from src.feature_engineering import engineer_features
def calculate_final_risk(X):

    xgb_model = joblib.load("models/xgb_model.pkl")
    iso_model = joblib.load("models/isolation_model.pkl")

    xgb_score = xgb_model.predict_proba(X)[:, 1]
    iso_score = -iso_model.decision_function(X)

    final_score = (
        0.6 * xgb_score +
        0.4 * iso_score
    )

    return final_score
