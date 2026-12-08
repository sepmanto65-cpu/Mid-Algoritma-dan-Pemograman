
# Nama  : [Sepmanto]
# NIM   : [22615018]
# Soal 2 - Nota Pembelian Paket Praktikum

print("===== KASIR PAKET PRAKTIKUM =====")

# Input data produk
nama_produk = input("Nama Paket : ")
harga = float(input("Harga Paket: Rp "))
jumlah = int(input("Jumlah Beli: "))

# Menyimpan nama dan harga dalam tuple
produk = (nama_produk, harga)

# Menghitung subtotal
subtotal = produk[1] * jumlah

# Menghitung diskon menggunakan satu if-else
if subtotal >= 150000:
    diskon = 0.10 * subtotal
else:
    diskon = 0

# Menghitung total pembayaran
bayar = subtotal - diskon

# Menampilkan nota
print("\n========== NOTA PEMBELIAN ==========")
print(f"{'Nama Paket':<18}: {produk[0]}")
print(f"{'Jumlah':<18}: {jumlah:>10}")
print(f"{'Harga':<18}: Rp {produk[1]:>12,.2f}")
print("------------------------------------")
print(f"{'Subtotal':<18}: Rp {subtotal:>12,.2f}")
print(f"{'Diskon':<18}: Rp {diskon:>12,.2f}")
print(f"{'Total Bayar':<18}: Rp {bayar:>12,.2f}")
print("====================================")
