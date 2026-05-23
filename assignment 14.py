import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

data = {
    "Income": [15, 16, 17, 18, 50, 52, 54, 56, 90, 92, 94, 96],
    "Spending": [20, 25, 18, 22, 60, 65, 58, 62, 85, 88, 90, 92]
}

df = pd.DataFrame(data)

X = df[["Income", "Spending"]]

kmeans = KMeans(n_clusters=3)
kmeans.fit(X)

df["Cluster"] = kmeans.labels_

print(df)

plt.scatter(df["Income"], df["Spending"], c=df["Cluster"])
plt.xlabel("Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation")
plt.show()