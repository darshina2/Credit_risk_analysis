import pandas as pd
import numpy as np

def load_data(path="data/raw/data.csv"):
    df = pd.read_csv(path)
    return df

def preprocess(df):
    df = df.copy()

    # Fill missing values
    df.fillna(0, inplace=True)

    # Example encoding
    if 'contract_type' in df.columns:
        df = pd.get_dummies(df, columns=['contract_type'], drop_first=True)

    return df