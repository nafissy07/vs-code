#1
def sapa_nama():
    nama = "Budi"        # variable lokal
    print("Halo", nama)

sapa_nama()              
print(nama) 

#2
bilangan = 2                    

def perkalian_bilangan(x):
    return x * bilangan           

print(perkalian_bilangan(7))   

#3
def penjumlahan_bilangan(x):
    bilangan = 5              
    return x + bilangan       

print(penjumlahan_bilangan(5))          

#4
jumlah_panggilan = 0

def panggil_fungsi():
    global jumlah_panggilan
    jumlah_panggilan += 1
    print("Fungsi dipanggil ke -", jumlah_panggilan)

panggil_fungsi()    # Output: Fungsi dipanggil ke - 1
panggil_fungsi()    # Output: Fungsi dipanggil ke - 2
panggil_fungsi()    # Output: Fungsi dipanggil ke - 3

print(jumlah_panggilan)    

#5
def hitung_imt(berat, tinggi):
    imt = berat / (tinggi * tinggi)   # hitung nilai imt
    return imt

berat = float(input("Masukkan berat badan (kg): "))
tinggi = float(input("Masukkan tinggi badan (m): "))

index_massa_tubuh = hitung_imt(berat, tinggi)
kategori = ["Normal", "Gemuk", "Obesitas"]

# ketegorikan nilai imt yg sudah di dapat
if index_massa_tubuh <= 25.0:
    print("Index massa tubuh anda adalah", index_massa_tubuh, 
          "termasuk kategori", kategori[0])
elif index_massa_tubuh <= 27.0:
    print("Index massa tubuh anda adalah", index_massa_tubuh, 
          "termasuk kategori", kategori[1])
else:
    print("Index massa tubuh anda adalah", index_massa_tubuh, 
          "termasuk kategori", kategori[2], ". Anda harus diet!")

#6
def cek_segitiga(sisi1, sisi2, sisi3):
    if sisi1 + sisi2 <= sisi3:      # cek syarat 1
        return False
    if sisi2 + sisi3 <= sisi1:      # cek syarat 2
        return False
    if sisi3 + sisi1 <= sisi2:      # cek syarat 3
        return False
    return True                      # semua syarat terpenuhi

print(cek_segitiga(1,1,1))          # Output: True
print(cek_segitiga(2,3,10))         # Output: False

#7
def cek_segitiga(sisi1, sisi2, sisi3):
    if sisi1 + sisi2 <= sisi3 or sisi2 + sisi3 <= sisi1 or sisi3 + sisi1 <= sisi2:
        return False
    return True

print(cek_segitiga(1,1,1))      # Output: True
print(cek_segitiga(2,3,10))     # Output: False

#8
def cek_segitiga(sisi1, sisi2, sisi3):
    return sisi1 + sisi2 > sisi3 and sisi2 + sisi3 > sisi1 and sisi3 + sisi1 > sisi2

print(cek_segitiga(1,1,1))      # Output: True
print(cek_segitiga(2,3,10))     # Output: False

#9
def faktorial(n):
    # bilangan yang akan difaktorial harus lebih besar dari 0
    if n < 0:
        return None
    # 0! dan 1! nilainya sama (1)
    if n < 2:
        return 1
    
    hasil = 1
    for i in range(2, n + 1):   # mulai dari 2 sampai n
        hasil = hasil * i        # kalikan setiap bilangan
    return hasil

n = int(input("Masukkan nilai yang ingin di faktorial: "))
print(n, "! =", faktorial(n))

#10
def fibonacci(n):
    if n < 1:
        return None
    if n < 3:
        return 1
    
    elem_1 = elem_2 = 1
    hasil_jumlah = 0          # untuk menampung hasil penjumlahan 2 elemen
    
    for i in range(3, n + 1): # mulai dari elemen ke-3
        hasil_jumlah = elem_1 + elem_2    # proses jumlah
        elem_1 = elem_2                   # tukar elemen
        elem_2 = hasil_jumlah             # tukar elemen
    return hasil_jumlah

# test
for i in range(1, 10):
    print(i, "->", fibonacci(i))

#11
def faktorial(n):
    if n < 0:
        return None
    if n < 2:
        return 1
    return n * faktorial(n-1)    # fungsi memanggil dirinya sendiri

n = int(input("Masukkan nilai yang ingin di faktorial: "))
print(n, "! =", faktorial(n))

#12
def fibonacci(n):
    if n < 1:
        return None
    if n < 3:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)  # fungsi memanggil dirinya sendiri

# test
for i in range(1, 10):
    print(i, "->", fibonacci(i))