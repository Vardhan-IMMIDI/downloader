# Reads tweets.csv (date,location,text). Export real tweets into the same columns to analyse them.
import csv, re
from collections import Counter
import spacy
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

start = input("Start date (YYYY-MM-DD) [2024-06-01]: ") or "2024-06-01"
end = input("End date [2024-06-30]: ") or "2024-06-30"
place = input("Location (blank for all): ").strip().lower()
with open("tweets.csv", encoding="utf-8") as f:
    tweets = [r["text"] for r in csv.DictReader(f)
              if start <= r["date"] <= end and place in r["location"].lower()]
print("Tweets found:", len(tweets))

words = re.findall(r"#?[a-z]{3,}", re.sub(r"http\S+|@\w+", "", " ".join(tweets).lower()))
print("\nTrending terms:", Counter(w for w in words if w not in ENGLISH_STOP_WORDS).most_common(10))
nlp = spacy.load("en_core_web_sm")
entities = Counter((e.text, e.label_) for t in tweets for e in nlp(t).ents)
print("\nNamed entities:")
for (name, label), count in entities.most_common(10):
    print(f"- {name} ({label}): {count}")
