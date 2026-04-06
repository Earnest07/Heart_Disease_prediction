import pandas as pd
import joblib
import shap
from sklearn.model_selection import train_test_split
import numpy as np

class HeartDiseaseExplainer:
    """
    Manages model loading and SHAP value generation for explainability (P5).
    """
    def __init__(self, model_path, data_path):
        print("[1/3] Initializing XAI Explainer...")
        
        self.model = joblib.load(model_path)
        print("✓ Model loaded successfully.")
        
        self.df = pd.read_csv(data_path)
        
        self.X = self.df.drop(['num', 'id'], axis=1) 
        self.y = self.df['num']
        self.feature_names = self.X.columns.tolist()

        _, self.X_background, _, _ = train_test_split(
            self.X, self.y, test_size=0.1, random_state=42
        )
        print("✓ Background data prepared.")

        self.explainer = shap.KernelExplainer(self.model.predict_proba, self.X_background)
        print("✓ SHAP KernelExplainer initialized (P5).")

    def explain_patient_risk(self, patient_features: pd.DataFrame):
        """Calculates SHAP values for a single patient feature vector."""
        if patient_features.shape[0] != 1:
            raise ValueError("Input must be a single row (DataFrame) of features.")
        
        shap_values_list = self.explainer.shap_values(patient_features)
        
        shap_values_risk = shap_values_list[1]
        
        print(f"\nSHAP values calculated for {len(shap_values_risk[0])} features.")
        return shap_values_risk[0]

if __name__ == '__main__':
    MODEL_PATH = 'heart_disease_model.pkl'
    DATA_PATH = 'heart_disease_preprocessed.csv' 
    
    try:
        explainer = HeartDiseaseExplainer(model_path=MODEL_PATH, data_path=DATA_PATH)
        
        sample_patient = explainer.X.iloc[[50]] 
        
        explanation_array = explainer.explain_patient_risk(sample_patient)
        
        explanation_df = pd.DataFrame({
            'Feature': explainer.feature_names,
            'SHAP Value': explanation_array
        }).sort_values(by='SHAP Value', ascending=False)
        
        print("\n--- Feature Contributions (SHAP Values) ---")
        print(explanation_df)
        
    except FileNotFoundError:
        print("\nFATAL ERROR: Required model or data files not found.")
        print("Ensure 'heart_disease_model.pkl' and 'heart_disease_preprocessed.csv' exist.")
