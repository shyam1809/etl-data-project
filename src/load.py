from sqlalchemy import create_engine
from config import DB_URL
import pandas as pd

def load(df: pd.DataFrame, table_name: str = "transactions"):
    engine = create_engine(DB_URL, pool_pre_ping=True)
    df.to_sql(name=table_name, con=engine, if_exists='append', index=False, chunksize=500)
    engine.dispose()
