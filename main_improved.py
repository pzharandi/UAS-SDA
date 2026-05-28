import os
from collections import deque
import heapq
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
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


# ─────────────────────────────────────────────
#  ALGORITMA DIJKSTRA — Jalur terpendek berbobot
# ─────────────────────────────────────────────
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

        if current_distance > distances[current_node]:
            continue  # skip outdated entry

        for neighbor, weight in graph[current_node]:
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                came_from[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))

    return None, float("inf")


# ─────────────────────────────────────────────
#  BFS — Jalur dengan lompatan paling sedikit
# ─────────────────────────────────────────────
def bfs(graph, start, target):
    visited = {start}
    queue = deque([(start, [start])])

    while queue:
        current_node, path = queue.popleft()

        if current_node == target:
            # Hitung total bobot jalur BFS
            total_weight = sum(
                next(w for n, w in graph[path[i]] if n == path[i + 1])
                for i in range(len(path) - 1)
            )
            return path, len(path) - 1, total_weight

        for neighbor, _ in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None, 0, 0


# ─────────────────────────────────────────────
#  DFS — Penelusuran mendalam secara eksploratif
# ─────────────────────────────────────────────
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
                total_weight = sum(
                    next(w for n, w in graph[path[i]] if n == path[i + 1])
                    for i in range(len(path) - 1)
                )
                return path, order_of_visit, total_weight

            for neighbor, _ in reversed(sorted(graph[current_node])):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))

    return None, order_of_visit, 0


# ─────────────────────────────────────────────
#  FUNGSI VISUALISASI
# ─────────────────────────────────────────────
def get_path_edges(path):
    """Ubah list node menjadi list edge."""
    return [(path[i], path[i + 1]) for i in range(len(path) - 1)]


def draw_graph(G, pos, ax, title, path, start_node, target_node, color, node_colors, edge_labels):
    path_edges = get_path_edges(path) if path else []
    non_path_edges = [e for e in G.edges() if e not in path_edges and (
        e[1], e[0]) not in path_edges]

    # Gambar edge biasa (abu-abu tipis)
    nx.draw_networkx_edges(G, pos, edgelist=non_path_edges, ax=ax,
                           width=1.2, edge_color="#cccccc", alpha=0.5)

    # Gambar edge jalur (berwarna tebal)
    if path_edges:
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, ax=ax,
                               width=4.0, edge_color=color, alpha=0.9,
                               arrows=True, arrowstyle="-|>", arrowsize=20,
                               connectionstyle="arc3,rad=0.05")

    # Warnai node berdasarkan peran
    nc = []
    for node in G.nodes():
        if node == start_node:
            nc.append("#2ecc71")   # Hijau — start
        elif node == target_node:
            nc.append("#e74c3c")   # Merah — target
        elif path and node in path:
            nc.append(color)       # Warna algoritma — di jalur
        else:
            nc.append("#dfe6e9")   # Abu muda — node biasa

    nx.draw_networkx_nodes(G, pos, ax=ax, node_size=700, node_color=nc,
                           linewidths=1.5, edgecolors="#2d3436")
    nx.draw_networkx_labels(G, pos, ax=ax, font_size=8,
                            font_weight="bold", font_color="#2d3436")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax,
                                 font_size=6, font_color="#636e72",
                                 bbox=dict(boxstyle="round,pad=0.2", fc="white", alpha=0.6))

    ax.set_title(title, fontsize=13, fontweight="bold",
                 pad=12, color="#2d3436")
    ax.axis("off")


# ─────────────────────────────────────────────
#  INPUT & VALIDASI
# ─────────────────────────────────────────────
print("=" * 60)
print("   SIMULASI PENCARIAN JALUR — Graf Berbobot A–Z")
print("=" * 60)

start_node = input("\nMasukkan node awal  (A–Z): ").strip().upper()
target_node = input("Masukkan node tujuan (A–Z): ").strip().upper()

if start_node not in graph_simulation or target_node not in graph_simulation:
    print("\n[ERROR] Node tidak valid! Pilih antara A hingga Z.")
    exit()

if start_node == target_node:
    print("\n[INFO] Node awal dan tujuan sama. Tidak perlu pencarian.")
    exit()


# ─────────────────────────────────────────────
#  JALANKAN ALGORITMA
# ─────────────────────────────────────────────
dijkstra_path, dijkstra_dist = dijkstra(
    graph_simulation, start_node, target_node)
bfs_path, bfs_steps, bfs_weight = bfs(
    graph_simulation, start_node, target_node)
dfs_path, dfs_order, dfs_weight = dfs(
    graph_simulation, start_node, target_node)


# ─────────────────────────────────────────────
#  TAMPILKAN HASIL
# ─────────────────────────────────────────────
SEP = "─" * 60

print(f"\n{SEP}")
print(f"  HASIL ANALISIS RUTE  :  {start_node}  →  {target_node}")
print(SEP)

print("\n[DIJKSTRA]  (Jalur terpendek berbobot)")
print(
    f"   Jalur   : {' → '.join(dijkstra_path) if dijkstra_path else 'Tidak ditemukan'}")
