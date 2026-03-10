
# Program 5: EM Clustering
from sklearn.mixture import GaussianMixture
import numpy as np

X = np.array([[1],[2],[10],[12]])
model = GaussianMixture(n_components=2)
model.fit(X)
print("Clusters:",model.predict(X))
