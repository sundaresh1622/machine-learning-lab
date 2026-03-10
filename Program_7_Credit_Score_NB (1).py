
# Program 7: Credit Score Classification
from sklearn.naive_bayes import GaussianNB
import numpy as np

X = np.array([[30,25],[50,35],[70,45],[90,55]])
y = [0,0,1,1]

model = GaussianNB()
model.fit(X,y)
print("Prediction:",model.predict([[60,40]]))
