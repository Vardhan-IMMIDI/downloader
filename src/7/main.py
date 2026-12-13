import xml.etree.ElementTree as ET
import numpy as np

root = ET.parse("pages.xml").getroot()
graph, content = {}, {}
for page in root.findall("page"):
    url = page.findtext("url").strip()
    graph[url] = [link.text.strip() for link in page.findall("links/link")]
    content[url] = page.findtext("content").lower()

pages = list(graph)
n = len(pages)
M = np.zeros((n, n))
for j, page in enumerate(pages):
    out = [p for p in graph[page] if p in graph]
    if out:
        for dest in out:
            M[pages.index(dest), j] = 1 / len(out)
    else:
        M[:, j] = 1 / n  # dangling page

keywords = ["ai", "machine learning"]
topic = np.array([any(f" {k} " in f" {content[p]} " for k in keywords) for p in pages], float)
topic /= topic.sum()
rank = np.ones(n) / n
for _ in range(100):
    rank = 0.85 * M @ rank + 0.15 * topic
for page, score in zip(pages, rank):
    print(f"{page}: {score:.4f}")
