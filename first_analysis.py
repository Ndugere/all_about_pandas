import pandas as pd

df = pd.read_csv("data.csv")

print(df.head())
print(df.describe())
print(df.isnull().sum())
print(df.nunique())
print(df.dtypes)