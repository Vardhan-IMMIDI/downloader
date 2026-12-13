import matplotlib.pyplot as plt
import networkx as nx

G = nx.DiGraph()  # edge A -> B means paper A cites paper B
G.add_edges_from([(f"Paper{a}", f"Paper{b}") for a, b in
    [(1, 2), (1, 3), (2, 3), (3, 4), (4, 2), (5, 1), (5, 4), (6, 1), (6, 5)]])
scores = nx.pagerank(G, alpha=0.85)
for paper in sorted(scores):
    print(f"{paper}: {scores[paper]:.4f}")
plt.figure(figsize=(10, 7))
nx.draw_networkx(G, node_size=[scores[n] * 5000 for n in G], node_color="lightblue", arrowsize=20)
plt.title("Citation Network with PageRank Scores")
plt.savefig("citation_network.png")
plt.show()
