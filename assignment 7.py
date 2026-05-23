import pandas as pd

df = pd.read_csv("students.csv")

print("\n--- Top 5 Rows ---")
print(df.head())

max_values = df.max(numeric_only=True)
print("\n--- Highest Value in Each Column ---")
print(max_values)

highest_column = max_values.idxmax()
print("\nColumn with highest value:", highest_column)

print("\n--- Missing Values ---")
print(df.isnull().sum())