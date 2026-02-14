import pandas as pd
import os

FEEDBACK_PATH = "data/feedback/feedback.csv"

def save_feedback(customer_id, label):
    os.makedirs("data/feedback", exist_ok=True)
    new_data = pd.DataFrame([[customer_id, label]], columns=["customer_id", "manual_label"])
    if not os.path.exists(FEEDBACK_PATH):
        new_data.to_csv(FEEDBACK_PATH, index=False)
    else:
        new_data.to_csv(FEEDBACK_PATH, mode='a', header=False, index=False)