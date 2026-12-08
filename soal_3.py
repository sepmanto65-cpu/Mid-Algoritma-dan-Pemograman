
# Nama  : [Sepmanto]
# NIM   : [22615018]
# Soal 3 - Rekap Nilai Praktikum

# Data mahasiswa (nama, tugas, kuis)
data = [
    ("Dinda", 80, 90),
    ("Eko", 75, 85),
    ("Fani", 90, 88)
]

total = 0

print("========== REKAP NILAI PRAKTIKUM ==========")
print(f"{'Nama':<12}{'Tugas':>10}{'Kuis':>10}{'Nilai Akhir':>15}")
print("-" * 47)

# Memproses data menggunakan satu loop
for nama, tugas, kuis in data:

    akhir = (0.60 * tugas) + (0.40 * kuis)

    total = total + akhir

    print(f"{nama:<12}{tugas:>10.2f}{kuis:>10.2f}{akhir:>15.2f}")

# Menghitung rata-rata kelas
rata = total / len(data)

print("-" * 47)
print(f"{'Rata-rata Kelas':<32}{rata:>15.2f}")
print("============================================")
