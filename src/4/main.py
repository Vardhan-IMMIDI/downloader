from sklearn.datasets import fetch_20newsgroups
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.neighbors import NearestCentroid
from sklearn.svm import SVC

categories = ["comp.graphics", "sci.med", "rec.sport.baseball", "talk.politics.mideast"]
data = fetch_20newsgroups(subset="all", categories=categories, remove=("headers", "footers", "quotes"))
train, test, y_train, y_test = train_test_split(data.data, data.target, test_size=0.3, random_state=42)
vec = TfidfVectorizer(stop_words="english", max_features=2000)
X_train, X_test = vec.fit_transform(train), vec.transform(test)

models = {"Naive Bayes": MultinomialNB(), "SVM": SVC(kernel="linear"),
          "Max Entropy": LogisticRegression(max_iter=1000), "Rocchio": NearestCentroid()}
for name, model in models.items():
    pred = model.fit(X_train, y_train).predict(X_test)
    print(f"\n=== {name} === Accuracy: {accuracy_score(y_test, pred):.4f}")
    print(classification_report(y_test, pred, target_names=data.target_names))
