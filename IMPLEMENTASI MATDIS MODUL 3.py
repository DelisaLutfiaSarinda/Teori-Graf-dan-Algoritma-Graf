# CELL 1: IMPORT LIBRARY

import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
from collections import deque
import heapq


# CELL 2: DEFINISI GRAF

G = nx.Graph()

# Tambahkan edge dengan bobot
G.add_edge("A", "B", weight=4)
G.add_edge("A", "C", weight=2)
G.add_edge("B", "D", weight=3)
G.add_edge("C", "D", weight=1)
G.add_edge("D", "E", weight=5)

pos = nx.spring_layout(G, seed=42)

nx.draw(G, pos, with_labels=True,
        node_color='lightblue',
        node_size=800)

plt.show()


# CELL 3: REPRESENTASI GRAF

vertices = ["A", "B", "C", "D", "E"]

matrix = nx.to_numpy_array(G, nodelist=vertices, weight="weight")

list_graf = {}

for node in G.nodes():
    list_graf[node] = list(G.neighbors(node))

print("Adjacency Matrix:")
print(matrix)

print("\nAdjacency List:")
print(list_graf)


# CELL 4: DEGREE ANALYSIS

degree = dict(G.degree())

print("Degree setiap node:")
print(degree)

degree_matrix = np.diag([degree[v] for v in vertices])

print("\nDegree Matrix:")
print(degree_matrix)

print("\nHandshaking Lemma:")
print("Total degree =", sum(degree.values()))
print("2 x jumlah edge =", 2 * G.number_of_edges())


# CELL 5: TRAVERSAL (BFS DAN DFS)

def bfs(graph, start):
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.append(node)

            for tetangga in graph[node]:
                if tetangga not in visited and tetangga not in queue:
                    queue.append(tetangga)

    return visited


def dfs(graph, start, visited=None):
    if visited is None:
        visited = []

    visited.append(start)

    for tetangga in graph[start]:
        if tetangga not in visited:
            dfs(graph, tetangga, visited)

    return visited


print("BFS:", bfs(list_graf, "A"))
print("DFS:", dfs(list_graf, "A"))


# CELL 6: SHORTEST PATH DAN VISUALISASI

bobot_graf = {}

for node in G.nodes():
    bobot_graf[node] = []

    for tetangga in G.neighbors(node):
        bobot = G[node][tetangga]["weight"]
        bobot_graf[node].append((tetangga, bobot))


def dijkstra(graph, start, end):
    jarak = {node: float('inf') for node in graph}
    asal = {}

    jarak[start] = 0
    queue = [(0, start)]

    while queue:
        nilai, node = heapq.heappop(queue)

        if nilai > jarak[node]:
            continue

        for tetangga, bobot in graph[node]:
            total = nilai + bobot

            if total < jarak[tetangga]:
                jarak[tetangga] = total
                asal[tetangga] = node
                heapq.heappush(queue, (total, tetangga))

    jalur = []
    node = end

    while node != start:
        jalur.append(node)
        node = asal[node]

    jalur.append(start)
    jalur.reverse()

    return jalur, jarak[end]


jalur, total = dijkstra(bobot_graf, "A", "E")

print("Jalur terpendek:", jalur)
print("Total bobot:", total)


# Visualisasi jalur terpendek

jalur_edge = list(zip(jalur, jalur[1:]))

warna = []

for u, v in G.edges():
    if (u, v) in jalur_edge or (v, u) in jalur_edge:
        warna.append('red')
    else:
        warna.append('black')

nx.draw(G, pos, with_labels=True,
        node_color='lightblue',
        node_size=800,
        edge_color=warna)

nx.draw_networkx_edge_labels(
    G, pos,
    edge_labels=nx.get_edge_attributes(G, 'weight')
)

plt.show()