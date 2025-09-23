from Person import Person
from Cilok import Cilok
from NegaraEksportirCilok import NegaraEksportirCilok

# Kelas untuk merepresentasikan eksportir cilok. Merupakan turunan dari kelas Person.
class EksportirCilok(Person):
    # Konstruktor untuk inisialisasi objek EksportirCilok.
    def __init__(self, nama: str, alamat: str, no_ktp: str):
        super().__init__(nama, alamat, no_ktp)
        self.list_cilok = []
        self.list_negara_ekspor = []

    # Metode getter untuk mendapatkan daftar cilok yang diekspor.
    def get_list_cilok(self):
        return self.list_cilok

    # Metode setter untuk mengubah daftar cilok yang diekspor.
    def set_list_cilok(self, list_cilok: list):
        self.list_cilok = list_cilok

    # Metode getter untuk mendapatkan daftar negara tujuan ekspor.
    def get_list_negara_ekspor(self):
        return self.list_negara_ekspor

    # Metode setter untuk mengubah daftar negara tujuan ekspor.
    def set_list_negara_ekspor(self, list_negara_ekspor: list):
        self.list_negara_ekspor = list_negara_ekspor

    # Metode untuk menambahkan objek Cilok ke dalam daftar.
    def tambah_cilok(self, cilok: Cilok):
        self.list_cilok.append(cilok)

    # Metode untuk menambahkan objek NegaraEksportirCilok ke dalam daftar.
    def tambah_negara(self, negara: NegaraEksportirCilok):
        self.list_negara_ekspor.append(negara)

    # Metode untuk representasi string objek.
    def __str__(self):
        cilok = ", ".join(c.nama for c in self.list_cilok)
        negara = ", ".join(n.nama for n in self.list_negara_ekspor)
        return f"Eksportir {self.nama}, Cilok: [{cilok}], Negara: [{negara}]"