
# Nama  : [Sepmanto]
# NIM   : [22615018]
# Soal 5 - Arsip Peserta Praktikum

# Data peserta awal
peserta_awal = ["Eko", "Fani", "Gilang"]
peserta_baru = "Hana"

# Menyusun nama menjadi satu baris per peserta
teks_awal = "\n".join(peserta_awal) + "\n"

# Menulis data awal menggunakan mode w
with open("peserta_praktikum.txt", "w", encoding="utf-8") as file:
    file.write(teks_awal)

# Menambahkan peserta baru menggunakan mode a
with open("peserta_praktikum.txt", "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# Membaca seluruh isi file menggunakan mode r
with open("peserta_praktikum.txt", "r", encoding="utf-8") as file:
    isi_file = file.read()

# Menampilkan hasil arsip
print("===== ARSIP PESERTA PRAKTIKUM =====")
print(isi_file)
print("===================================")
