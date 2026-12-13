import glob, os, re
from collections import defaultdict
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

index = defaultdict(set)  # term -> set of document ids
files = glob.glob(os.path.join("docs", "*.txt"))
for path in files:
    doc_id = os.path.basename(path)[:-4]
    with open(path, encoding="utf-8") as f:
        for word in re.findall(r"[a-z]+", f.read().lower()):
            if word not in ENGLISH_STOP_WORDS:
                index[word].add(doc_id)

print("Total documents:", len(files))
print("Vocabulary size:", len(index))
print("Sample entries:")
for term in sorted(index)[:10]:
    print(f"{term}: {sorted(index[term])}")
word = input("Search a word: ").strip().lower()
print(sorted(index.get(word, [])) or "Not found")
