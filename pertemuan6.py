#1
#Contoh 1
while True:
    print("ini adalah infinite loop")
    
#2
angka = 2
while angka <= 10:
    print(angka)
    angka += 2

#3
# membuat variabel angka ganjil dan angka genap
angka_genap = 0
angka_ganjil = 0

# membaca angka pertama
angka = int(input("Masukkan suatu angka atau ketik angka 0 untuk berhenti: "))

while angka != 0:
    if angka % 2 == 1:
        angka_ganjil += 1
    else:
        angka_genap += 1

    # membaca angka selanjutnya
    angka = int(input("Masukkan suatu angka atau ketik angka 0 untuk berhenti: "))

# menampilkan hasil
print("Jumlah Angka Ganjil:", angka_ganjil)
print("Jumlah Angka Genap:", angka_genap)

#4
 # angka rahasia
secret_number = 777

print(
"""
+=========================================================+
|Selamat datang di game saya, muggle!                     |
|Masukkan suatu angka dan tebak                           |
|angka berapa yang saya pilih untuk kamu                  |
|Jadi, berapa angka rahasianya?                           |
+=========================================================+
""")
# meminta input pertama
tebak = int(input("Masukkan angka: "))

while tebak != secret_number:
    print("hahaha! kamu nyangkut deh di loop saya")
    
    # meminta input lagi
    tebak = int(input("Masukkan angka: "))
print("Selamat, Muggle! Kamu bebas sekarang!") 

#5
for a in range(1,3):
    print("nilai a saat ini adalah", a)

for b in range(5,8):
    print("nilai b saat ini adalah", b)

for c in range(3,6,3):
    print("nilai c saat ini adalah", c)

for d in range(1,1):
    print("nilai d saat ini adalah", d)

for e in range(5,3):
    print("nilai e saat ini adalah", e)

#6
power = 1

for expo in range(11):
    print("2 pangkat ", expo, " adalah ", power)
    power *= 2

#7
# break 
print("Instruksi break:")
for i in range(1, 8):
    if i == 4:
        break
    print("Bagian ini ada di dalam loop", i)
print("Bagian ini ada di luar loop")
 
#continue   
print("\nInstruksi continue:")
for i in range(3, 7):
    if i == 5:
        continue
    print("Bagian ini ada di dalam loop", i)
print("Bagian ini ada di luar loop")

#8
secret_number = 777  # angka rahasia pesulap

print("selamat data kembali di game saya, Muggle!")  
print("Masukkan suatu angka dan tebak angka berapa yang saya pilih untuk kamu")

while True:
    tebakan = int(input("Masukkan angka tebakan: "))
    
    if tebakan == secret_number:
        print("Selamat, Muggle! kamu bebas sekarang!")
        break
    else:
        print("hahaha! kamu nyangkut deh di Loop saya")

#9
user_word = input("Masukkan kata: ")
user_word = user_word.upper() 

for kata in user_word:
    if kata == 'A' or kata == 'I' or kata == 'U' or kata == 'E' or kata == 'O':
        continue
    else:
        print(kata)

#10
level = 1

while level < 5:
    print("Level sekarang:", level)
    level += 1
else:
    print("Udah sampai level maksimum!")

#11
for level in range(1, 4):
    print("Main di level", level)
else:
    print("Semua level selesai! 🎉")

#12
x = 77
y = not not x
print(y)

#13
x = 6
y = 4
log = x and y
print(log)

bit = x & y
print(bit)

lognegasi = not x
print(lognegasi)

bitnegasi = ~x
print(bitnegasi)

#14
var = 4
var_right = var >> 2
var_left = var << 1

print(var, var_right, var_left)

#15
x = 4
y = 1

a = x & y
b = x | y
c = ~x
d = x ^ 5
e = x >> 2
f = x << 2

print(a, b, c, d, e, f)