# Import semua kelas yang diperlukan.
from PedagangCilok import PedagangCilok
from PenggemarCilok import PenggemarCilok
from EksportirCilok import EksportirCilok
from Cilok import Cilok
from TempatJualCilok import TempatJualCilok
from NegaraEksportirCilok import NegaraEksportirCilok
from KategoriStandarEkspor import KategoriStandarEkspor
from IsianCilok import IsianCilok

# Fungsi bantu untuk mencetak data dalam format tabel.
def print_table(title, data):
    print(f"\n--- {title} ---")
    headers = ["Tipe", "Nama/Kode", "Detail"]
    row_format = "{:<20} {:<20} {:<50}"
    print(row_format.format(*headers))
    print("-" * 90)
    for row in data:
        print(row_format.format(*row))
    print("-" * 90)

# Inisialisasi objek-objek

# Data Isian Cilok
isian1 = IsianCilok("I001", "Daging Ayam", "non-vegetarian")
isian2 = IsianCilok("I002", "Keju", "vegetarian")
isian3 = IsianCilok("I003", "Cabai", "vegetarian")

# Data Cilok
cilok1 = Cilok("C001", "Cilok Ayam", isian1, 2500, 60)
cilok2 = Cilok("C002", "Cilok Keju", isian2, 3000, 55)
cilok3 = Cilok("C003", "Cilok Mercon", isian3, 4000, 50)

# Data Pedagang
pedagang1 = PedagangCilok("Budi", "Bandung", "123")
pedagang1.tambah_cilok(cilok1)
pedagang1.tambah_cilok(cilok2)
pedagang1.tambah_cilok(cilok3)

pedagang2 = PedagangCilok("Santoso", "Jakarta", "456")
pedagang2.tambah_cilok(cilok1)
pedagang2.tambah_cilok(cilok2)

pedagang3 = PedagangCilok("Asep", "Surabaya", "789")
pedagang3.tambah_cilok(cilok3)
pedagang3.tambah_cilok(cilok1)
pedagang3.tambah_cilok(cilok2)

# Data Penggemar
penggemar1 = PenggemarCilok("Ani", "Jakarta", "111")
penggemar1.tambah_favorit(cilok2)
penggemar1.tambah_favorit(cilok3)
penggemar1.tambah_langganan(pedagang1)

penggemar2 = PenggemarCilok("Rian", "Bandung", "222")
penggemar2.tambah_favorit(cilok1)
penggemar2.tambah_favorit(cilok2)
penggemar2.tambah_langganan(pedagang1)

penggemar3 = PenggemarCilok("Riko", "Semarang", "333")
penggemar3.tambah_favorit(cilok3)
penggemar3.tambah_favorit(cilok1)
penggemar3.tambah_favorit(cilok2)
penggemar3.tambah_langganan(pedagang3)

# Data Standar & Negara Eksportir
standar1 = KategoriStandarEkspor("Tinggi", "Premium", "Bagus")
standar2 = KategoriStandarEkspor("Sedang", "Cukup", "Standar")
standar3 = KategoriStandarEkspor("Rendah", "Cukup", "Sederhana")

negara1 = NegaraEksportirCilok("Jepang")
negara1.tambah_standar(standar1)

negara2 = NegaraEksportirCilok("Amerika")
negara2.tambah_standar(standar2)

negara3 = NegaraEksportirCilok("Malaysia")
negara3.tambah_standar(standar3)

# Data Eksportir
eksportir1 = EksportirCilok("Tono", "Surabaya", "12345")
eksportir1.tambah_cilok(cilok1)
eksportir1.tambah_cilok(cilok2)
eksportir1.tambah_negara(negara1)

eksportir2 = EksportirCilok("Rahmat", "Bandung", "54321")
eksportir2.tambah_cilok(cilok3)
eksportir2.tambah_negara(negara2)

eksportir3 = EksportirCilok("Alex", "Jakarta", "98765")
eksportir3.tambah_cilok(cilok1)
eksportir3.tambah_cilok(cilok2)
eksportir3.tambah_cilok(cilok3)
eksportir3.tambah_negara(negara3)

# Data Tempat Jual
tempat1 = TempatJualCilok("Pasar Senen")
tempat1.tambah_cilok(cilok1)
tempat1.tambah_cilok(cilok2)

tempat2 = TempatJualCilok("Alun-alun Bandung")
tempat2.tambah_cilok(cilok1)
tempat2.tambah_cilok(cilok3)

tempat3 = TempatJualCilok("Cfd Sudirman")
tempat3.tambah_cilok(cilok3)
tempat3.tambah_cilok(cilok1)

