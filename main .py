from paket import Paket
from hash_table import HashTable
from graph import Graph
from antrean import Queue
from dataset import muat_csv, FILE_PAKET


# ==================================
# INISIALISASI SISTEM
# ==================================

# Titik awal seluruh pengiriman
GERBANG_BELAKANG = "A"

hash_table = HashTable()
antrean = Queue() 
kampus = Graph.dari_csv()


# ==================================
# MENAMBAH DATA PAKET
# ==================================

def tambah_paket():

    print("\n===== TAMBAH PAKET =====")

    resi = input("Nomor Resi: ").strip()

    if not resi:
        print("Nomor resi tidak boleh kosong.")
        return

    if hash_table.search(resi) is not None:
        print("Nomor resi sudah terdaftar.")
        return

    pengirim = input("Nama Pengirim: ")
    penerima = input("Nama Penerima: ")

    print("\nDaftar Gedung:")
    for kode, nama in kampus.nama_gedung.items():
        print(f"{kode}. {nama}")

    gedung = input("Pilih Kode Gedung Tujuan: ").upper()

    if gedung not in kampus.nama_gedung:
        print("Kode gedung tidak ditemukan.")
        return

    try:
        berat = float(input("Berat Paket (kg): "))

        if berat <= 0:
            print("Berat harus lebih dari 0.")
            return

    except ValueError:
        print("Berat harus berupa angka.")
        return

    paket = Paket(
        resi,
        pengirim,
        penerima,
        gedung,
        berat
    )

    hash_table.insert(resi, paket)

    print("Paket berhasil ditambahkan.")


# ==================================
# MEMUAT DATASET 100 PAKET (CSV)
# ==================================

def muat_dataset():

    print("\n===== MUAT DATASET PAKET =====")

    try:
        data = muat_csv(FILE_PAKET)
    except FileNotFoundError:
        print("Berkas dataset tidak ditemukan:", FILE_PAKET)
        print("Jalankan dulu: python dataset.py")
        return

    ditambah = 0

    for paket in data:
        if hash_table.search(paket.resi) is None:
            hash_table.insert(paket.resi, paket)
            ditambah += 1

    print(f"{ditambah} paket berhasil dimuat dari CSV.")
    print("Kapasitas Hash Table:", hash_table.kapasitas)
    print("Load Factor:", round(hash_table.load_factor(), 2))


# ==================================
# MENCARI DATA PAKET
# ==================================

def cari_paket():

    print("\n===== CARI PAKET =====")

    resi = input("Masukkan Nomor Resi: ").strip()

    paket = hash_table.search(resi)

    if paket is None:
        print("Paket tidak ditemukan.")
    else:
        paket.tampilkan_info()


# ==================================
# MENGHAPUS DATA PAKET
# ==================================

def hapus_paket():

    resi = input("\nMasukkan Nomor Resi: ").strip()

    berhasil = hash_table.delete(resi)

    if berhasil:
        print("Data paket berhasil dihapus.")


# ==================================
# MENAMPILKAN SEMUA PAKET
# ==================================

def tampilkan_paket():

    if hash_table.jumlah_data == 0:
        print("Belum ada data paket.")
    else:
        hash_table.tampilkan_semua()


# ==================================
# MENAMPILKAN PETA KAMPUS
# ==================================

def tampilkan_peta():

    kampus.tampilkan_graph()


# ==================================
# MENCARI RUTE DENGAN BFS
# ==================================

def cari_rute():

    print("\n===== CARI RUTE PENGIRIMAN =====")

    resi = input("Masukkan Nomor Resi: ").strip()

    paket = hash_table.search(resi)

    if paket is None:
        print("Paket tidak ditemukan.")
        return

    tampilkan_rute(paket)


# Menampilkan rute BFS dari Pos Utama ke gedung tujuan sebuah paket
def tampilkan_rute(paket):

    tujuan = paket.gedung_tujuan

    print(
        f"Pos Awal: {GERBANG_BELAKANG} - "
        f"{kampus.nama_gedung[GERBANG_BELAKANG]}"
    )
    print(
        f"Tujuan: {tujuan} - "
        f"{kampus.nama_gedung[tujuan]}"
    )

    jalur, urutan = kampus.bfs(GERBANG_BELAKANG, tujuan)

    if jalur is None:
        print("Rute tidak ditemukan.")
        return None

    print("\nUrutan Kunjungan BFS:")
    print(" -> ".join(urutan))

    print("\nRute Pengiriman:")
    print(" -> ".join(jalur))

    jarak = kampus.hitung_jarak(jalur)

    print("Gedung Transit:", max(len(jalur) - 2, 0))
    print("Total Jarak:", jarak, "meter")

    return jalur


# ==================================
# PROSES PAKET TERPADU
# (Hash Table -> Graph BFS -> Hapus)
# ==================================

def proses_terpadu():

    print("\n===== PROSES PAKET TERPADU =====")

    resi = input("Masukkan Nomor Resi: ").strip()

    indeks = hash_table.hash_function(resi)
    paket = hash_table.search(resi)

    # Langkah 1: cari paket di Hash Table
    print("\n[1] Mencari data paket di HashTable")

    if paket is None:
        print(f"    Paket tidak ditemukan (laci indeks {indeks}).")
        return

    print(
        f"    Ketemu di indeks {indeks}, Gedung Tujuan = "
        f"{kampus.nama_gedung[paket.gedung_tujuan]}"
    )

    # Langkah 2: cari rute dengan BFS
    print("\n[2] Mencari rute menggunakan BFS")

    jalur = tampilkan_rute(paket)

    if jalur is None:
        return

    # Langkah 3: hapus data setelah paket selesai diantar
    print("\n[3] Menghapus data paket di HashTable")

    pilihan = input("    Paket sudah selesai diantar? (y/n): ").lower()

    if pilihan != "y":
        print("    Data paket tetap disimpan.")
        return

    hash_table.delete(resi)

    sisa = hash_table.panjang_rantai(indeks)

    if sisa == 0:
        print(f"    Isi HashTable indeks {indeks} kosong")
    else:
        print(
            f"    Indeks {indeks} masih berisi {sisa} paket lain "
            f"(collision)"
        )


