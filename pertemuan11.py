#1
def tampilkan_info():          # ← fungsi tanpa parameter
    print("Fungsi dimulai...")
    print("Memproses data...")
    return                     # ← return tanpa ekspresi (mengembalikan None)
    print("Ini tidak akan dieksekusi!")

# Memanggil fungsi tanpa argumen
hasil = tampilkan_info()       # ← dipanggil tanpa argumen

print(f"Nilai kembalian: {hasil}")  

#2
def cek_status(status):
    print("Mulai proses...")
    
    if status == False:
        return   # return tanpa ekspresi → berhenti di sini
    
    print("Proses berhasil")

cek_status(False)

#3
def tambah(a, b):
    return a + b

hasil = tambah(5, 3)
print("Hasil:", hasil)

#4
def fungsi_malas():
    print("Lagi jalan...")
    return 123   # return dengan ekspresi

fungsi_malas()   # dipanggil tapi hasilnya tidak disimpan

#5 
def cek_data(data):
    if data == "":
        return None
    return data

hasil = cek_data("")

if hasil is None:
    print("Data kosong")

#6
def nilai_terbesar(lst):
    terbesar = lst[0]
    
    for angka in lst:
        if angka > terbesar:
            terbesar = angka
            
    return terbesar

print(nilai_terbesar([3, 7, 2, 9, 5]))

#7
def nilai_terbesar(lst):
    terbesar = lst[0]
    
    for angka in lst:
        if angka > terbesar:
            terbesar = angka
            
    return terbesar

print(nilai_terbesar([3, 7, 2, 9, 5]))
print(nilai_terbesar([1, 4, 2]))
print(nilai_terbesar([10, 20, 5, 15]))

#8

#9

#10

#11

#12

#13

#14




