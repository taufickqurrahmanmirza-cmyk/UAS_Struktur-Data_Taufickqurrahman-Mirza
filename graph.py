import csv
import os

from antrean import Queue

# Lokasi berkas data peta kampus
FOLDER = os.path.dirname(os.path.abspath(__file__))
FILE_GEDUNG = os.path.join(FOLDER, "data", "data_gedung.csv")
FILE_JALUR = os.path.join(FOLDER, "data", "data_graf.csv")


class Graph:
    def __init__(self):
        # Adjacency List
        self.adjacency_list = {}

        # Nama setiap gedung
        self.nama_gedung = {}

        # Daftar seluruh jalur (asal, tujuan, jarak), untuk visualisasi
        self.jalur = []

    # Membuat graph dari berkas CSV (data gedung dan data jalur)
    @classmethod
    def dari_csv(cls, file_gedung=FILE_GEDUNG, file_jalur=FILE_JALUR):
        graph = cls()

        with open(file_gedung, newline="", encoding="utf-8") as f:
            for baris in csv.DictReader(f):
                graph.tambah_gedung(baris["kode"], baris["nama"])

        with open(file_jalur, newline="", encoding="utf-8") as f:
            for baris in csv.DictReader(f):
                graph.add_edge(
                    baris["asal"],
                    baris["tujuan"],
                    int(baris["jarak"])
                )

        return graph

    # Menambahkan Vertex
    def tambah_gedung(self, kode, nama):
        self.nama_gedung[kode] = nama
        self.adjacency_list[kode] = []

    # Menambahkan Edge berbobot
    def add_edge(self, asal, tujuan, jarak):
        if asal not in self.adjacency_list:
            raise ValueError("Gedung asal tidak ditemukan")

        if tujuan not in self.adjacency_list:
            raise ValueError("Gedung tujuan tidak ditemukan")

        self.adjacency_list[asal].append((tujuan, jarak))
        self.adjacency_list[tujuan].append((asal, jarak))
        self.jalur.append((asal, tujuan, jarak))

    # Menampilkan seluruh Graph
    def tampilkan_graph(self):
        print("\n===== PETA GRAPH KAMPUS =====")

        for gedung, tetangga in self.adjacency_list.items():
            print(f"{gedung} - {self.nama_gedung[gedung]}")

            for tujuan, jarak in tetangga:
                print(f"   -> {tujuan} ({jarak} meter)")

    # Breadth-First Search (memakai Queue buatan sendiri)
    # Selalu mengembalikan (jalur, urutan_kunjungan);
    # jalur bernilai None jika tujuan tidak terjangkau
    def bfs(self, mulai, tujuan):
        if mulai not in self.adjacency_list:
            raise ValueError("Gedung awal tidak ditemukan")

        if tujuan not in self.adjacency_list:
            raise ValueError("Gedung tujuan tidak ditemukan")

        antrean = Queue()
        antrean.enqueue(mulai)

        visited = {mulai}
        parent = {mulai: None}
        urutan = []

        while not antrean.is_empty():
            sekarang = antrean.dequeue()
            urutan.append(sekarang)

            if sekarang == tujuan:
                break

            for tetangga, jarak in self.adjacency_list[sekarang]:
                if tetangga not in visited:
                    visited.add(tetangga)
                    parent[tetangga] = sekarang
                    antrean.enqueue(tetangga)

        if tujuan not in visited:
            return None, urutan

        # Menyusun kembali jalur dari tujuan ke awal
        jalur = []
        sekarang = tujuan

        while sekarang is not None:
            jalur.append(sekarang)
            sekarang = parent[sekarang]

        jalur.reverse()

        return jalur, urutan

    # Depth-First Search
    def dfs(self, mulai):
        if mulai not in self.adjacency_list:
            raise ValueError("Gedung awal tidak ditemukan")

        visited = set()
        urutan = []

        def telusuri(sekarang):
            visited.add(sekarang)
            urutan.append(sekarang)

            for tetangga, jarak in self.adjacency_list[sekarang]:
                if tetangga not in visited:
                    telusuri(tetangga)

        telusuri(mulai)

        return urutan

    # Menghitung jarak dari sebuah jalur
    def hitung_jarak(self, jalur):
        if not jalur or len(jalur) == 1:
            return 0

        total = 0

        for i in range(len(jalur) - 1):
            asal = jalur[i]
            tujuan = jalur[i + 1]

            for tetangga, jarak in self.adjacency_list[asal]:
                if tetangga == tujuan:
                    total += jarak
                    break

        return total
