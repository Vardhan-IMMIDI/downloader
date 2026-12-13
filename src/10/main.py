import networkx as nx
import matplotlib.pyplot as plt
# Create a directed graph
G = nx.DiGraph()
# Add citation relationships (A cites B: edge A → B)
edges = [
("Paper1", "Paper2"),
("Paper1", "Paper3"),
("Paper2", "Paper3"),
("Paper3", "Paper4"),
("Paper4", "Paper2"),
("Paper5", "Paper1"),
("Paper5", "Paper4"),
("Paper6", "Paper1"),
("Paper6", "Paper5"),
]
G.add_edges_from(edges)
# Compute PageRank
pagerank_scores = nx.pagerank(G, alpha=0.85)
# Display PageRank Scores
print("PageRank Scores for Scholarly Citation Network:")
for paper, score in pagerank_scores.items():
    print(f"{paper}: {score:.4f}")
# Optional: Visualize the graph with PageRank-based node sizes
plt.figure(figsize=(10, 7))
node_sizes = [v * 5000 for v in pagerank_scores.values()]
nx.draw_networkx(G, with_labels=True, node_size=node_sizes, node_color='lightblue',
arrowsize=20)
plt.title("Citation Network with PageRank Scores")
plt.show()
