import streamlit as st
import pandas as pd
import joblib

st.title("Receivables Risk Dashboard")

model = joblib.load("models/xgboost_model.pkl")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    preds = model.predict_proba(df)[:, 1]
    df['risk_score'] = preds

    st.write("### Risk Distribution")
    st.bar_chart(df['risk_score'])

    st.write("### High Risk Customers")
    st.write(df[df['risk_score'] > 0.7])