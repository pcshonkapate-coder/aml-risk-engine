import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
import os
from src.feature_engineering import engineer_features

def load_data_with_feedback():
    """Loads base data and overrides labels with investigator feedback."""
    # 1. Load original data
    raw_path = "data/raw/aml_data.csv"
    df = pd.read_csv(raw_path)
    
    # 2. Check for human feedback
    feedback_path = "data/feedback/feedback.csv"
    if os.path.exists(feedback_path):
        feedback_df = pd.read_csv(feedback_path)
        
        # Take the latest feedback for each customer to avoid conflicts
        feedback_df = feedback_df.drop_duplicates(subset="customer_id", keep="last")
        
        # Apply investigator overrides
        for _, row in feedback_df.iterrows():
            cust_id = row['customer_id']
            new_label = row['manual_label']
            df.loc[df['customer_id'] == cust_id, 'aml_label'] = new_label
            
        print(f"✅ Integrated {len(feedback_df)} human feedback points.")
    else:
        print("ℹ️ No feedback found. Using baseline labels.")
    
    return df

def train_model():
    # Load and process
    df = load_data_with_feedback()
    df = engineer_features(df)

    # Setup Features/Target
    X = df.drop(["aml_label", "customer_id"], axis=1)
    y = df["aml_label"]

    # Split (using stratify because AML labels are usually imbalanced)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Train (XGBoost)
    model = xgb.XGBClassifier(
        n_estimators=200,
        max_depth=6,
        learning_rate=0.05,
        use_label_encoder=False,
        eval_metric='logloss'
    )

    model.fit(X_train, y_train)

    # Report performance
    print("\n--- Training Report ---")
    print(classification_report(y_test, model.predict(X_test)))

    # Persist model
    os.makedirs("models", exist_ok=True)
    joblib.dump(model, "models/xgb_model.pkl")
    print("✅ Model successfully updated and saved to models/xgb_model.pkl")

if __name__ == "__main__":
    train_model()