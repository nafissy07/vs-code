#1
angka = [2,3,4,5,6]
print(angka[2]) #mengakses elemen ketiga dalam list

angka[2] = 10 #mengubah nilai elemen ketiga dalam list menjadi 10
print(angka) 

angka[2] = angka[4]
print("isi list sekarang:", angka) #menampilkan seluruh elemen dalam list

#2
UCL = [1, 3, 5, 7, 15]
print("Tim ini memiliki UCL:", UCL[0]) 
print("Isi list UCL:", UCL)

#3
Puluhan = [10, 20, 70, 50, 90] 
Puluhan[2] = 40
print(len(Puluhan))
print(Puluhan)

#4
Puluhan = [10, 20, 70, 50, 90] 
del Puluhan[2]
print(len(Puluhan))
print(Puluhan)

#5
Ratusan = [100, 200, 300, 400, 500, 600, 700] 
print(Ratusan[-7])

#6
topi_list = [1, 2, 3, 4, 5]

# Langkah 1: input dan ganti nilai tengah
topi_list[2] = int(input("Masukkan angka: "))

# Langkah 2: hapus elemen terakhir
del topi_list[-1]

# Langkah 3: tampilkan panjang list
print(len(topi_list))
print(topi_list)

#7
#append
berapa_aja = [7, 77, 777]
print(len(berapa_aja)) 
print(berapa_aja)
##
berapa_aja.append(7777)
print(berapa_aja)

#insert
berapa_aja.insert(2, 77777)
del berapa_aja[0]
print(berapa_aja)

#8
#append 
angka = []

for i in range(11,16):
    angka.append(i)

print(angka)

#9
#insert
data = []

for i in range(10, 5, -1):
    data.insert(1, i - 1)

print(data)

#10
data = [10, 2, 3, 1]
total = 0

for i in range(len(data)):
    total -= data[i]

print(total)

#11
data = [2, 4, 6]
total = 0

for x in data:
    total += x * 2

print(total)

#12
data = [1, 2, 3, 4, 5]
data[1], data[4] = data[4], data[1]
data[0], data[3] = data[3], data[0]
print(data)

##
for i in range(len(data) // 2):
    data[i], data[len(data) - 1 - i] = data[len(data) - 1 - i], data[i]

print(data)

#13
# Langkah 1
exo = []
print("Langkah 1: ", exo)

# Langkah 2
exo.append("Suho")
exo.append("Kai")
exo.append("Chanyeol")
exo.append("Sehun")
print("Langkah 2: ", exo)

# Langkah 3
anggota_tambahan = ["DO", "Baekhyun", "Kris", "Lay", "Luhan", "Tao", "Chen"]

for x in anggota_tambahan:
    exo.append(x)
print("Langkah 3: ", exo)

# Langkah 4 
del exo[6]  # hapus Kris
del exo[7]  # hapus Luhan 
del exo[7]  # hapus Tao 
print("Langkah 4: ", exo)


# Langkah 5
exo.insert(len(exo) - 2, "Xiumin")
print("Langkah 5: ", exo)

print("Jumlah anggota EXO: ", len(exo))