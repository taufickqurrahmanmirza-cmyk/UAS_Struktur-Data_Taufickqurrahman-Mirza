import matplotlib.pyplot as plt
import networkx as nx

# 1. Inisialisasi graf tidak berarah
G = nx.Graph()

# 2. Daftar sisi (edges) beserta bobot/jaraknya
edges = [
    ("A", "B", 120),
    ("A", "C", 150),
    ("A", "D", 200),
    ("B", "E", 100),
    ("B", "F", 180),
    ("C", "D", 90),
    ("C", "G", 130),
    ("D", "H", 160),
    ("E", "F", 80),
    ("E", "I", 210),
    ("F", "G", 110),
    ("F", "J", 190),
    ("G", "H", 100),
    ("G", "K", 170),
    ("H", "L", 140),
    ("I", "J", 120),
    ("J", "K", 150),
    ("K", "L", 100),
]

for u, v, w in edges:
  G.add_edge(u, v, weight=w)

# 3. Pengaturan koordinat posisi titik (node) agar tata letaknya rapi
pos = {
    "A": (0.0, 2.0),
    "B": (1.0, 4.2),
    "C": (1.5, 2.2),
    "D": (1.7, 0.2),
    "E": (2.5, 5.2),
    "F": (3.5, 3.6),
    "G": (3.5, 1.9),
    "H": (4.0, 0.2),
    "I": (4.0, 5.8),
    "J": (5.5, 4.5),
    "K": (6.2, 2.4),
    "L": (5.5, 0.5),
}

# 4. Pengaturan ukuran kanvas gambar
plt.figure(figsize=(14, 7.5))

# 5. Menggambar titik (nodes), garis (edges), dan label huruf
nx.draw_networkx_nodes(G, pos, node_size=1400, node_color="#ADD8E6")
nx.draw_networkx_edges(G, pos, width=1.2, edge_color="#222222")
nx.draw_networkx_labels(
    G, pos, font_size=12, font_weight="bold", font_color="#111111"
)

# 6. Menggambar angka bobot jarak di tengah garis
edge_labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=edge_labels,
    font_size=10,
    bbox=dict(facecolor="white", edgecolor="none", pad=2),
)

# 7. Menambahkan judul atas dan keterangan legenda bawah
plt.title(
    "CAMPUSLOGIX - PETA GRAPH UIN", fontsize=16, fontweight="bold", pad=15
)

keterangan = (
    "A=Gerbang Belakang  B=PKM  C=Masjid  =GB Faste   "
    "E=Rektorat  F=Perpustakaan  G=Fakultas Ekonomi  H=Fakultas Dakwah   "
    "I=Fakultas Psikologi   J=Fakultas Ushuluddin  K=Gedung Belajar Fasih   L=Lab Fakultas Pertanian"
)
plt.figtext(0.5, 0.03, keterangan, ha="center", fontsize=10, color="#222222")

# 8. Menghilangkan garis tepi sumbu dan menampilkan hasil
plt.axis("off")
plt.tight_layout(rect=[0, 0.06, 1, 0.96])
plt.show()