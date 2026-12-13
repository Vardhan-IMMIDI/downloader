from sklearn.datasets import fetch_20newsgroups
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer

data = fetch_20newsgroups(subset="train", categories=["sci.space", "comp.graphics", "rec.sport.baseball"],
                          remove=("headers", "footers", "quotes"))
vec = TfidfVectorizer(stop_words="english", max_features=1000)
X = vec.fit_transform(data.data)
svd = TruncatedSVD(n_components=100, random_state=42)
X_lsi = svd.fit_transform(X)
print("TF-IDF shape:", X.shape)
print("LSI shape:", X_lsi.shape)
print(f"Explained variance: {svd.explained_variance_ratio_.sum():.2f}")
terms = vec.get_feature_names_out()
for i, comp in enumerate(svd.components_[:5], 1):
    print(f"Topic {i}:", " | ".join(terms[j] for j in comp.argsort()[::-1][:10]))
