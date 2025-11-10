# src/train.py
import os
import pandas as pd
import mlflow
import mlflow.sklearn
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# 1. Load dataset
DATA_PATH = "data/iris.csv"
df = pd.read_csv(DATA_PATH)
X = df.iloc[:, :-1]
y = df.iloc[:, -1]

# 2. Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Train model and log with MLflow
with mlflow.start_run():
    params = {"n_estimators": 100, "random_state": 42}
    mlflow.log_params(params)

    model = RandomForestClassifier(**params)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)
    mlflow.log_metric("accuracy", acc)

    os.makedirs("models", exist_ok=True)
    model_path = "models/rf_iris.joblib"
    joblib.dump(model, model_path)
    mlflow.log_artifact(model_path, artifact_path="model")

    print("✅ Training complete! Accuracy:", acc)
    print("Model saved at:", model_path)
