from sklearn.cluster import KMeans
import numpy as np

data = np.array([
    [5000, 10, 5],
    [15000, 25, 2],
    [3000, 5, 20],
    [20000, 30, 1],
    [8000, 12, 7],
    [25000, 40, 3],
    [4000, 6, 15],
    [12000, 18, 4]
])

kmeans = KMeans(n_clusters=3, random_state=0)
kmeans.fit(data)

print("Enter new customer details:")

amount_spent = float(input("Enter total amount spent (e.g., in last year): "))
visits_per_month = float(input("Enter average number of visits per month: "))
days_since_last_purchase = float(input("Enter days since last purchase: "))

new_customer = np.array([[amount_spent, visits_per_month, days_since_last_purchase]])

cluster = kmeans.predict(new_customer)[0]

print("\n----- Customer Segmentation Result -----")
print("The new customer belongs to Segment/Cluster:", cluster)
print("Cluster centers:")
print(kmeans.cluster_centers_)
