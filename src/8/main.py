import numpy as np
from sklearn.datasets import fetch_20newsgroups
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
# Load a subset of the 20 newsgroups dataset
categories = ['sci.space', 'comp.graphics', 'rec.sport.baseball']
newsgroups = fetch_20newsgroups(subset='train', categories=categories, remove=('headers', 'footers',
'quotes'))
# Convert the text data into TF-IDF matrix
vectorizer = TfidfVectorizer(stop_words='english', max_features=1000)
X_tfidf = vectorizer.fit_transform(newsgroups.data)
print("Original TF-IDF matrix shape:", X_tfidf.shape)
# Apply SVD for Latent Semantic Indexing (LSI)
n_components = 100 # Number of topics/dimensions to reduce to
svd = TruncatedSVD(n_components=n_components, random_state=42)
X_lsi = svd.fit_transform(X_tfidf)
print("Reduced matrix shape (after LSI):", X_lsi.shape)
# View the explained variance ratio
explained_variance = svd.explained_variance_ratio_.sum()
print(f"Total explained variance by {n_components} components: {explained_variance:.2f}")
# Example: Show topics (top terms per concept)
terms = vectorizer.get_feature_names_out()
for i, comp in enumerate(svd.components_[:5]): # Show top 5 components
    terms_in_topic = [terms[j] for j in comp.argsort()[-10:]] # Top 10 terms
    print(f"Topic {i+1}: {' | '.join(terms_in_topic[::-1])}")