# ==================================
# MENJELAJAHI GEDUNG DENGAN DFS
# ==================================

def telusuri_dfs():

    print("\n===== PENELUSURAN GEDUNG DFS =====")

    hasil = kampus.dfs(GERBANG_BELAKANG)

    for nomor, kode in enumerate(hasil, start=1):
        print(
            f"{nomor}. {kode} - "
            f"{kampus.nama_gedung[kode]}"
        )


# ==================================
# MENAMBAHKAN PAKET KE ANTREAN
# ==================================

def tambah_antrean():

    resi = input("\nMasukkan Nomor Resi: ").strip()

    paket = hash_table.search(resi)

    if paket is None:
        print("Paket tidak ditemukan.")
        return

    if paket.status != "Menunggu":
        print("Paket tidak dapat dimasukkan ke antrean.")
        return

    antrean.enqueue(paket)

    print("Paket berhasil masuk antrean.")


# ==================================
# MEMPROSES ANTREAN PENGIRIMAN
# ==================================

def proses_antrean():

    paket = antrean.dequeue()

    if paket is None:
        print("Antrean masih kosong.")
        return

    paket.status = "Selesai"

    print("\nPaket berhasil diproses.")
    print("Nomor Resi:", paket.resi)
    print("Penerima:", paket.penerima)
    print(
        "Gedung Tujuan:",
        kampus.nama_gedung[paket.gedung_tujuan]
    )

    jalur, urutan = kampus.bfs(
        GERBANG_BELAKANG,
        paket.gedung_tujuan
    )

    if jalur is not None:
        print("Rute:", " -> ".join(jalur))
        print(
            "Jarak:",
            kampus.hitung_jarak(jalur),
            "meter"
        )


# ==================================
# STATISTIK SISTEM
# ==================================

def statistik_sistem():

    print("\n===== STATISTIK CAMPUSLOGIX =====")

    print("Jumlah Paket:", hash_table.jumlah_data)
    print("Kapasitas Hash Table:", hash_table.kapasitas)
    print("Load Factor:", round(hash_table.load_factor(), 2))
    print("Collision:", hash_table.hitung_collision())
    print("Rantai Terpanjang:", hash_table.rantai_terpanjang())
    print("Jumlah Resizing:", len(hash_table.riwayat_resize))

    for r in hash_table.riwayat_resize:
        print(
            f"   - saat {r['jumlah_data']} data: "
            f"{r['kapasitas_lama']} -> {r['kapasitas_baru']} "
            f"(collision {r['collision_sebelum']} -> "
            f"{r['collision_sesudah']})"
        )

    print("Jumlah Gedung:", len(kampus.adjacency_list))
    print("Jumlah Jalur:", len(kampus.jalur))
    print("Jumlah Antrean:", antrean.size())


# ==================================
# MENU UTAMA
# ==================================

def menu_utama():

    while True:

        print("\n")
        print("=" * 42)
        print("       CAMPUSLOGIX SYSTEM")
        print("   SMART CAMPUS DELIVERY SYSTEM")
        print("=" * 42)

        print("1. Tambah Data Paket")
        print("2. Cari Data Paket")
        print("3. Hapus Data Paket")
        print("4. Tampilkan Semua Paket")
        print("5. Lihat Peta Kampus")
        print("6. Cari Rute Pengiriman (BFS)")
        print("7. Telusuri Gedung (DFS)")
        print("8. Tambah Paket ke Antrean")
        print("9. Proses Antrean Pengiriman")
        print("10. Tampilkan Antrean")
        print("11. Statistik Sistem")
        print("12. Muat Dataset 100 Paket (CSV)")
        print("13. Proses Paket Terpadu (Cari -> Rute -> Hapus)")
        print("0. Keluar")

        pilihan = input("\nPilih Menu: ")

        if pilihan == "1":
            tambah_paket()

        elif pilihan == "2":
            cari_paket()

        elif pilihan == "3":
            hapus_paket()

        elif pilihan == "4":
            tampilkan_paket()

        elif pilihan == "5":
            tampilkan_peta()

        elif pilihan == "6":
            cari_rute()

        elif pilihan == "7":
            telusuri_dfs()

        elif pilihan == "8":
            tambah_antrean()

        elif pilihan == "9":
            proses_antrean()

        elif pilihan == "10":
            antrean.tampilkan_antrean(
                lambda p: f"{p.resi} - {p.penerima}"
            )

        elif pilihan == "11":
            statistik_sistem()

        elif pilihan == "12":
            muat_dataset()

        elif pilihan == "13":
            proses_terpadu()

        elif pilihan == "0":
            print("Terima kasih telah menggunakan CampusLogix.")
            break

        else:
            print("Pilihan tidak valid. Silakan coba lagi.")


# Menjalankan aplikasi
if __name__ == "__main__":
    menu_utama()

# Memuat data paket dari CSV saat program dimulai
try:
    data_awal = muat_csv(FILE_PAKET)

    for paket in data_awal:
        hash_table.insert(paket.resi, paket)

    print(f"{len(data_awal)} paket berhasil dimuat.")

except FileNotFoundError:
    print("File data paket tidak ditemukan.")