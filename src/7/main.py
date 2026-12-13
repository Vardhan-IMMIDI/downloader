import xml.etree.ElementTree as ET
from collections import defaultdict
import numpy as np
# Sample XML (can be replaced with file or user input)
xml_data = '''<pages>
<page>
<url>page1</url>
<links>
<link>page2</link>
<link>page3</link>
</links>
<content>machine learning and AI are important</content>
</page>
<page>
<url>page2</url>
<links>
<link>page3</link>
</links>
<content>deep learning and AI</content>
</page>
<page>
<url>page3</url>
<links>
<link>page1</link>
</links>
<content>cooking recipes and food</content>
</page>
</pages>'''
# Parse XML
root = ET.fromstring(xml_data)
# Build graph and content map
graph = defaultdict(list)
content_map = {}
pages = []
for page in root.findall('page'):
    url = page.find('url').text.strip()
    content = page.find('content').text.strip().lower()
    links = [link.text.strip() for link in page.find('links').findall('link')]
    graph[url] = links
    content_map[url] = content
    pages.append(url)
# Topic-specific teleport set (e.g., "AI")
topic_keywords = ['ai', 'machine learning']
# Identify teleport set
teleport_set = set()
for url, content in content_map.items():
    if any(keyword in content for keyword in topic_keywords):
        teleport_set.add(url)
# Topic-specific PageRank
def topic_specific_pagerank(graph, teleport_set, d=0.85, max_iter=100, tol=1e-6):
    pages = list(graph.keys())
    N = len(pages)
    index = {page: i for i, page in enumerate(pages)}
    M = np.zeros((N, N))
    for page, outlinks in graph.items():
        if outlinks:
            prob = 1 / len(outlinks)
            for dest in outlinks:
                if dest in index:
                    M[index[dest], index[page]] = prob
        else:
            M[:, index[page]] = 1 / N # dangling node
    # Personalization vector
    p = np.array([1 / len(teleport_set) if page in teleport_set else 0 for page in pages])
    r = np.ones(N) / N
    for _ in range(max_iter):
        r_new = d * M @ r + (1 - d) * p
        if np.linalg.norm(r - r_new, 1) < tol:
            break
        r = r_new
    return {pages[i]: round(rank, 4) for i, rank in enumerate(r)}
# Compute and print topic-specific PageRank
pagerank_scores = topic_specific_pagerank(graph, teleport_set)
print("Topic-Specific PageRank (for topic: AI or ML):")
for page, score in pagerank_scores.items():
    print(f"{page}: {score}")
