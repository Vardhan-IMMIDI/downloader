from sklearn.datasets import fetch_20newsgroups
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score
# Load dataset (subset for simplicity)
categories = ['comp.graphics', 'sci.med', 'rec.sport.baseball', 'talk.politics.mideast']
newsgroups = fetch_20newsgroups(subset='all', categories=categories, remove=('headers', 'footers',
'quotes'))
# Preprocessing and Vectorization
vectorizer = TfidfVectorizer(stop_words='english', max_features=2000)
X = vectorizer.fit_transform(newsgroups.data)
y = newsgroups.target
# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
#---- Choose a model ---- #
model = MultinomialNB() # Naive Bayes
model = SVC(kernel='linear') # Support Vector Machine
model = LogisticRegression(max_iter=1000) # Max Entropy (Logistic Regression)
# Train the model
model.fit(X_train, y_train)
# Predict and Evaluate
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred,
target_names=newsgroups.target_names))
