import pandas as pd

def create_features(df):
    df = df.copy()

    # Feature Engineering
    df['avg_payment_delay'] = df[['delay_1', 'delay_2', 'delay_3']].mean(axis=1)
    df['num_missed_payments'] = (df[['delay_1', 'delay_2', 'delay_3']] > 0).sum(axis=1)
    df['payment_variance'] = df[['delay_1', 'delay_2', 'delay_3']].var(axis=1)
    df['usage_to_bill_ratio'] = df['monthly_usage'] / (df['monthly_bill'] + 1)

    return df