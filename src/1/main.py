from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

docs = ["cat runs behind rat", "dog runs behind cat", "rat"]  # doc1, doc2, query
sim = cosine_similarity(TfidfVectorizer().fit_transform(docs))
print("Similarity Matrix:\n", sim.round(4))
for name, i, j in [("Doc1 and Doc2", 0, 1), ("Doc1 and Query", 0, 2), ("Doc2 and Query", 1, 2)]:
    print(f"Similarity between {name}: {sim[i, j]:.4f}")
