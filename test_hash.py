
from paket import Paket
from hash_table import HashTable

# Membuat Hash Table kecil (kapasitas 7) agar collision dan resizing
# mudah diamati. tampilkan_log=True menampilkan pesan collision/resize.
ht = HashTable(kapasitas=7, tampilkan_log=True)

# Membuat data paket
data = [
    Paket("PKG-2026-001", "Ahmad", "Budi", "B", 2.5),
    Paket("PKG-2026-002", "Citra", "Dina", "C", 1.5),
    Paket("PKG-2026-003", "Rizki", "Andi", "D", 3.0),
    Paket("PKG-2026-008", "Sari", "Eko", "E", 0.8),
    Paket("PKG-2026-009", "Tono", "Fani", "F", 4.2),
    Paket("PKG-2026-004", "Umar", "Gita", "G", 1.1),
]

# Menguji Insert
# - PKG-2026-008 dan -009 sengaja bertabrakan dengan -001 dan -002
# - data ke-6 memicu resizing karena 6/7 > 0.75
print("\n--- INSERT PAKET ---")
for paket in data:
    ht.insert(paket.resi, paket)

# Menguji Search
print("\n--- SEARCH PAKET ---")
hasil = ht.search("PKG-2026-001")

if hasil:
    hasil.tampilkan_info()
else:
    print("Paket tidak ditemukan.")

# Menguji seluruh data
ht.tampilkan_semua()

# Menguji statistik
ht.tampilkan_statistik()

# Menguji Delete
print("\n--- DELETE PAKET ---")
ht.delete("PKG-2026-002")

# Menampilkan data setelah penghapusan
ht.tampilkan_semua()
ht.tampilkan_statistik()
