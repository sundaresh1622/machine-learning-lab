
# Program 14: House Price Prediction
from sklearn.linear_model import LinearRegression
import numpy as np

X = np.array([[1000],[1500],[2000]])
y = [300000,400000,500000]

model = LinearRegression()
model.fit(X,y)
print("Prediction:",model.predict([[1200]]))
