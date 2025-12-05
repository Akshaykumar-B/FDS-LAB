import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

df = pd.read_csv("retail_customers.csv")

print("First 5 rows of dataset:")
print(df.head())

X = df[['total_spent', 'visit_frequency']]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

k = 3
kmeans = KMeans(n_clusters=k, random_state=0, n_init=10)
kmeans.fit(X_scaled)

df['cluster'] = kmeans.labels_

print("\n----- Clustered Customer Data -----")
print(df.head())

print("\nCluster centers (scaled):")
print(kmeans.cluster_centers_)

plt.scatter(X_scaled[:,0], X_scaled[:,1], c=df['cluster'], cmap='viridis')
plt.xlabel("Total Amount Spent (scaled)")
plt.ylabel("Visit Frequency (scaled)")
plt.title("Customer Segmentation using K-Means")
plt.colorbar(label='Cluster')
plt.show()
