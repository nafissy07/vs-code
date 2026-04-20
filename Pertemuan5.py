# 1
ronaldo = 7
messi = 10 

print(ronaldo == messi)
print(ronaldo != messi)
print(ronaldo > messi)
print(ronaldo < messi)

# 2
n = int(input("Masukkan nilai n: "))

if n > 100:
    print(True)
else:
    print(False)

# 3
nilai = 91

if nilai > 90:
    print("Nilainya A")

# 4
n = 22

if n != 14:
    print("n tidak sama dengan 14")   
if n < 28:
    print("n lebih kecil dari 28")
if n == 22:
    print("n sama dengan 22")

# 5
nilai = 70

if nilai >= 75:
    print("Lulus")
else:
    print("Remedial")

# 6
nilai = 85

if nilai > 90:
    print("Nilainya A")
elif nilai > 80:
    print("Nilainya B")
elif nilai >= 70:
    print("Remedial")
else:
    print("Mengulang MK")

# 7
umur1 = int(input("Masukkan umur pertama: "))
umur2 = int(input("Masukkan umur kedua: "))

if umur1 > umur2:
    umur_lebih_tua = umur1
else:
    umur_lebih_tua = umur2
print("Umur yang lebih tua adalah", umur_lebih_tua)

# 8
a = int(input("Masukkan angka pertama: "))
b = int(input("Masukkan angka kedua: "))
c = int(input("Masukkan angka ketiga: "))

if a > b and a > c:
    terbesar = a
elif b > a and b > c:
    terbesar = b
else:
    terbesar = c
print("Angka terbesar adalah", terbesar)

# 9
a = int(input("Masukkan angka1: "))
b = int(input("Masukkan angka2: "))
c = int(input("Masukkan angka3: "))

paling_terbesar = max(a, b, c)
print("Angka terbesar adalah", paling_terbesar)

# 10
pendapatan = float(input("Pendapatan tahunan: "))
pajak = 0

if pendapatan <= 60000000:
    pajak = pendapatan * 0.05
elif pendapatan <= 250000000:
    pajak = pendapatan * 0.15
elif pendapatan <= 500000000:
    pajak = pendapatan * 0.25
else:
    pajak = pendapatan * 0.30
print("Pajak penghasilan yang harus dibayar adalah", pajak, "rupiah")