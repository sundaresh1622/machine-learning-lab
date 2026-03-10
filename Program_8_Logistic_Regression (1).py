
# Program 8: Logistic Regression
from sklearn.linear_model import LogisticRegression
import numpy as np

X = np.array([[1],[2],[10],[12]])
y = [0,0,1,1]

model = LogisticRegression()
model.fit(X,y)
print("Prediction:",model.predict([[3]]))
