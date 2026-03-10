
# Program 1: Mobile Price Prediction using Naive Bayes
from sklearn.naive_bayes import GaussianNB
from sklearn.model_selection import train_test_split
import pandas as pd

data = {'battery':[800,1000,1500,1200],'ram':[2,3,4,3],'price':[0,1,2,1]}
df = pd.DataFrame(data)
X = df[['battery','ram']]
y = df['price']

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2)
model = GaussianNB()
model.fit(X_train,y_train)
print("Accuracy:",model.score(X_test,y_test))
