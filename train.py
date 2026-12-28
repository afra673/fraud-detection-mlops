import os
import joblib
import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split

data = pd.read_csv("data/creditcard.csv")
X = data.drop(columns=["Class", "Time"], errors="ignore")
y = data["Class"].astype(int)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("fraud-detection")

with mlflow.start_run():
    params = {"n_estimators": 100, "max_depth": 12,
              "class_weight": "balanced", "random_state": 42}
    model = RandomForestClassifier(n_jobs=-1, **params)
    model.fit(X_train, y_train)

    pred = model.predict(X_test)
    prob = model.predict_proba(X_test)[:, 1]
    metrics = {"precision": precision_score(y_test, pred),
               "recall": recall_score(y_test, pred),
               "f1": f1_score(y_test, pred),
               "pr_auc": average_precision_score(y_test, prob)}

    mlflow.log_params(params)
    mlflow.log_metrics(metrics)
    mlflow.sklearn.log_model(model, name="model",
                             registered_model_name="fraud-model",
                             serialization_format="cloudpickle")

os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/fraud_model.joblib", compress=3)
print(metrics)