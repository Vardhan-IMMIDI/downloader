"""Builds public/files/expN.zip from src/ and public/manual.pdf. Needs poppler (pdftoppm)."""
import glob, os, pydoc, importlib, shutil, subprocess, sys, tempfile, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# number: (title, first page, last page, packages, offline, description, conclusion)
EXPS = {
 1: ("Vector Space Model and Cosine Similarity", 3, 5, "scikit-learn", True, "Documents become TF-IDF vectors; the cosine of the angle between two vectors measures their similarity.", "Documents sharing rarer terms score higher; texts with no common term score 0."),
 2: ("Stop Word Removal and Stemming", 6, 7, "nltk scikit-learn", True, "Common words are removed and the rest reduced to stems with the Porter stemmer.", "Pre-processing shrinks the vocabulary and merges word forms."),
 3: ("Inverted Index", 8, 10, "nltk", True, "Each term maps to the documents containing it. The folder holds 50 documents made from Python's built-in help text.", "An inverted index finds the documents for a word without scanning every file."),
 4: ("Text Classification", 11, 12, "scikit-learn", False, "Compares Naive Bayes, SVM, Max Entropy and Rocchio on 20 Newsgroups.", "TF-IDF with standard classifiers separates the four topics; compare the printed accuracies."),
 5: ("K-Means Text Clustering", 13, 14, "scikit-learn scipy", False, "Clusters 20 Newsgroups and reports purity, precision, recall and F-measure.", "K-Means recovers much of the topic structure without using labels."),
 6: ("News Crawler", 15, 17, "requests beautifulsoup4 ddgs", False, "Collects news using DuckDuckGo search, optionally limited to chosen sites.", "Site filters restrict results to trusted sources."),
 7: ("XML Parsing and Topic-Specific PageRank", 18, 20, "numpy", True, "Builds a web graph from XML and teleports only to pages about the topic.", "Topic-specific teleporting raises the rank of relevant and well-linked pages."),
 8: ("Matrix Decomposition and LSI", 21, 22, "scikit-learn", False, "Truncated SVD reduces the TF-IDF matrix to 100 latent dimensions.", "LSI gives a compact representation that groups related terms."),
 9: ("Tweet Mining", 23, 25, "spacy scikit-learn", False, "Filters tweets by date and location, then finds trends and named entities. tweets.csv is made-up sample data, because snscrape no longer works with Twitter/X.", "Term counts show trends; NER finds people, places and organisations."),
 10: ("PageRank on a Citation Network", 26, 27, "networkx matplotlib scipy", True, "Papers are nodes and citations are edges; PageRank ranks influence.", "Papers cited by other influential papers rank highest."),
}
def make_docs(folder):
    os.makedirs(folder, exist_ok=True)
    names = "os re json csv math random string shutil glob pickle logging argparse collections itertools functools datetime calendar time heapq bisect array copy pprint enum textwrap difflib struct codecs zipfile tarfile gzip sqlite3 hashlib hmac secrets io socket ssl select threading queue subprocess signal email html xml urllib http ftplib smtplib uuid decimal".split()
    for i, name in enumerate(names[:50]):
        text = pydoc.render_doc(importlib.import_module(name), renderer=pydoc.plaintext)
        with open(f"{folder}/doc_{i}.txt", "w", encoding="utf-8") as f:
            f.write(text[:4000])

def parts(mode):
    text = subprocess.check_output(["pdftotext", mode, f"{ROOT}/public/manual.pdf", "-"], text=True)
    return text.replace("\f", "").split("Experiment-")[1:]
TEXT = parts("-layout")

for n, (title, first, last, pkgs, offline, desc, concl) in EXPS.items():
    with tempfile.TemporaryDirectory() as tmp:
        out = f"{tmp}/exp{n}"
        shutil.copytree(f"{ROOT}/src/{n}", out)
        if n == 3: make_docs(out)
        os.makedirs(f"{out}/assets")
        subprocess.run(["pdftoppm", "-jpeg", "-r", "80", "-f", str(first), "-l", str(last),
                        f"{ROOT}/public/manual.pdf", f"{out}/assets/page"], check=True)
        pages = "\n".join(f"![Manual page](assets/{os.path.basename(p)})" for p in sorted(glob.glob(f"{out}/assets/*.jpg")))
        with open(f"{out}/requirements.txt", "w") as f:
            f.write("\n".join(pkgs.split()) + "\n")
        theory, rest = TEXT[n - 1].split("Program:", 1)
        theory = "\n".join(l.strip() + "  " for l in ("Experiment-" + theory).split("\n"))
        manual_out = "\n".join(l.strip() for l in rest.split("Output:", 1)[1].split("\n")).strip()
        code = open(f"{out}/main.py", encoding="utf-8").read()
        extra = "python -m spacy download en_core_web_sm\n" if n == 9 else ""
        changed = {1: "Code unchanged apart from indentation. It gives 0.5000 for Document 1 and query, not the manual's 0.3000.",
                   3: "Added nltk.download('punkt_tab'), needed by new NLTK versions. Added doc_0.txt to doc_49.txt.",
                   6: "googlesearch replaced with ddgs (DuckDuckGo), in the import and one line.",
                   9: "snscrape replaced by reading tweets.csv, which is made-up sample data. Output will differ from the manual."}
        with open(f"{out}/README.md", "w", encoding="utf-8") as f:
            f.write(f"{theory}\n\n## Program\n```python\n{code}```\n\n## Output (from the manual)\n```\n{manual_out}\n```\n\n"
                    f"## Conclusion\n{concl}\n\n## Manual pages\n{pages}\n\n## How to run\nNo separate compile step.\n```\n"
                    f"python -m venv venv\nvenv\\Scripts\\activate      # Windows\nsource venv/bin/activate   # Linux / macOS\n"
                    f"pip install -r requirements.txt\n{extra}python main.py\n```\n\n## Changes from the manual\n"
                    f"{changed.get(n, 'Code unchanged apart from indentation.')}\n")
        with zipfile.ZipFile(f"{ROOT}/public/files/exp{n}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for base, _, names in os.walk(out):
                for name in names:
                    path = os.path.join(base, name)
                    z.write(path, os.path.relpath(path, tmp))
    print("built exp", n)
