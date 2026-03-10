
# Program 13: EM Example
from sklearn.mixture import GaussianMixture
import numpy as np

X = np.array([[1,2],[2,3],[10,12],[11,13]])
model = GaussianMixture(n_components=2)
model.fit(X)
print("Clusters:",model.predict(X))
