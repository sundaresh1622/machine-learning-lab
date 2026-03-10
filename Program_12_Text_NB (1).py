
# Program 12: Text Classification
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

texts = ["I love this","I hate this"]
labels = ["positive","negative"]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)
model = MultinomialNB()
model.fit(X,labels)
print(model.predict(vectorizer.transform(["love"])))
