from sklearn.ensemble import IsolationForest
import joblib

def train_anomaly_model(X):
    iso = IsolationForest(
        n_estimators=100,
        contamination=0.02
    )
    iso.fit(X)
    joblib.dump(iso, "models/isolation_model.pkl")
