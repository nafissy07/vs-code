# 1 List Comprehensions
angka = [1, 2, 3, 4, 5]

#Buat list baru berisi kuadrat dari setiap
kuadrat = [x**2 for x in angka]
print("Kuadrat:", kuadrat)

# Buat list hanya angka genap 
genap = [x for x in angka if x % 2 == 0]
print("Genap:", genap)

# 2
kursi = []
KOSONG = "-"
TERISI = "X"

# Membuat array 2D (5 baris, 6 kolom)
for i in range(5):
    baris = [KOSONG for j in range(6)]
    kursi.append(baris)

# Tandai beberapa kursi yang terisi
kursi[0][1] = TERISI
kursi[2][3] = TERISI
kursi[4][5] = TERISI

# Tampilkan denah kursi
for baris in kursi:
    print(baris)

# 3
# Membuat data nilai (3 kelas, 5 siswa, 4 nilai)
nilai = [[[i + j + k for k in range(4)] for j in range(5)] for i in range(3)]

# Contoh: ubah nilai siswa tertentu
nilai[1][2][3] = 90   # kelas 1, siswa ke-2, nilai ke-3

# Hitung jumlah nilai > 10 di kelas ke-2
jumlah = 0

for siswa in nilai[1]:        # ambil semua siswa di kelas 1
    for n in siswa:           # ambil semua nilai siswa
        if n > 10:
            jumlah += 1

print("Jumlah nilai > 10 di kelas 2:", jumlah)

# 4
#Fungsi Berparameter
def hitung_luas_persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    return luas

def sapa(nama, umur):
    print(f"Halo, nama saya {nama} dan saya berumur {umur}")

# Memanggil fungsi dengan argumen
hasil = hitung_luas_persegi_panjang(5, 3)
print("Luas:", hasil)
sapa("sahroni", 45)
sapa("rapi", 20)

# 5 

hasil = [x * 3 for x in range(1, 11) if x % 2 == 0]
print(hasil)

#6
array_2d = [
[1, 2, 3],    
[4, 5, 6],
[7, 8, 9]
]
print("Array 2D:")
for baris in array_2d:
    print(baris)

#7
data = [[2,4],[6,8],[10,12]]
flatten = [x for sublist in data for x in sublist]
print(flatten)

#8
# Fungsi untuk menghitung luas persegi panjang
def luas_persegi_panjang(panjang, lebar):
    return panjang * lebar

# Memanggil fungsi
hasil = luas_persegi_panjang(8, 5)
print("Luas persegi panjang:", hasil)

