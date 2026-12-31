import time

from hash_table import HashTable
from dataset import muat_csv, buat_dataset, FILE_PAKET

KAPASITAS_AWAL = 11


# Mengukur waktu pencarian (mikrodetik per pencarian).
# Pencarian diulang berkali-kali dan diambil percobaan tercepat
# supaya hasil tidak dipengaruhi gangguan sesaat komputer.
def ukur_pencarian(ht, dataset, ulang=500, percobaan=3):
    # Pemanasan
    for paket in dataset:
        ht.search(paket.resi)

    terbaik = None

    for _ in range(percobaan):
        mulai = time.perf_counter()

        for _ in range(ulang):
            for paket in dataset:
                ht.search(paket.resi)

        selesai = time.perf_counter()

        per_cari = (selesai - mulai) / (ulang * len(dataset)) * 1_000_000

        if terbaik is None or per_cari < terbaik:
            terbaik = per_cari

    return terbaik


# Rata-rata jumlah perbandingan key per pencarian
# (ukuran pasti, tidak terpengaruh kecepatan komputer)
def rata_perbandingan(ht, dataset):
    total = sum(ht.langkah_cari(paket.resi) for paket in dataset)
    return total / len(dataset)


# Membuat tabel berkapasitas tetap (tanpa resizing) berisi data tertentu
def buat_tabel_tetap(kapasitas, data):
    ht = HashTable(kapasitas)
    ht.batas_load_factor = 999

    for paket in data:
        ht.insert(paket.resi, paket)

    return ht


# Membaca dataset (dibuat otomatis jika berkas CSV belum ada)
try:
    dataset = muat_csv(FILE_PAKET)
except FileNotFoundError:
    dataset = buat_dataset(100)

# 1. Tabel TANPA resizing (kapasitas tetap)
ht_tanpa = buat_tabel_tetap(KAPASITAS_AWAL, dataset)

# 2. Tabel DENGAN resizing otomatis
ht_resize = HashTable(KAPASITAS_AWAL)

for paket in dataset:
    ht_resize.insert(paket.resi, paket)

waktu_tanpa = ukur_pencarian(ht_tanpa, dataset)
waktu_resize = ukur_pencarian(ht_resize, dataset)


# ==============================
# A. SETIAP KEJADIAN RESIZING
# ==============================
print("\n===== PENGUJIAN HASH TABLE =====")
print(f"Jumlah data uji : {len(dataset)}")
print(f"Kapasitas awal  : {KAPASITAS_AWAL}")

print("\n--- A. KONDISI SEBELUM -> SESUDAH SETIAP RESIZING ---")
print(
    f"{'No':<4}{'Data':<6}{'Kapasitas':<13}{'Load Factor':<15}"
    f"{'Collision':<12}{'Banding/cari':<15}{'Waktu (us)':<13}"
)

for no, r in enumerate(ht_resize.riwayat_resize, start=1):
    n = r["jumlah_data"]
    data_n = dataset[:n]

    # Rekonstruksi kondisi tepat sebelum dan sesudah resizing
    sebelum = buat_tabel_tetap(r["kapasitas_lama"], data_n)
    sesudah = buat_tabel_tetap(r["kapasitas_baru"], data_n)

    b1 = rata_perbandingan(sebelum, data_n)
    b2 = rata_perbandingan(sesudah, data_n)
    w1 = ukur_pencarian(sebelum, data_n, ulang=300)
    w2 = ukur_pencarian(sesudah, data_n, ulang=300)

    kapasitas = f"{r['kapasitas_lama']}->{r['kapasitas_baru']}"
    lf = f"{r['lf_sebelum']:.2f}->{r['lf_sesudah']:.2f}"
    coll = f"{r['collision_sebelum']}->{r['collision_sesudah']}"
    banding = f"{b1:.2f}->{b2:.2f}"
    waktu = f"{w1:.2f}->{w2:.2f}"

    print(
        f"{no:<4}{n:<6}{kapasitas:<13}{lf:<15}{coll:<12}"
        f"{banding:<15}{waktu:<13}"
    )

# ==============================
# B. PERBANDINGAN AKHIR
# ==============================
print("\n--- B. PERBANDINGAN AKHIR (100 DATA) ---")
print(f"{'':<26}{'Tanpa resizing':<18}{'Dengan resizing':<18}")
print(f"{'Kapasitas':<26}{ht_tanpa.kapasitas:<18}{ht_resize.kapasitas:<18}")
print(
    f"{'Load factor':<26}{ht_tanpa.load_factor():<18.2f}"
    f"{ht_resize.load_factor():<18.2f}"
)
print(
    f"{'Collision':<26}{ht_tanpa.hitung_collision():<18}"
    f"{ht_resize.hitung_collision():<18}"
)
print(
    f"{'Rantai terpanjang':<26}{ht_tanpa.rantai_terpanjang():<18}"
    f"{ht_resize.rantai_terpanjang():<18}"
)
print(
    f"{'Perbandingan per cari':<26}"
    f"{rata_perbandingan(ht_tanpa, dataset):<18.2f}"
    f"{rata_perbandingan(ht_resize, dataset):<18.2f}"
)
print(
    f"{'Waktu cari (us/cari)':<26}{waktu_tanpa:<18.2f}{waktu_resize:<18.2f}"
)
print(
    f"{'Jumlah resizing':<26}{0:<18}{len(ht_resize.riwayat_resize):<18}"
)

# ==============================
# C. UJI TAMBAHAN DENGAN DATA LEBIH BANYAK
# (pada 100 data, waktu menghitung hash lebih dominan daripada
#  waktu menelusuri rantai, sehingga selisih waktu sangat kecil)
# ==============================
JUMLAH_BESAR = 5000
data_besar = buat_dataset(JUMLAH_BESAR)

tanpa_besar = buat_tabel_tetap(KAPASITAS_AWAL, data_besar)
resize_besar = HashTable(KAPASITAS_AWAL)

for paket in data_besar:
    resize_besar.insert(paket.resi, paket)

w_tanpa_besar = ukur_pencarian(tanpa_besar, data_besar, ulang=2, percobaan=2)
w_resize_besar = ukur_pencarian(resize_besar, data_besar, ulang=20, percobaan=2)

print(f"\n--- C. UJI TAMBAHAN ({JUMLAH_BESAR} DATA) ---")
print(f"{'':<26}{'Tanpa resizing':<18}{'Dengan resizing':<18}")
print(
    f"{'Kapasitas':<26}{tanpa_besar.kapasitas:<18}"
    f"{resize_besar.kapasitas:<18}"
)
print(
    f"{'Perbandingan per cari':<26}"
    f"{rata_perbandingan(tanpa_besar, data_besar):<18.2f}"
    f"{rata_perbandingan(resize_besar, data_besar):<18.2f}"
)
print(
    f"{'Waktu cari (us/cari)':<26}{w_tanpa_besar:<18.2f}"
    f"{w_resize_besar:<18.2f}"
)

print("\n===== PENGUJIAN SELESAI =====")
