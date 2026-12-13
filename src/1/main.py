from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
def calculate_document_similarity(documents):
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)
    similarity_matrix = cosine_similarity(tfidf_matrix)
    return similarity_matrix
if __name__ == "__main__":
    doc1 = "cat runs behind rat"
    doc2 = "dog runs behind cat"
    query= "rat"
    corpus = [doc1, doc2,query]
    similarity_scores = calculate_document_similarity(corpus)
    print("Similarity Matrix:")
    print(similarity_scores)
    print(f"\nSimilarity between Document 1 and Document 2: {similarity_scores[0, 1]:.4f}")
    print(f"Similarity between Document 1 and query: {similarity_scores[0, 2]:.4f}")
    print(f"Similarity between Document 2 and query: {similarity_scores[1, 2]:.4f}")
