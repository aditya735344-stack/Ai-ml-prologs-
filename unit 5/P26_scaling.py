# Practical 26: Min-Max Scaling and Standardization
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

df = pd.DataFrame({"age": [18, 22, 25, 30, 45], "salary": [15000, 25000, 40000, 60000, 90000]})

print("Original:\n", df)
print("\nMin-Max Scaled:\n", pd.DataFrame(MinMaxScaler().fit_transform(df), columns=df.columns).round(3))
print("\nStandardized:\n", pd.DataFrame(StandardScaler().fit_transform(df), columns=df.columns).round(3))
