from KategoriStandarEkspor import KategoriStandarEkspor

# Kelas untuk merepresentasikan negara tujuan ekspor cilok.
class NegaraEksportirCilok:
    # Konstruktor untuk inisialisasi objek NegaraEksportirCilok.
    def __init__(self, nama: str):
        self.nama = nama
        self.standar_ekspor = []

    # Metode getter untuk mendapatkan nama negara.
    def get_nama(self):
        return self.nama

    # Metode setter untuk mengubah nama negara.
    def set_nama(self, nama: str):
        self.nama = nama

    # Metode getter untuk mendapatkan daftar standar ekspor.
    def get_standar_ekspor(self):
        return self.standar_ekspor

    # Metode setter untuk mengubah daftar standar ekspor.
    def set_standar_ekspor(self, standar_ekspor: list):
        self.standar_ekspor = standar_ekspor

    # Metode untuk menambahkan objek KategoriStandarEkspor ke dalam daftar.
    def tambah_standar(self, standar: KategoriStandarEkspor):
        self.standar_ekspor.append(standar)

    # Metode untuk representasi string objek.
    def __str__(self):
        standar = ", ".join(str(s) for s in self.standar_ekspor)
        return f"Negara: {self.nama}, Standar: [{standar}]"