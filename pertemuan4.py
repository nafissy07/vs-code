# 1
univ = input("Top 1 PTN: ")
print(univ, "Terbaik yey")

# 2
angka = input("Umur: ")
print("Umur gue itu:", angka)

# 3
a = input("Masukkan angka pertama: ")
b = input("Masukkan angka kedua: ")
print(a + b)

# 4
a = float(input("Masukkan: "))
b = float(input("Masukkan: "))
print("hasil perkalian:", a * b)

# 5
a = float(input("Masukkan sisi a: "))
b = float(input("Masukkan sisi b: "))
hypo = (a**2 + b**2) ** 0.5
print("Sisi miring segitiga adalah:", hypo)

# 6
a = float(input("Masukkan sisi a: "))
b = float(input("Masukkan sisi b: "))
print("Sisi miring segitiga adalah:", (a**2 + b**2) ** 0.5)

# 7
a = "planet"
b = "saturnus" 
print(a + " " + b)

# 8
rank = "7" 
print(rank * 3)

# 9
nilai = 77.7
print("Nilai akhir: " + str(nilai))

# 10
pecahan = 7.70 
print(type(pecahan))

# 11
a = float(input("Masukkan nilai a: "))
b = float(input("Masukkan nilai b: "))

print("Hasil penjumlahan:", a + b)
print("Hasil pengurangan:", a - b)
print("Hasil pembagian:", a / b)
print("Hasil perkalian:", a * b)
print("Selamat kamu sudah pintar matematika")

# 12
x = float(input("Masukkan nilai x: "))
y = 1.0 / (x + 1.0 / (x + 1.0 / (x + 1.0 / x)))
print("Nilai y adalah:", y)

# 13
jam = int(input("Waktu mulai (jam): "))
menit = int(input("Waktu mulai (menit): "))
durasi = int(input("Durasi Acara (menit): "))
menit += durasi
jam += menit // 60
menit %= 60

print("Acara selesai pukul", jam, ":", menit)