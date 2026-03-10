
# Program 9: Perceptron
from sklearn.linear_model import Perceptron
import numpy as np

X = np.array([[2,1],[3,1],[6,5],[7,6]])
y = [0,0,1,1]

model = Perceptron()
model.fit(X,y)
print("Prediction:",model.predict([[4,2]]))
