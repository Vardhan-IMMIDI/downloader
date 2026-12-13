import re
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

text = "Running and jogging are great exercises. The runner was running swiftly."
words = re.findall(r"\b[a-z]+\b", text.lower())
filtered = [w for w in words if w not in ENGLISH_STOP_WORDS]
stemmer = PorterStemmer()
print("Original words:", words)
print("Stopword removal:", filtered)
print("Stemmed:", [stemmer.stem(w) for w in filtered])
