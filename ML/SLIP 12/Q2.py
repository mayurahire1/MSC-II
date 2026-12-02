
# SLIP 12, 16

# Agglomerative Clustering on Synthetic Dataset
#Agglomerative  

import pandas as pd
from sklearn.cluster import AgglomerativeClustering
import matplotlib.pyplot as plt

df = pd.read_csv("synthetic1.csv")

X = df[['step','amount','oldbalanceOrg','newbalanceOrig',
        'oldbalanceDest','newbalanceDest']].dropna()

model = AgglomerativeClustering(n_clusters=3)
label = model.fit_predict(X)

plt.scatter(X['amount'],X['oldbalanceOrg'],c=label)
plt.show()