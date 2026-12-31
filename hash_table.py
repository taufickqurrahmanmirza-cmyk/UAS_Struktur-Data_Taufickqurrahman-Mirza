
# Mengecek apakah sebuah bilangan prima
def adalah_prima(n):
    if n < 2:
        return False

    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1

    return True


# Mencari bilangan prima pertama yang >= n
# (ukuran tabel dibuat prima agar sebaran indeks lebih merata)
def prima_berikutnya(n):
    while not adalah_prima(n):
        n += 1

    return n


# Node untuk Linked List
class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


# Class Hash Table (Separate Chaining)
class HashTable:
    def __init__(self, kapasitas=11, tampilkan_log=False):
        self.kapasitas = kapasitas
        self.jumlah_data = 0
        self.tabel = [None] * kapasitas
        self.batas_load_factor = 0.75
        self.tampilkan_log = tampilkan_log

        # Jumlah collision yang terjadi saat insert (kumulatif)
        self.total_collision = 0

        # Catatan setiap kejadian resizing (untuk analisis)
        self.riwayat_resize = []

    # Fungsi Hash Custom (polynomial hash, pengali 31)
    def hash_function(self, key):
        hasil = 0
        for karakter in key:
            hasil = (hasil * 31 + ord(karakter)) % self.kapasitas
        return hasil

    # Menghitung Load Factor
    def load_factor(self):
        return self.jumlah_data / self.kapasitas

    # Menghitung panjang rantai pada satu indeks
    def panjang_rantai(self, indeks):
        jumlah = 0
        sekarang = self.tabel[indeks]

        while sekarang is not None:
            jumlah += 1
            sekarang = sekarang.next

        return jumlah

    # Menghitung collision pada tabel saat ini
    # (jumlah data yang berbagi laci dengan data lain)
    def hitung_collision(self):
        total = 0

        for indeks in range(self.kapasitas):
            jumlah = self.panjang_rantai(indeks)

            if jumlah > 1:
                total += jumlah - 1

        return total

    # Panjang rantai terpanjang pada tabel saat ini
    def rantai_terpanjang(self):
        terpanjang = 0

        for indeks in range(self.kapasitas):
            terpanjang = max(terpanjang, self.panjang_rantai(indeks))

        return terpanjang

    # Menghitung jumlah perbandingan key yang dibutuhkan untuk
    # menemukan sebuah key (mengukur panjang penelusuran rantai)
    def langkah_cari(self, key):
        indeks = self.hash_function(key)
        sekarang = self.tabel[indeks]
        langkah = 0

        while sekarang is not None:
            langkah += 1

            if sekarang.key == key:
                return langkah

            sekarang = sekarang.next

        return langkah

    # Menyisipkan node baru di depan rantai (dipakai saat rehashing)
    def _sisip_baru(self, key, value):
        indeks = self.hash_function(key)

        node_baru = Node(key, value)
        node_baru.next = self.tabel[indeks]
        self.tabel[indeks] = node_baru
        self.jumlah_data += 1

    # Fungsi Insert
    def insert(self, key, value):
        indeks = self.hash_function(key)

        # Jika resi sudah ada, cukup perbarui datanya
        sekarang = self.tabel[indeks]
        while sekarang is not None:
            if sekarang.key == key:
                sekarang.value = value
                return

            sekarang = sekarang.next

        # Memeriksa collision (laci sudah terisi)
        if self.tabel[indeks] is not None:
            self.total_collision += 1

            if self.tampilkan_log:
                print(f"Collision terjadi pada indeks {indeks}")

        self._sisip_baru(key, value)

        # Memeriksa Load Factor
        if self.load_factor() > self.batas_load_factor:
            self.resize()

    # Fungsi Search
    def search(self, key):
        indeks = self.hash_function(key)
        sekarang = self.tabel[indeks]

        while sekarang is not None:
            if sekarang.key == key:
                return sekarang.value

            sekarang = sekarang.next

        return None

    # Fungsi Delete
    def delete(self, key):
        indeks = self.hash_function(key)
        sekarang = self.tabel[indeks]
        sebelumnya = None

        while sekarang is not None:
            if sekarang.key == key:

                if sebelumnya is None:
                    self.tabel[indeks] = sekarang.next
                else:
                    sebelumnya.next = sekarang.next

                self.jumlah_data -= 1
                print(f"Paket {key} berhasil dihapus.")
                return True

            sebelumnya = sekarang
            sekarang = sekarang.next

        print(f"Paket {key} tidak ditemukan.")
        return False

    # Dynamic Resizing dan Rehashing
    def resize(self):
        # Catat kondisi sebelum resizing
        kapasitas_lama = self.kapasitas
        data_saat_ini = self.jumlah_data
        lf_sebelum = self.load_factor()
        collision_sebelum = self.hitung_collision()

        tabel_lama = self.tabel

        # Resizing: ukuran baru = bilangan prima setelah 2 x ukuran lama
        self.kapasitas = prima_berikutnya(kapasitas_lama * 2)
        self.tabel = [None] * self.kapasitas
        self.jumlah_data = 0

        # Rehashing: indeks setiap data dihitung ulang dengan ukuran baru
        for kepala in tabel_lama:
            sekarang = kepala

            while sekarang is not None:
                self._sisip_baru(sekarang.key, sekarang.value)
                sekarang = sekarang.next

        # Catat kondisi sesudah resizing
        self.riwayat_resize.append({
            "jumlah_data": data_saat_ini,
            "kapasitas_lama": kapasitas_lama,
            "kapasitas_baru": self.kapasitas,
            "lf_sebelum": lf_sebelum,
            "lf_sesudah": self.load_factor(),
            "collision_sebelum": collision_sebelum,
            "collision_sesudah": self.hitung_collision()
        })

        if self.tampilkan_log:
            print(
                f"Hash Table diperbesar: {kapasitas_lama} -> "
                f"{self.kapasitas}"
            )

    # Menampilkan seluruh data
    def tampilkan_semua(self):
        print("\n===== DATA PAKET =====")

        for i, kepala in enumerate(self.tabel):
            sekarang = kepala

            while sekarang is not None:
                print(f"Indeks {i}: {sekarang.key}")
                sekarang = sekarang.next

        print("======================")

    # Menampilkan statistik Hash Table
    def tampilkan_statistik(self):
        print("\n===== STATISTIK HASH TABLE =====")
        print(f"Kapasitas        : {self.kapasitas}")
        print(f"Jumlah data      : {self.jumlah_data}")
        print(f"Load Factor      : {self.load_factor():.2f}")
        print(f"Jumlah Collision : {self.hitung_collision()}")
        print(f"Rantai terpanjang: {self.rantai_terpanjang()}")
        print("================================")
