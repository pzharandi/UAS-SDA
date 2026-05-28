# UAS-SDA

# Graph Pathfinding Simulation with Dijkstra, BFS, and DFS

## Deskripsi Project

Project ini merupakan simulasi pencarian jalur pada graf berbobot menggunakan tiga algoritma pencarian populer, yaitu:

* **Dijkstra Algorithm**
* **Breadth-First Search (BFS)**
* **Depth-First Search (DFS)**

Program dibuat menggunakan bahasa Python dan dilengkapi dengan visualisasi graf menggunakan library:

* `NetworkX`
* `Matplotlib`

Program akan meminta pengguna menentukan:

* **Node awal**
* **Node tujuan**

Kemudian sistem akan menampilkan hasil analisis rute berdasarkan masing-masing algoritma.

---

# Fitur Program

## 1. Algoritma Dijkstra

Digunakan untuk mencari:

* Jalur dengan bobot/jarak paling pendek
* Total jarak minimum

Output:

* Jalur terbaik
* Total jarak

---

## 2. Breadth-First Search (BFS)

Digunakan untuk mencari:

* Jalur dengan jumlah langkah/simpul paling sedikit

Output:

* Jalur BFS
* Jumlah level/lompatan

---

## 3. Depth-First Search (DFS)

Digunakan untuk:

* Eksplorasi graf secara mendalam

Output:

* Jalur DFS
* Urutan kunjungan node

---

## 4. Visualisasi Graf

Program akan menampilkan:

* Node awal berwarna hijau
* Node tujuan berwarna merah
* Node lainnya berwarna biru
* Bobot antar node

---

# Struktur Graf

Graf terdiri dari node:
A hingga Z

Setiap node memiliki:

* Tetangga (neighbor)
* Bobot/jarak

Contoh:

```python
"A": [("B", 4), ("C", 2), ("D", 7)]
```

Artinya:

* A ke B memiliki bobot 4
* A ke C memiliki bobot 2
* A ke D memiliki bobot 7

---

# Cara Menjalankan Program

## 1. Install Dependency

Pastikan Python sudah terinstall.

Install library yang dibutuhkan:

```bash
pip install matplotlib networkx
```

---

## 2. Jalankan Program

```bash
python main.py
```

---

## 3. Input Node

Contoh:

```text
Masukkan node awal (dari A hingga Z): A
Masukkan node tujuan (dari A hingga Z): Z
```

---

# Contoh Output

```text
=== ANALISIS KOMPARASI RUTE DARI A KE Z ===

[DIJKSTRA]
-> Jalur Terpilih : A -> C -> F -> K -> O -> S -> X -> Y -> Z
-> Total Jarak    : 21 km

[BFS]
-> Jalur Terpilih : A -> D -> H -> L -> Q -> V -> Z
-> Total Langkah  : 6 level

[DFS]
-> Jalur Terpilih : A -> B -> E -> I -> N -> S -> X -> T -> Y -> Z
-> Urutan Kunjungan: A -> B -> E -> I -> N -> S -> X -> T -> Y -> Z
```

---

# Penjelasan Algoritma

## Dijkstra

Algoritma greedy yang selalu memilih node dengan jarak minimum sementara.

Kelebihan:

* Akurat mencari shortest path berbobot

Kekurangan:

* Lebih kompleks dibanding BFS/DFS

---

## BFS (Breadth-First Search)

Menelusuri node berdasarkan level.

Kelebihan:

* Menemukan jalur dengan langkah paling sedikit

Kekurangan:

* Tidak mempertimbangkan bobot

---

## DFS (Depth-First Search)

Menelusuri graf sedalam mungkin sebelum backtracking.

Kelebihan:

* Cocok untuk eksplorasi

Kekurangan:

* Tidak menjamin jalur terbaik

---

# Visualisasi

Program menggunakan:

* `NetworkX` untuk membangun graf
* `Matplotlib` untuk visualisasi

Visualisasi membantu memahami:

* Hubungan antar node
* Jalur pencarian
* Bobot antar node

---

# Teknologi yang Digunakan

* Python 3
* NetworkX
* Matplotlib
* Heap Queue (`heapq`)
* Deque Collection (`collections.deque`)

---

# Author

Project dibuat untuk simulasi dan pembelajaran algoritma graf:

* Dijkstra
* BFS
* DFS

---
