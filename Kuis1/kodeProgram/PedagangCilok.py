from Person import Person
from Cilok import Cilok

# Kelas untuk merepresentasikan pedagang cilok. Merupakan turunan dari kelas Person.
class PedagangCilok(Person):
    # Konstruktor untuk inisialisasi objek PedagangCilok.
    def __init__(self, nama: str, alamat: str, no_ktp: str):
        super().__init__(nama, alamat, no_ktp)
        self.list_cilok = []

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
        return f"Pedagang {self.nama}, Jual: [{daftar}]"