print(f"   Bobot   : {dijkstra_dist} km")
print(
    f"   Langkah : {len(dijkstra_path) - 1 if dijkstra_path else 0} lompatan")

print("\n[BFS]  (Lompatan paling sedikit)")
print(
    f"   Jalur   : {' → '.join(bfs_path) if bfs_path else 'Tidak ditemukan'}")
print(f"   Langkah : {bfs_steps} lompatan")
print(f"   Bobot   : {bfs_weight} km")

print("\n[DFS]  (Penelusuran mendalam)")
print(
    f"   Jalur   : {' → '.join(dfs_path) if dfs_path else 'Tidak ditemukan'}")
print(f"   Bobot   : {dfs_weight} km")
print(f"   Langkah : {len(dfs_path) - 1 if dfs_path else 0} lompatan")
print(f"   Urutan kunjungan: {' → '.join(dfs_order)}")

print(f"\n{SEP}")
print("  RINGKASAN PERBANDINGAN")
print(SEP)
print(f"  {'Algoritma':<12} {'Bobot':>8} {'Lompatan':>10}")
print(f"  {'─'*12} {'─'*8} {'─'*10}")
print(f"  {'Dijkstra':<12} {dijkstra_dist:>8} {len(dijkstra_path)-1 if dijkstra_path else 0:>10}")
print(f"  {'BFS':<12} {bfs_weight:>8} {bfs_steps:>10}")
print(f"  {'DFS':<12} {dfs_weight:>8} {len(dfs_path)-1 if dfs_path else 0:>10}")
print(SEP)


# ─────────────────────────────────────────────
#  BUAT GRAF NetworkX
# ─────────────────────────────────────────────
G = nx.Graph()
for node in graph_simulation:
    for neighbor, weight in graph_simulation[node]:
        G.add_edge(node, neighbor, weight=weight)

pos = nx.spring_layout(G, seed=42, k=2.0)
edge_labels = nx.get_edge_attributes(G, "weight")


# ─────────────────────────────────────────────
#  VISUALISASI — 4 panel
# ─────────────────────────────────────────────
fig = plt.figure(figsize=(22, 16), facecolor="#f8f9fa")
fig.suptitle(
    f"Komparasi Algoritma Pencarian Jalur  |  {start_node} → {target_node}",
    fontsize=18, fontweight="bold", color="#2d3436", y=0.98
)

# Panel atas: graf penuh (referensi)
ax_full = fig.add_subplot(2, 3, (1, 3))
all_node_colors = []
for node in G.nodes():
    if node == start_node:
        all_node_colors.append("#2ecc71")
    elif node == target_node:
        all_node_colors.append("#e74c3c")
    else:
        all_node_colors.append("#dfe6e9")

nx.draw_networkx_nodes(G, pos, ax=ax_full, node_size=800,
                       node_color=all_node_colors, linewidths=1.5, edgecolors="#2d3436")
nx.draw_networkx_edges(G, pos, ax=ax_full, width=1.5,
                       edge_color="#b2bec3", alpha=0.6)
nx.draw_networkx_labels(G, pos, ax=ax_full, font_size=9,
                        font_weight="bold", font_color="#2d3436")
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax_full,
                             font_size=6.5, font_color="#636e72",
                             bbox=dict(boxstyle="round,pad=0.2", fc="white", alpha=0.7))

ax_full.set_title("Graf Lengkap — Semua Node & Bobot", fontsize=13,
                  fontweight="bold", color="#2d3436", pad=10)
ax_full.axis("off")

legend_handles = [
    mpatches.Patch(color="#2ecc71", label=f"Start ({start_node})"),
    mpatches.Patch(color="#e74c3c", label=f"Target ({target_node})"),
    mpatches.Patch(color="#dfe6e9", label="Node lain"),
]
ax_full.legend(handles=legend_handles, loc="upper right",
               framealpha=0.9, fontsize=9)

# Panel bawah: 3 algoritma
configs = [
    (dijkstra_path, "#27ae60",
     f"[DIJKSTRA]\nBobot: {dijkstra_dist} km | {len(dijkstra_path)-1 if dijkstra_path else 0} lompatan"),
    (bfs_path,      "#2980b9",
     f"[BFS]\nBobot: {bfs_weight} km | {bfs_steps} lompatan"),
    (dfs_path,      "#e67e22",
     f"[DFS]\nBobot: {dfs_weight} km | {len(dfs_path)-1 if dfs_path else 0} lompatan"),
]

for idx, (path, color, title) in enumerate(configs):
    ax = fig.add_subplot(2, 3, idx + 4)
    draw_graph(G, pos, ax, title, path, start_node,
               target_node, color, all_node_colors, edge_labels)

plt.tight_layout(rect=(0, 0, 1, 0.96))
output_path = os.path.join(os.path.dirname(
    os.path.abspath(__file__)), "graph_visualization.png")
plt.savefig(output_path, dpi=150, bbox_inches="tight", facecolor="#f8f9fa")
plt.show()
print(f"\n[INFO] Visualisasi disimpan ke: {output_path}")
