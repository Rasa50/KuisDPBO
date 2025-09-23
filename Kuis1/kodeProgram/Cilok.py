# Import kelas IsianCilok
from IsianCilok import IsianCilok

# Kelas untuk merepresentasikan produk Cilok.
class Cilok:
    def __init__(self, kode: str, nama: str, isian: IsianCilok, harga: float, berat: float):
        self.kode = kode
        self.nama = nama
        self.isian = isian  # Atribut ini sekarang adalah objek dari kelas IsianCilok
        self.harga = harga
        self.berat = berat

    # Metode getter
    def get_kode(self):
        return self.kode

    def get_nama(self):
        return self.nama

    def get_isian(self):
        return self.isian

    def get_harga(self):
        return self.harga

    def get_berat(self):
        return self.berat

    # Metode setter
    def set_kode(self, kode: str):
        self.kode = kode

    def set_nama(self, nama: str):
        self.nama = nama

    def set_isian(self, isian: IsianCilok):
        self.isian = isian

    def set_harga(self, harga: float):
        self.harga = harga

    def set_berat(self, berat: float):
        self.berat = berat

    def __str__(self):
        # Tampilkan informasi isian cilok
        return f"Cilok[{self.kode}] {self.nama}, Isian: {self.isian.get_nama_isian()}, Harga: {self.harga}, Berat: {self.berat}g"