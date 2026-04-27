import pandas as pd
import numpy as np

def simulate_ab_test(df):
    df = df.copy()

    # Assign groups
    df['group'] = np.random.choice(['A', 'B'], size=len(df))

    # Simulated recovery rates
    df['recovered'] = np.where(
        (df['group'] == 'A') & (df['risk_score'] > 0.7),
        np.random.binomial(1, 0.6, len(df)),
        np.random.binomial(1, 0.4, len(df))
    )

    results = df.groupby('group')['recovered'].mean()
    return results