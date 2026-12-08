
# Nama  : [Sepmanto]
# NIM   : [22615018]
# Soal 4 - Antrean Konsultasi Mahasiswa

# Data antrean awal
antrean = ["Fani", "Gilang", "Hana"]

nama_baru = "Indra"
nama_prioritas = "Joko"

print("===== ANTREAN KONSULTASI =====")

# Menambahkan mahasiswa ke belakang antrean
antrean.append(nama_baru)

# Menambahkan mahasiswa prioritas ke depan
antrean.insert(0, nama_prioritas)

# Melayani mahasiswa pertama
dilayani = antrean.pop(0)

# Menampilkan hasil antrean
print("Mahasiswa yang dilayani :", dilayani)
print("Sisa antrean             :", antrean)
print("Jumlah orang tersisa     :", len(antrean))
print("Dua nama terdepan        :", antrean[:2])

print("==============================")
