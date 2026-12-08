
# Nama  : [Sepmanto]
# NIM   : [22615018]
# Soal 1 - Kartu Peserta Praktikum

print("===== KARTU PESERTA PRAKTIKUM =====")

nama = input("Masukkan Nama  : ")
nim = input("Masukkan NIM   : ")
kelas = input("Masukkan Kelas : ")

# Membersihkan dan mengubah format data
nama = nama.strip().title()
kelas = kelas.strip().upper()

# Membuat kode peserta
kode = kelas + "-" + nim[-3:]

# Menampilkan kartu peserta
print("\n===================================")
print("       KARTU PESERTA PRAKTIKUM")
print("===================================")
print(f"{'Nama':<12}: {nama}")
print(f"{'NIM':<12}: {nim}")
print(f"{'Kelas':<12}: {kelas}")
print(f"{'Kode':<12}: {kode}")
print("===================================")
