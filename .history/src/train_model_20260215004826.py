import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
from src.feature_engineering import engineer_features

df = pd.read_csv("data/raw/aml_data.csv")
df = engineer_features(df)

X = df.drop(["aml_label", "customer_id"], axis=1)
y = df["aml_label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = xgb.XGBClassifier(
    n_estimators=200,
    max_depth=6,
    learning_rate=0.05
)

model.fit(X_train, y_train)

print(classification_report(y_test, model.predict(X_test)))

joblib.dump(model, "models/xgb_model.pkl")
