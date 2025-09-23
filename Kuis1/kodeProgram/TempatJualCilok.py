from Cilok import Cilok

# Kelas untuk merepresentasikan tempat penjualan cilok.
class TempatJualCilok:
    # Konstruktor untuk inisialisasi objek TempatJualCilok.
    def __init__(self, lokasi: str):
        self.lokasi = lokasi
        self.list_cilok = []

    # Metode getter untuk mendapatkan lokasi tempat jual.
    def get_lokasi(self):
        return self.lokasi

    # Metode setter untuk mengubah lokasi tempat jual.
    def set_lokasi(self, lokasi: str):
        self.lokasi = lokasi

    # Metode getter untuk mendapatkan daftar cilok yang dijual.
    def get_list_cilok(self):
        return self.list_cilok

    # Metode setter untuk mengubah daftar cilok yang dijual.
    def set_list_cilok(self, list_cilok: list):
        self.list_cilok = list_cilok

    # Metode untuk menambahkan objek Cilok ke dalam daftar.
    def tambah_cilok(self, cilok: Cilok):
        self.list_cilok.append(cilok)

    # Metode untuk representasi string objek.
    def __str__(self):
        daftar = ", ".join(c.nama for c in self.list_cilok)
        return f"Tempat Jual {self.lokasi}, Menjual: [{daftar}]"