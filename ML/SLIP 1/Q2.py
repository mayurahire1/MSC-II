# Repeated Slips : 1, 2

# Write a Python program to reduce 4D data to 2D data using PCA for iris flower dataset. Use Logistic regression and train the model to predict new flowers based on given measurements.

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

df = pd.read_csv("Iris.csv")

print(df.head())

X = df[['SepalLengthCm', 'SepalWidthCm',
        'PetalLengthCm', 'PetalWidthCm']]

y = df['Species']

pca = PCA(n_components=2)
X = pca.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2
)

model = LogisticRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)


print("Accuracy:", accuracy_score(y_test, y_pred))

new_data = pd.DataFrame(
    [[3.5, 1, 3, 3.5]],
    columns=['SepalLengthCm', 'SepalWidthCm',
             'PetalLengthCm', 'PetalWidthCm']
)


new_flower = pca.transform(new_data)


result = model.predict(new_flower)

print("Flower:", result[0])
