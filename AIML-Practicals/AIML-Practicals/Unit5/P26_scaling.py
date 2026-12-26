"""Practical 26: Min-Max scaling and standardization."""
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

df = pd.DataFrame({"age": [18, 22, 25, 30, 40],
                   "salary": [15000, 25000, 32000, 50000, 80000]})
for name, scaler in [("Min-Max", MinMaxScaler()), ("Standardized", StandardScaler())]:
    print(f"\n{name}:")
    print(pd.DataFrame(scaler.fit_transform(df), columns=df.columns).round(3))
