import pandas as pd
import numpy as np

def generate_dataset(n=50000):
    np.random.seed(42)

    data = pd.DataFrame({
        "customer_id": np.arange(n),
        "age": np.random.randint(18, 80, n),
        "country_risk": np.random.randint(1, 5, n),
        "pep_flag": np.random.binomial(1, 0.02, n),
        "annual_income": np.random.normal(50000, 20000, n),
        "avg_txn_amount": np.random.normal(2000, 1000, n),
        "monthly_txn_count": np.random.poisson(30, n),
        "international_txn_count": np.random.poisson(5, n),
        "cash_deposit_ratio": np.random.rand(n),
        "night_txn_ratio": np.random.rand(n),
        "new_beneficiary_flag": np.random.binomial(1, 0.1, n),
        "device_change_flag": np.random.binomial(1, 0.05, n),
        "geo_change_flag": np.random.binomial(1, 0.05, n),
        "previous_sar_flag": np.random.binomial(1, 0.01, n),
    })

    # Synthetic AML label
    data["aml_label"] = (
        (data["pep_flag"] == 1) |
        (data["international_txn_count"] > 20) |
        (data["cash_deposit_ratio"] > 0.9) |
        (data["geo_change_flag"] == 1)
    ).astype(int)

    return data


if __name__ == "__main__":
    df = generate_dataset()
    df.to_csv("data/raw/aml_data.csv", index=False)
