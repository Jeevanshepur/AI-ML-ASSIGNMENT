import pandas as pd

df = pd.read_csv("Student_Dataset.csv")

print("Original Data:\n", df)

df["Age"] = df["Age"].fillna(df["Age"].mean())

df = df.drop_duplicates()

df["City"] = df["City"].str.title()

print("\nCleaned Data:\n", df)