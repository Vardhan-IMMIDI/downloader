import os
import re
import nltk
from collections import defaultdict
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
# Make sure required nltk packages are downloaded
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
# Set of English stopwords
stop_words = set(stopwords.words('english'))
# Simulate or load documents
documents = {}
for i in range(50):
    with open(f"doc_{i}.txt", "r", encoding='utf-8') as f:
        documents[f"doc_{i}"] = f.read()
# Function to preprocess text
def preprocess(text):
    text = text.lower()
    tokens = word_tokenize(text)
    tokens = [re.sub(r'\W+', '', word) for word in tokens] # Remove punctuation
    tokens = [word for word in tokens if word and word not in stop_words]
    return tokens
# Build the inverted index
inverted_index = defaultdict(set) # term -> set of doc_ids
for doc_id, text in documents.items():
    tokens = preprocess(text)
    for token in tokens:
        inverted_index[token].add(doc_id)
# Convert sets to sorted lists for consistency
inverted_index = {term: sorted(list(doc_ids)) for term, doc_ids in inverted_index.items()}
# Vocabulary size
vocab_size = len(inverted_index)
# Print some statistics
print(f"Total documents: {len(documents)}")
print(f"Vocabulary size: {vocab_size}")
print(f"Sample entries in the inverted index:")
for term in list(inverted_index)[:10]:
    print(f"{term}: {inverted_index[term]}")
