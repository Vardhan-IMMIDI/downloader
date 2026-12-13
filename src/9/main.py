import csv
import spacy
from collections import Counter
import datetime
# Load spaCy English model for Named Entity Recognition
nlp = spacy.load("en_core_web_sm")
# Parameters
query = "climate change"
start_date = "2024-06-01"
end_date = "2024-06-30"
location_filter = "India" # This is optional
max_tweets = 100
# Twitter search query
search_query = f"{query} since:{start_date} until:{end_date} near:\"{location_filter}\""
print(f"\n[+] Mining tweets with query: {search_query}\n")
# Read tweets from tweets.csv (snscrape no longer works with Twitter)
with open("tweets.csv", encoding="utf-8") as f:
    tweets = [r["text"] for r in csv.DictReader(f)
              if start_date <= r["date"] <= end_date and location_filter in r["location"]
              and query in r["text"].lower()][:max_tweets]
print(f"[+] Collected {len(tweets)} tweets\n")
# Named Entity Recognition
all_entities = []
for tweet in tweets:
    doc = nlp(tweet)
    for ent in doc.ents:
        all_entities.append((ent.text, ent.label_))
# Count entities
entity_counter = Counter([ent for ent, label in all_entities])
top_entities = entity_counter.most_common(10)
# Show top terms used (basic trending terms)
word_counter = Counter(" ".join(tweets).lower().split())
common_words = [word for word in word_counter.items() if word[0].isalpha() and len(word[0]) > 3]
top_trending_terms = sorted(common_words, key=lambda x: x[1], reverse=True)[:10]
# Output
print(" Top Trending Terms:")
for term, freq in top_trending_terms:
    print(f"- {term}: {freq} times")
print("\n Top Named Entities:")
for ent, count in top_entities:
    print(f"- {ent}: {count} times")
