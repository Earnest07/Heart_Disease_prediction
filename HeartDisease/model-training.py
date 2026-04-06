import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib
import json

df = pd.read_csv('heart_disease_preprocessed.csv')

X = df.drop(['num', 'id'], axis=1) 
y = (df['num'] > 0).astype(int) 

feature_names = X.columns.tolist()
with open('feature_names.json', 'w') as f:
    json.dump(feature_names, f)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = XGBClassifier(
    n_estimators=100,
    max_depth=5,
    learning_rate=0.1,
    random_state=42,
    eval_metric='logloss'
)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)
y_pred_proba = model.predict_proba(X_test)

print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=['No Disease', 'Disease']))

joblib.dump(model, 'heart_disease_model.pkl')
print("\nModel saved as 'heart_disease_model.pkl'")

feature_stats = {
    'means': X_train.mean().to_dict(),
    'stds': X_train.std().to_dict(),
    'disease_means': X_train[y_train == 1].mean().to_dict(),
    'no_disease_means': X_train[y_train == 0].mean().to_dict()
}

with open('feature_stats.json', 'w') as f:
    json.dump(feature_stats, f)
