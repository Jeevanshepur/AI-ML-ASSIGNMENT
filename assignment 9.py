import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("Student_Dataset.csv")

# --- BAR CHART (ID vs CGPA) ---
plt.figure()
plt.bar(df["id"], df["CGPA"])
plt.title("Student CGPA by id")
plt.xlabel("Student id")
plt.ylabel("CGPA")
plt.show()

# --- PIE CHART (Age distribution) ---
age_counts = df["Age"].value_counts()

plt.figure()
plt.pie(age_counts, labels=age_counts.index, autopct='%1.1f%%')
plt.title("Age Distribution")
plt.show()

# --- HISTOGRAM (CGPA distribution) ---
plt.figure()
plt.hist(df["CGPA"], bins=5)
plt.title("CGPA Distribution")
plt.xlabel("CGPA")
plt.ylabel("Frequency")
plt.show()