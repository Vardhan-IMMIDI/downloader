"""Builds public/files/expN.zip from src/ and public/manual.pdf. Needs poppler (pdftoppm)."""
import glob, os, pydoc, importlib, shutil, subprocess, sys, tempfile, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# number: (title, first page, last page, packages, offline, description, conclusion)
EXPS = {
 1: ("Vector Space Model and Cosine Similarity", 3, 5, "scikit-learn", True, "Documents become TF-IDF vectors; the cosine of the angle between two vectors measures their similarity.", "Documents sharing rarer terms score higher; texts with no common term score 0."),
 2: ("Stop Word Removal and Stemming", 6, 7, "nltk scikit-learn", True, "Common words are removed and the rest reduced to stems with the Porter stemmer.", "Pre-processing shrinks the vocabulary and merges word forms."),
 3: ("Inverted Index", 8, 10, "scikit-learn", True, "Each term maps to the documents containing it. docs/ holds 50 documents made from Python's built-in help text.", "An inverted index finds the documents for a word without scanning every file."),
 4: ("Text Classification", 11, 12, "scikit-learn", False, "Compares Naive Bayes, SVM, Max Entropy and Rocchio on 20 Newsgroups.", "TF-IDF with standard classifiers separates the four topics; compare the printed accuracies."),
 5: ("K-Means Text Clustering", 13, 14, "scikit-learn scipy", False, "Clusters 20 Newsgroups and reports purity, precision, recall and F-measure.", "K-Means recovers much of the topic structure without using labels."),
 6: ("News Crawler", 15, 17, "", False, "Collects news for a topic from Google News RSS, optionally limited to chosen sites.", "Site filters restrict results to trusted sources."),
 7: ("XML Parsing and Topic-Specific PageRank", 18, 20, "numpy", True, "Builds a web graph from XML and teleports only to pages about the topic.", "Topic-specific teleporting raises the rank of relevant and well-linked pages."),
 8: ("Matrix Decomposition and LSI", 21, 22, "scikit-learn", False, "Truncated SVD reduces the TF-IDF matrix to 100 latent dimensions.", "LSI gives a compact representation that groups related terms."),
 9: ("Tweet Mining", 23, 25, "spacy scikit-learn", False, "Filters tweets by date and location, then finds trends and named entities. tweets.csv is made-up sample data, because snscrape no longer works with Twitter/X.", "Term counts show trends; NER finds people, places and organisations."),
 10: ("PageRank on a Citation Network", 26, 27, "networkx matplotlib scipy", True, "Papers are nodes and citations are edges; PageRank ranks influence.", "Papers cited by other influential papers rank highest."),
}
TABLE1 = """
## Term-document matrix
| Term | Doc 1 | Doc 2 | Query | df | idf = log10(N/df), N=2 |
|---|---|---|---|---|---|
| cat | 1 | 1 | 0 | 2 | 0 |
| runs | 1 | 1 | 0 | 2 | 0 |
| behind | 1 | 1 | 0 | 2 | 0 |
| rat | 1 | 0 | 1 | 1 | 0.301 |
| dog | 0 | 1 | 0 | 1 | 0.301 |

scikit-learn uses a smoothed idf and counts the query as a third document, so its numbers differ from this hand calculation.
"""

def make_docs(folder):
    os.makedirs(folder)
    names = "os re json csv math random string shutil glob pickle logging argparse collections itertools functools datetime calendar time heapq bisect array copy pprint enum textwrap difflib struct codecs zipfile tarfile gzip sqlite3 hashlib hmac secrets io socket ssl select threading queue subprocess signal email html xml urllib http ftplib smtplib uuid decimal".split()
    for i, name in enumerate(names[:50]):
        text = pydoc.render_doc(importlib.import_module(name), renderer=pydoc.plaintext)
        with open(f"{folder}/doc_{i}.txt", "w", encoding="utf-8") as f:
            f.write(text[:4000])

for n, (title, first, last, pkgs, offline, desc, concl) in EXPS.items():
    with tempfile.TemporaryDirectory() as tmp:
        out = f"{tmp}/exp{n}"
        shutil.copytree(f"{ROOT}/src/{n}", out)
        if n == 3: make_docs(f"{out}/docs")
        output = ""
        if offline:
            r = subprocess.run([sys.executable, "main.py"], cwd=out, input="data\n", capture_output=True, text=True,
                               env={**os.environ, "MPLBACKEND": "Agg"}, check=True)
            output = f"## Output (from running this code)\n```\n{r.stdout}```\n"
            if n == 10: output += "![Citation network](citation_network.png)\n"
        os.makedirs(f"{out}/assets")
        subprocess.run(["pdftoppm", "-jpeg", "-r", "80", "-f", str(first), "-l", str(last),
                        f"{ROOT}/public/manual.pdf", f"{out}/assets/page"], check=True)
        pages = "\n".join(f"![Manual page](assets/{os.path.basename(p)})" for p in sorted(glob.glob(f"{out}/assets/*.jpg")))
        install = f"pip install {pkgs}\n" if pkgs else ""
        if n == 9: install += "python -m spacy download en_core_web_sm\n"
        files = ", ".join(sorted(f for f in os.listdir(out) if f != "assets"))
        notes = "" if offline else "\nNeeds internet on the first run.\n" if n in (4, 5, 8) else "\nNeeds internet.\n" if n == 6 else ""
        with open(f"{out}/README.md", "w", encoding="utf-8") as f:
            f.write(f"# Experiment {n}: {title}\n\n## Aim\nTo implement {title}.\n\n## Description\n{desc}\n\nFiles: {files}\n"
                    f"{TABLE1 if n == 1 else ''}\n{output}\n## Conclusion\n{concl}\n\n## Lab manual pages (theory, figures, sample output)\n{pages}\n\n"
                    f"## How to run\nPython needs no separate compile step. Open a terminal in this folder:\n```\npython -m venv venv\n"
                    f"venv\\Scripts\\activate      # Windows\nsource venv/bin/activate   # Linux / macOS\n{install}python main.py\n```\n{notes}")
        with zipfile.ZipFile(f"{ROOT}/public/files/exp{n}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for base, _, names in os.walk(out):
                for name in names:
                    path = os.path.join(base, name)
                    z.write(path, os.path.relpath(path, tmp))
    print("built exp", n)
