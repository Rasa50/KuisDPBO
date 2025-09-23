# Kelas dasar (parent class) untuk merepresentasikan entitas orang.
class Person:
    # Konstruktor untuk inisialisasi objek Person.
    def __init__(self, nama: str, alamat: str, no_ktp: str):
        self.nama = nama
        self.alamat = alamat
        self.no_ktp = no_ktp

    # Metode getter untuk mendapatkan nilai nama.
    def get_nama(self):
        return self.nama

    # Metode setter untuk mengubah nilai nama.
    def set_nama(self, nama: str):
        self.nama = nama

    # Metode getter untuk mendapatkan nilai alamat.
    def get_alamat(self):
        return self.alamat

    # Metode setter untuk mengubah nilai alamat.
    def set_alamat(self, alamat: str):
        self.alamat = alamat

    # Metode getter untuk mendapatkan nilai no_ktp.
    def get_no_ktp(self):
        return self.no_ktp

    # Metode setter untuk mengubah nilai no_ktp.
    def set_no_ktp(self, no_ktp: str):
        self.no_ktp = no_ktp

    # Metode untuk representasi string objek.
    def __str__(self):
        return f"{self.nama} ({self.no_ktp}) - {self.alamat}"