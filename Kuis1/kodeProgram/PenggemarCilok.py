from Person import Person
from Cilok import Cilok
from PedagangCilok import PedagangCilok

# Kelas untuk merepresentasikan penggemar cilok. Merupakan turunan dari kelas Person.
class PenggemarCilok(Person):
    # Konstruktor untuk inisialisasi objek PenggemarCilok.
    def __init__(self, nama: str, alamat: str, no_ktp: str):
        super().__init__(nama, alamat, no_ktp)
        self.list_cilok_favorit = []
        self.list_pedagang_langganan = []

    # Metode getter untuk mendapatkan daftar cilok favorit.
    def get_list_cilok_favorit(self):
        return self.list_cilok_favorit

    # Metode setter untuk mengubah daftar cilok favorit.
    def set_list_cilok_favorit(self, list_cilok_favorit: list):
        self.list_cilok_favorit = list_cilok_favorit

    # Metode getter untuk mendapatkan daftar pedagang langganan.
    def get_list_pedagang_langganan(self):
        return self.list_pedagang_langganan

    # Metode setter untuk mengubah daftar pedagang langganan.
    def set_list_pedagang_langganan(self, list_pedagang_langganan: list):
        self.list_pedagang_langganan = list_pedagang_langganan

    # Metode untuk menambahkan objek Cilok ke dalam daftar favorit.
    def tambah_favorit(self, cilok: Cilok):
        self.list_cilok_favorit.append(cilok)

    # Metode untuk menambahkan objek PedagangCilok ke dalam daftar langganan.
    def tambah_langganan(self, pedagang: PedagangCilok):
        self.list_pedagang_langganan.append(pedagang)

    # Metode untuk representasi string objek.
    def __str__(self):
        favorit = ", ".join(c.nama for c in self.list_cilok_favorit)
        langganan = ", ".join(p.nama for p in self.list_pedagang_langganan)
        return f"Penggemar {self.nama}, Favorit: [{favorit}], Langganan: [{langganan}]"