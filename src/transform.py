import pandas as pd

def transform(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
    df = df.dropna(subset=['transaction_id'])
    df = df.dropna(subset=['amount'])
    df['transaction_id'] = df['transaction_id'].astype(int)
    df['user_id'] = df['user_id'].astype('Int64')
    df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
    df = df.dropna(subset=['timestamp', 'amount'])
    df = df.drop_duplicates(subset=['transaction_id'])
    return df
