import pandas as pd

df = pd.read_csv("sample.csv")

print("First 5 Rows:\n", df.head())
print("\nMissing Values:\n", df.isnull().sum())

df["Age"] = df["Age"].fillna(df["Age"].mean())
df = df.drop_duplicates()

print("\nAfter Cleaning:\n", df.head())