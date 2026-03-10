
# Program 10: Car Price Prediction
from sklearn.linear_model import LinearRegression
import numpy as np

X = np.array([[1000],[1500],[2000]])
y = [5,7,10]

model = LinearRegression()
model.fit(X,y)
print("Predicted Price:",model.predict([[1200]]))
