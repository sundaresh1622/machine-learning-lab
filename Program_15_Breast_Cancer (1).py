
# Program 15: Breast Cancer Classification
from sklearn.datasets import load_breast_cancer
from sklearn.naive_bayes import GaussianNB

data = load_breast_cancer()
model = GaussianNB()
model.fit(data.data,data.target)
print("Accuracy:",model.score(data.data,data.target))
