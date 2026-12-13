from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
from nltk.stem import PorterStemmer
import re
# Sample text document
text = "Running and jogging are great exercises. The runner was running swiftly."
# 1. Preprocessing: lowercase and remove non-alphabetic characters
text = text.lower()
words = re.findall(r'\b[a-z]+\b', text)
# 2. Remove stopwords using sklearn's ENGLISH_STOP_WORDS
filtered_words = [word for word in words if word not in ENGLISH_STOP_WORDS]
# 3. Stemming using NLTK's PorterStemmer
stemmer = PorterStemmer()
stemmed_words = [stemmer.stem(word) for word in filtered_words]
# 4. Final result
print("Original words:", words)
print("stopword removal:", filtered_words)
print("Stemmed:", stemmed_words)
