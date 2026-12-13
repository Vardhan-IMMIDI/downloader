from scipy.optimize import linear_sum_assignment
from sklearn.cluster import KMeans
from sklearn.datasets import fetch_20newsgroups
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import classification_report, confusion_matrix

categories = ["alt.atheism", "comp.graphics", "rec.sport.baseball", "sci.space"]
data = fetch_20newsgroups(subset="all", categories=categories, remove=("headers", "footers", "quotes"))
X = TfidfVectorizer(stop_words="english", max_df=0.5).fit_transform(data.data)
pred = KMeans(n_clusters=4, random_state=42, n_init=10).fit_predict(X)

cm = confusion_matrix(data.target, pred)  # rows: classes, columns: clusters
print(f"Purity: {cm.max(axis=0).sum() / cm.sum():.4f}")
rows, cols = linear_sum_assignment(-cm)  # match each cluster to a class
mapping = dict(zip(cols, rows))
print(classification_report(data.target, [mapping[p] for p in pred], target_names=data.target_names))
