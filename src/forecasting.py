import pandas as pd

def forecast(df):
    df = df.copy()
    df['date'] = pd.to_datetime(df['date'])

    monthly = df.resample('M', on='date')['payment_amount'].sum()

    # Simple moving average
    forecast = monthly.rolling(window=3).mean()

    return forecast