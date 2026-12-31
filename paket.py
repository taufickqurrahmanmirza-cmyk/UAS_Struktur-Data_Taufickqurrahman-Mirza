
class Paket:
    def __init__(self, resi, pengirim, penerima, gedung_tujuan, berat, status="Menunggu"):
        self.resi = resi
        self.pengirim = pengirim
        self.penerima = penerima
        self.gedung_tujuan = gedung_tujuan
        self.berat = berat
        self.status = status

    def tampilkan_info(self):
        print(f"Nomor Resi    : {self.resi}")
        print(f"Pengirim      : {self.pengirim}")
        print(f"Penerima      : {self.penerima}")
        print(f"Gedung Tujuan : {self.gedung_tujuan}")
        print(f"Berat         : {self.berat} kg")
        print(f"Status        : {self.status}")
