from collections import deque
import heapq
import matplotlib.pyplot as plt
import networkx as nx

graph_simulation = {
    "A": [("B", 4), ("C", 2), ("D", 7)],
    "B": [("A", 4), ("E", 3), ("F", 6)],
    "C": [("A", 2), ("F", 1), ("G", 5)],
    "D": [("A", 7), ("G", 2), ("H", 8)],
    "E": [("B", 3), ("I", 7), ("J", 4)],
    "F": [("B", 6), ("C", 1), ("J", 3), ("K", 5)],
    "G": [("C", 5), ("D", 2), ("K", 6), ("L", 4)],
    "H": [("D", 8), ("L", 3), ("M", 5)],
    "I": [("E", 7), ("N", 2)],
    "J": [("E", 4), ("F", 3), ("N", 4), ("O", 7)],
    "K": [("F", 5), ("G", 6), ("O", 2), ("P", 3)],
    "L": [("G", 4), ("H", 3), ("P", 5), ("Q", 6)],
    "M": [("H", 5), ("Q", 2), ("R", 4)],
    "N": [("I", 2), ("J", 4), ("S", 3)],
    "O": [("J", 7), ("K", 2), ("S", 5), ("T", 7)],
    "P": [("K", 3), ("L", 5), ("T", 4), ("U", 5)],
    "Q": [("L", 6), ("M", 2), ("U", 3), ("V", 8)],
    "R": [("M", 4), ("V", 2), ("W", 6)],
    "S": [("N", 3), ("O", 5), ("X", 4)],
    "T": [("O", 7), ("P", 4), ("X", 2), ("Y", 6)],
    "U": [("P", 5), ("Q", 3), ("Y", 5), ("Z", 7)],
    "V": [("Q", 8), ("R", 2), ("Z", 3)],
    "W": [("R", 6), ("X", 3)],
    "X": [("S", 4), ("T", 2), ("W", 3), ("Y", 4)],
    "Y": [("T", 6), ("U", 5), ("X", 4), ("Z", 2)],
    "Z": [("U", 7), ("V", 3), ("Y", 2)],
}


# ALGORITMA DIJKSTRA
def dijkstra(graph, start, target):
    distances = {node: float("inf") for node in graph}
    distances[start] = 0
    priority_queue = [(0, start)]
    came_from = {node: None for node in graph}

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        if current_node == target:
            path = []
            while current_node:
                path.append(current_node)
                current_node = came_from[current_node]
            return path[::-1], distances[target]

        for neighbor, weight in graph[current_node]:
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                came_from[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))

    return None, float("inf")


# BREADTH-FIRST SEARCH (BFS)
def bfs(graph, start, target):
    visited = {start}
    queue = deque([(start, [start])])

    while queue:
        current_node, path = queue.popleft()

        if current_node == target:
            return path, len(path) - 1
        for neighbor, _ in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None, 0


# DEPTH-FIRST SEARCH (DFS)
def dfs(graph, start, target):
    visited = set()
    stack = [(start, [start])]
    order_of_visit = []

    while stack:
        current_node, path = stack.pop()

        if current_node not in visited:
            visited.add(current_node)
            order_of_visit.append(current_node)

            if current_node == target:
                return path, order_of_visit

            for neighbor, _ in reversed(sorted(graph[current_node])):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))

    return None, order_of_visit


# INPUT USER
start_node = input("Masukkan node awal : ").upper()
target_node = input("Masukkan node tujuan : ").upper()

# VALIDASI INPUT
if start_node not in graph_simulation or target_node not in graph_simulation:
    print("Node tidak valid!")
    exit()

# MEMBUAT GRAF
G = nx.Graph()
for node in graph_simulation:
    for neighbor, weight in graph_simulation[node]:
        G.add_edge(node, neighbor, weight=weight)

# PENENTUAN WARNA NODE (Harus setelah input user dan inisialisasi G)
node_colors = []
for node in G.nodes():
    if node == start_node:
        node_colors.append("green")  # START
    elif node == target_node:
        node_colors.append("red")  # TARGET
    else:
        node_colors.append("skyblue")  # NODE BIASA

print(f"\n=== ANALISIS KOMPARASI RUTE DARI {start_node} KE {target_node} ===")
print("Data Sumber: Graf Simulasi Berbobot\n")

dijkstra_path, dijkstra_dist = dijkstra(graph_simulation, start_node, target_node)
print(f"[DIJKSTRA]")
print(f"-> Jalur Terpilih : {' -> '.join(dijkstra_path)}")
print(f"-> Total Jarak    : {dijkstra_dist} km")
print(f"-> Karakteristik  : Berhasil menemukan rute terpendek secara bobot.\n")

bfs_path, bfs_level = bfs(graph_simulation, start_node, target_node)
print(f"[BFS]")
print(f"-> Jalur Terpilih : {' -> '.join(bfs_path)}")
print(f"-> Total Langkah  : {bfs_level} level")
print(f"-> Karakteristik  : Menemukan jalur berdasarkan jumlah lompatan simpul paling sedikit.\n")

dfs_path, dfs_order = dfs(graph_simulation, start_node, target_node)
print(f"[DFS]")
print(f"-> Jalur Terpilih : {' -> '.join(dfs_path)}")
print(f"-> Urutan Kunjungan: {' -> '.join(dfs_order)}")
print(f"-> Karakteristik  : Sifatnya eksploratif, menelusuri cabang secara mendalam.")
print("=====================================================================")

# VISUALISASI GRAF
plt.figure(figsize=(15, 10))
pos = nx.spring_layout(G, seed=42)

nx.draw_networkx_nodes(G, pos, node_size=1000, node_color=node_colors)
nx.draw_networkx_edges(G, pos, width=2)
nx.draw_networkx_labels(G, pos, font_size=10, font_weight="bold")

edge_labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8)

plt.title(
    "Visualisasi Graf Berbobot - Simulasi Jaringan Lokasi",
    fontsize=16,
    fontweight="bold",
)
plt.axis("off")
plt.show()