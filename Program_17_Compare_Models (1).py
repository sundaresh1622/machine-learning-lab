
# Program 17: Compare Models
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier

iris = load_iris()
X_train,X_test,y_train,y_test = train_test_split(iris.data,iris.target)

models = [DecisionTreeClassifier(),LogisticRegression(max_iter=1000),KNeighborsClassifier()]
for model in models:
    model.fit(X_train,y_train)
    print(model.__class__.__name__,"Accuracy:",model.score(X_test,y_test))
