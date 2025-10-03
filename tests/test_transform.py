import pandas as pd
from src.transform import transform

def test_transform_basic():
    df = pd.DataFrame({
        'transaction_id':[1,2,3,3],
        'timestamp':['2025-09-01 08:00:00', '2025-09-02 09:00:00', None, '2025-09-02 09:00:00'],
        'user_id':[100, 101, 101, 101],
        'amount':[10, 20, 30, 20],
        'currency':['INR','INR','INR','INR'],
        'category':['a','b','a','b']
    })
    result = transform(df)
    assert 'timestamp' in result.columns
    assert result['transaction_id'].nunique() == 2
