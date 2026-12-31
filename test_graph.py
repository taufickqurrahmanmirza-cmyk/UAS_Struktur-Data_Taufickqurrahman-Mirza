from graph import Graph

# Membuat Graph dari berkas CSV (data_gedung.csv dan data_graf.csv)
kampus = Graph.dari_csv()

# Menampilkan Graph
kampus.tampilkan_graph()

# Menguji BFS
print("\n===== PENGUJIAN BFS =====")

hasil_bfs, urutan_bfs = kampus.bfs("A", "L")

print("Urutan kunjungan BFS:", urutan_bfs)

if hasil_bfs:
    print("Rute BFS:", " -> ".join(hasil_bfs))
    print("Jarak rute:", kampus.hitung_jarak(hasil_bfs), "meter")

# Menguji DFS
print("\n===== PENGUJIAN DFS =====")

hasil_dfs = kampus.dfs("A")

print("Urutan kunjungan DFS:", hasil_dfs)

# Statistik Graph
print("\n===== STATISTIK GRAPH =====")
print("Jumlah Vertex:", len(kampus.adjacency_list))
print("Jumlah Edge:", len(kampus.jalur))
