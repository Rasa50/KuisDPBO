# Kelas untuk merepresentasikan kategori standar ekspor.
class KategoriStandarEkspor:
    # Konstruktor untuk inisialisasi objek KategoriStandarEkspor.
    def __init__(self, higienis: str, kualitas: str, packaging: str):
        self.level_higienis = higienis
        self.level_kualitas_bahan = kualitas
        self.level_packaging = packaging

    # Metode getter untuk mendapatkan level higienis.
    def get_higienis(self):
        return self.level_higienis

    # Metode setter untuk mengubah level higienis.
    def set_higienis(self, higienis: str):
        self.level_higienis = higienis

    # Metode getter untuk mendapatkan level kualitas bahan.
    def get_kualitas(self):
        return self.level_kualitas_bahan

    # Metode setter untuk mengubah level kualitas bahan.
    def set_kualitas(self, kualitas: str):
        self.level_kualitas_bahan = kualitas

    # Metode getter untuk mendapatkan level packaging.
    def get_packaging(self):
        return self.level_packaging

    # Metode setter untuk mengubah level packaging.
    def set_packaging(self, packaging: str):
        self.level_packaging = packaging

    # Metode untuk representasi string objek.
    def __str__(self):
        return f"Standar(Higienis={self.level_higienis}, Kualitas={self.level_kualitas_bahan}, Packaging={self.level_packaging})"