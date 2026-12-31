import csv
import os

from paket import Paket

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

FILE_PAKET = os.path.join(DATA_DIR, "data_paket.csv")
FILE_GEDUNG = os.path.join(DATA_DIR, "data_gedung.csv")
FILE_GRAF = os.path.join(DATA_DIR, "data_graf.csv")


# Membuat dataset otomatis untuk pengujian
def buat_dataset(jumlah=100):
    data = []

    for i in range(1, jumlah + 1):
        paket = Paket(
            f"PKG-2026-{i:04d}",
            f"Pengirim {i}",
            f"Penerima {i}",
            chr(65 + (i % 12)),
            (i % 10) + 0.5
        )

        data.append(paket)

    return data


# Membaca data paket dari CSV
def muat_csv(nama_file):
    data = []

    with open(
        nama_file,
        mode="r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        for baris in reader:
            baris = {
                str(k).strip().lower(): v
                for k, v in baris.items()
                if k is not None
            }

            paket = Paket(
                baris["resi"],
                baris["pengirim"],
                baris["penerima"],
                baris["gedung_tujuan"],
                float(baris["berat"]),
                baris.get("status", "Menunggu")
            )

            data.append(paket)

    return data
