import joblib
import pandas as pd
from sklearn.metrics import classification_report

def evaluate(model_path, X_test, y_test):
    model = joblib.load(model_path)
    preds = model.predict(X_test)

    print(classification_report(y_test, preds))