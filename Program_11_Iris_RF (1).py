
# Program 11: Iris Classification
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

iris = load_iris()
model = RandomForestClassifier()
model.fit(iris.data,iris.target)
print("Prediction:",model.predict([[5,3,1,0.3]]))
