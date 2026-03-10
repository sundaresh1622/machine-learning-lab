
# Program 20: Sales Prediction
from sklearn.linear_model import LinearRegression
import numpy as np

X = np.array([[10],[20],[30],[40]])
y = [100,200,300,400]

model = LinearRegression()
model.fit(X,y)
print("Predicted Sales:",model.predict([[25]]))
