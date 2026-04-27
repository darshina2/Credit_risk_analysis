import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score
from xgboost import XGBClassifier
import joblib

from data_pipeline import load_data, preprocess
from features import create_features

def train():
    df = load_data()
    df = preprocess(df)
    df = create_features(df)

    target = "default"
    X = df.drop(columns=[target])
    y = df[target]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = XGBClassifier(use_label_encoder=False, eval_metric='logloss')
    model.fit(X_train, y_train)

    preds = model.predict_proba(X_test)[:, 1]
    score = roc_auc_score(y_test, preds)

    print(f"ROC-AUC: {score}")

    joblib.dump(model, "models/xgboost_model.pkl")

if __name__ == "__main__":
    train()