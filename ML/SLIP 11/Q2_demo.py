
# SLIP 11, 13 - K-Means Clustering
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

df = pd.read_csv("income.csv").dropna()

X = df[['Income']]

#Elbow Method
wcss = []
for k in range(1, 6):
    m = KMeans(n_clusters=k)
    m.fit(X)
    wcss.append(m.inertia_)

plt.plot(range(1, 6), wcss, marker='o')
plt.show()


for k in range(2, 6):
    m = KMeans(n_clusters=k)
    labels = m.fit_predict(X)
    print(k, silhouette_score(X, labels))


m = KMeans(n_clusters=3)
df['Cluster'] = m.fit_predict(X)

print(df)

plt.scatter(df['Income'], df['Cluster'], c=df['Cluster'])
plt.show()