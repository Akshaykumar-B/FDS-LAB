import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# 1. Load dataset
# Make sure "customers.csv" exists in same folder, or give full path
data = pd.read_csv("customers.csv")

print("Columns in dataset:")
print(data.columns.tolist())

# 2. Select features for clustering (edit as per your CSV)
# Example: ['total_spent', 'visits_per_month', 'recency_days', 'age']
features = ['total_spent', 'visits_per_month', 'recency_days', 'age']

X = data[features]

# 3. Handle missing values (simple option: drop rows with NA in selected features)
X = X.dropna()
# Also keep only corresponding rows in original data
data = data.loc[X.index]

# 4. Feature scaling
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 5. K-Means clustering
k = 4  # number of clusters (you can experiment with 3,4,5,...)
kmeans = KMeans(n_clusters=k, random_state=0, n_init=10)
kmeans.fit(X_scaled)

# 6. Assign cluster labels back to data
data['cluster'] = kmeans.labels_

# 7. Show few sample customers with their assigned segment
print("\nSample customers with assigned clusters:")
print(data[['customer_id'] + features + ['cluster']].head())

# 8. Analyze cluster characteristics (mean of each feature per cluster)
cluster_summary = data.groupby('cluster')[features].mean()
print("\nCluster-wise average feature values:")
print(cluster_summary)

# 9. Optional: Save segmented data to new CSV
data.to_csv("customers_segmented.csv", index=False)
print("\nSegmented customer data saved to 'customers_segmented.csv'.")
