# Program Menentukan Nilai Huruf Mahasiswa

# Input nama dan nilai mahasiswa
nama = input("Masukkan nama mahasiswa: ")
nilai = int(input("Masukkan nilai angka: "))

# Menentukan nilai huruf
if nilai < 0 or nilai > 100:
    print("Nilai tidak valid")

elif nilai >= 85:
    huruf = "A"
    keterangan = "Sangat Baik"

elif nilai >= 75:
    huruf = "B"
    keterangan = "Baik"

elif nilai >= 65:
    huruf = "C"
    keterangan = "Cukup"

elif nilai >= 50:
    huruf = "D"
    keterangan = "Kurang"

else:
    huruf = "E"
    keterangan = "Sangat Kurang"

# Menampilkan hasil
if 0 <= nilai <= 100:
    print("\n===== HASIL NILAI MAHASISWA =====")
    print("Nama Mahasiswa:", nama)
    print("Nilai Angka:", nilai)
    print("Nilai Huruf:", huruf)
    print("Keterangan:", keterangan)