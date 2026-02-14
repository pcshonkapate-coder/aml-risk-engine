import shap
import joblib

def generate_shap_values(X):
    model = joblib.load("models/xgb_model.pkl")
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(X)
    return shap_values
