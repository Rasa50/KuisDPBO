# Kelas untuk merepresentasikan isian cilok.
class IsianCilok:
    def __init__(self, kode_bahan_isian: str, nama_isian: str, status: str):
        self.kode_bahan_isian = kode_bahan_isian
        self.nama_isian = nama_isian
        self.status = status  # vegetarian/non-vegetarian

    # Metode getter
    def get_kode_bahan_isian(self):
        return self.kode_bahan_isian

    def get_nama_isian(self):
        return self.nama_isian

    def get_status(self):
        return self.status

    # Metode setter
    def set_kode_bahan_isian(self, kode_bahan_isian: str):
        self.kode_bahan_isian = kode_bahan_isian

    def set_nama_isian(self, nama_isian: str):
        self.nama_isian = nama_isian

    def set_status(self, status: str):
        self.status = status

    def __str__(self):
        return f"Isian[{self.kode_bahan_isian}] {self.nama_isian} ({self.status})"