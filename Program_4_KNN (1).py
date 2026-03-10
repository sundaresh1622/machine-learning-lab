
# Program 4: KNN Classification
from sklearn.neighbors import KNeighborsClassifier
import numpy as np

X = np.array([[1,2],[2,3],[6,7],[7,8]])
y = [0,0,1,1]

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X,y)
print("Prediction:",model.predict([[3,4]]))
