import pandas as pd
import numpy as np

def engineer_features(df):

    df["income_txn_ratio"] = df["avg_txn_amount"] / (df["annual_income"] + 1)
    df["txn_spike_score"] = (
        df["monthly_txn_count"] - df["monthly_txn_count"].mean()
    ) / df["monthly_txn_count"].std()

    df["behavior_risk"] = (
        df["device_change_flag"] +
        df["geo_change_flag"] +
        df["new_beneficiary_flag"]
    )

    return df