# --- Tampilkan Data Awal ---
print_table("Data Awal", [
    ("Cilok 1", cilok1.get_nama(), f"Isian: {cilok1.get_isian().get_nama_isian()}, Harga: {cilok1.get_harga()}"),
    ("Cilok 2", cilok2.get_nama(), f"Isian: {cilok2.get_isian().get_nama_isian()}, Harga: {cilok2.get_harga()}"),
    ("Cilok 3", cilok3.get_nama(), f"Isian: {cilok3.get_isian().get_nama_isian()}, Harga: {cilok3.get_harga()}"),
    ("Pedagang 1", pedagang1.get_nama(), f"Alamat: {pedagang1.get_alamat()}, Jual: {', '.join(c.get_nama() for c in pedagang1.get_list_cilok())}"),
    ("Pedagang 2", pedagang2.get_nama(), f"Alamat: {pedagang2.get_alamat()}, Jual: {', '.join(c.get_nama() for c in pedagang2.get_list_cilok())}"),
    ("Pedagang 3", pedagang3.get_nama(), f"Alamat: {pedagang3.get_alamat()}, Jual: {', '.join(c.get_nama() for c in pedagang3.get_list_cilok())}"),
    ("Penggemar 1", penggemar1.get_nama(), f"Alamat: {penggemar1.get_alamat()}, Favorit: {', '.join(c.get_nama() for c in penggemar1.get_list_cilok_favorit())}"),
    ("Penggemar 2", penggemar2.get_nama(), f"Alamat: {penggemar2.get_alamat()}, Favorit: {', '.join(c.get_nama() for c in penggemar2.get_list_cilok_favorit())}"),
    ("Eksportir 1", eksportir1.get_nama(), f"Alamat: {eksportir1.get_alamat()}, Negara: {', '.join(n.get_nama() for n in eksportir1.get_list_negara_ekspor())}"),
    ("Eksportir 2", eksportir2.get_nama(), f"Alamat: {eksportir2.get_alamat()}, Negara: {', '.join(n.get_nama() for n in eksportir2.get_list_negara_ekspor())}"),
    ("Tempat 1", tempat1.get_lokasi(), f"Menjual: {', '.join(c.get_nama() for c in tempat1.get_list_cilok())}"),
    ("Tempat 2", tempat2.get_lokasi(), f"Menjual: {', '.join(c.get_nama() for c in tempat2.get_list_cilok())}"),
    ("Tempat 3", tempat3.get_lokasi(), f"Menjual: {', '.join(c.get_nama() for c in tempat3.get_list_cilok())}")
])

# --- Uji Get-Set ---
print("\n--- Uji Get/Set ---")
print("Mengubah data:")
print(f"  - Mengubah harga Cilok 3 dari {cilok3.get_harga()} menjadi 4500")
cilok3.set_harga(4500)
print(f"  - Mengubah alamat Pedagang 2 dari {pedagang2.get_alamat()} menjadi 'Surabaya'")
pedagang2.set_alamat("Surabaya")
print(f"  - Mengubah nama Penggemar 3 dari {penggemar3.get_nama()} menjadi 'Riko Adi'")
penggemar3.set_nama("Riko Adi")
print(f"  - Mengubah nama Negara 2 dari {negara2.get_nama()} menjadi 'Singapura'")
negara2.set_nama("Singapura")
print(f"  - Mengubah lokasi Tempat 3 dari {tempat3.get_lokasi()} menjadi 'Pasar Baru'")
tempat3.set_lokasi("Pasar Baru")
print(f"  - Mengubah status isian Cilok 2 dari '{cilok2.get_isian().get_status()}' menjadi 'non-vegetarian'")
cilok2.get_isian().set_status("non-vegetarian")

# --- Tampilkan Data Akhir ---
print_table("Data Akhir Setelah Perubahan", [
    ("Cilok 1", cilok1.get_nama(), f"Isian: {cilok1.get_isian().get_nama_isian()}, Harga: {cilok1.get_harga()}"),
    ("Cilok 2", cilok2.get_nama(), f"Isian: {cilok2.get_isian().get_nama_isian()}, Harga: {cilok2.get_harga()}"),
    ("Cilok 3", cilok3.get_nama(), f"Isian: {cilok3.get_isian().get_nama_isian()}, Harga: {cilok3.get_harga()}"),
    ("Pedagang 1", pedagang1.get_nama(), f"Alamat: {pedagang1.get_alamat()}, Jual: {', '.join(c.get_nama() for c in pedagang1.get_list_cilok())}"),
    ("Pedagang 2", pedagang2.get_nama(), f"Alamat: {pedagang2.get_alamat()}, Jual: {', '.join(c.get_nama() for c in pedagang2.get_list_cilok())}"),
    ("Pedagang 3", pedagang3.get_nama(), f"Alamat: {pedagang3.get_alamat()}, Jual: {', '.join(c.get_nama() for c in pedagang3.get_list_cilok())}"),
    ("Penggemar 1", penggemar1.get_nama(), f"Alamat: {penggemar1.get_alamat()}, Favorit: {', '.join(c.get_nama() for c in penggemar1.get_list_cilok_favorit())}"),
    ("Penggemar 2", penggemar2.get_nama(), f"Alamat: {penggemar2.get_alamat()}, Favorit: {', '.join(c.get_nama() for c in penggemar2.get_list_cilok_favorit())}"),
    ("Eksportir 1", eksportir1.get_nama(), f"Alamat: {eksportir1.get_alamat()}, Negara: {', '.join(n.get_nama() for n in eksportir1.get_list_negara_ekspor())}"),
    ("Eksportir 2", eksportir2.get_nama(), f"Alamat: {eksportir2.get_alamat()}, Negara: {', '.join(n.get_nama() for n in eksportir2.get_list_negara_ekspor())}"),
    ("Tempat 1", tempat1.get_lokasi(), f"Menjual: {', '.join(c.get_nama() for c in tempat1.get_list_cilok())}"),
    ("Tempat 2", tempat2.get_lokasi(), f"Menjual: {', '.join(c.get_nama() for c in tempat2.get_list_cilok())}"),
    ("Tempat 3", tempat3.get_lokasi(), f"Menjual: {', '.join(c.get_nama() for c in tempat3.get_list_cilok())}")
])