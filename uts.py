# Program Menghitung Diskon Pembelian

# Input data pelanggan
nama = input("Masukkan nama pelanggan: ")
total = int(input("Masukkan total pembelian: Rp"))

# Menentukan diskon
if total > 500000:
    diskon = 15
elif total >= 250000:
    diskon = 10
else:
    diskon = 0

# Menghitung jumlah diskon
jumlah_diskon = total * diskon / 100

# Menghitung total pembayaran
total_pembayaran = total - jumlah_diskon

# Menampilkan hasil
print("\n===== HASIL PEMBELIAN =====")
print("Nama pelanggan:", nama)
print("Total pembelian: Rp", format(total, ",.0f").replace(",", "."))
print("Diskon:", diskon, "%")
print("Jumlah diskon: Rp", format(jumlah_diskon, ",.0f").replace(",", "."))
print("Total pembayaran: Rp", format(total_pembayaran, ",.0f").replace(",", "."))