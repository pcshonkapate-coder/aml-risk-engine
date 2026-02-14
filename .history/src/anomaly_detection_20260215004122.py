from sklearn.ensemble import IsolationForest
import joblib
import pandas as pd
from feature_engineering import engineer_features

def train_anomaly_model(X):
    iso = IsolationForest(
        n_estimators=100,
        contamination=0.02,
        random_state=42
    )
    iso.fit(X)
    joblib.dump(iso, "models/isolation_model.pkl")
    print("✅ Isolation Forest model saved to models/")

if __name__ == "__main__":
    # Load and prep data just like train_model.py
    df = pd.read_csv("data/raw/aml_data.csv")
    df = engineer_features(df)
    X = df.drop(["aml_label", "customer_id"], axis=1)
    train_anomaly_model(X)