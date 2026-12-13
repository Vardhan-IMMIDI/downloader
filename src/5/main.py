from sklearn.datasets import fetch_20newsgroups
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.metrics import classification_report, confusion_matrix
import numpy as np
from scipy.optimize import linear_sum_assignment
from collections import Counter
# Step 1: Load the dataset
categories = ['alt.atheism', 'comp.graphics', 'rec.sport.baseball', 'sci.space']
data = fetch_20newsgroups(subset='all', categories=categories, remove=('headers', 'footers', 'quotes'))
# Step 2: Convert text to TF-IDF vectors
vectorizer = TfidfVectorizer(stop_words='english', max_df=0.5)
X = vectorizer.fit_transform(data.data)
true_labels = data.target
num_clusters = len(categories)
# Step 3: Apply KMeans
kmeans = KMeans(n_clusters=num_clusters, random_state=42, n_init='auto')
kmeans.fit(X)
predicted_labels = kmeans.labels_
# Step 4: Compute Purity
def purity_score(y_true, y_pred):
    # Compute contingency matrix
    contingency_matrix = confusion_matrix(y_true, y_pred)
    return np.sum(np.amax(contingency_matrix, axis=0)) / np.sum(contingency_matrix)
purity = purity_score(true_labels, predicted_labels)
print(f"\nPurity Score: {purity:.4f}")
# Step 5: Compute Precision, Recall, F1 using Hungarian Matching
def best_map(y_true, y_pred):
    # Hungarian algorithm to match predicted and true labels
    cm = confusion_matrix(y_true, y_pred)
    row_ind, col_ind = linear_sum_assignment(-cm)
    mapping = dict(zip(col_ind, row_ind))
    new_preds = [mapping[label] for label in y_pred]
    return new_preds
mapped_preds = best_map(true_labels, predicted_labels)
print("\nClassification Report:")
print(classification_report(true_labels, mapped_preds, target_names=categories))
