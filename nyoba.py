inventory = {}

def dashboard():
    if not inventory:
        print("\nGudang masih kosong.")
        return
    
    total_stok = 0
    stok_rendah = 0

    print("\n=== DATA BARANG ===")
    for kode, data in inventory.items():
        print(f"Kode: {kode} | Nama: {data['nama']} | Stok: {data['stok']} | Lokasi: {data['lokasi']}")
        total_stok += data['stok']
        if data['stok'] < 10:
            stok_rendah += 1

    print(f"\nTotal Jenis Barang: {len(inventory)}")
    print(f"Total Stok: {total_stok}")
    print(f"Stok Rendah (<10): {stok_rendah}")


def tambah_barang():
    kode = input("\nKode Barang: ").upper()

    if kode in inventory:
        print("Kode sudah dipakai!")
        return

    nama = input("Nama Barang: ")
    lokasi = input("Lokasi: ")
    
    try:
        stok = int(input("Stok Awal: "))
    except:
        print("Stok harus angka!")
        return

    inventory[kode] = {
        "nama": nama,
        "stok": stok,
        "lokasi": lokasi
    }

    print("Barang berhasil ditambahkan!")


def transaksi():
    kode = input("\nMasukkan kode barang: ").upper()

    if kode not in inventory:
        print("Barang tidak ditemukan!")
        return

    data = inventory[kode]
    print(f"Nama: {data['nama']} | Stok sekarang: {data['stok']}")

    print("1. Masuk (+)")
    print("2. Keluar (-)")
    
    pilihan = input("Pilih: ")

    try:
        jumlah = int(input("Jumlah: "))
    except:
        print("Jumlah harus angka!")
        return

    if pilihan == "1":
        inventory[kode]['stok'] += jumlah
        print("Stok ditambah!")
    elif pilihan == "2":
        if data['stok'] >= jumlah:
            inventory[kode]['stok'] -= jumlah
            print("Stok dikurangi!")
        else:
            print("Stok tidak cukup!")
    else:
        print("Pilihan tidak valid!")


def hapus_barang():
    kode = input("\nMasukkan kode barang yang mau dihapus: ").upper()

    if kode in inventory:
        nama = inventory[kode]['nama']
        del inventory[kode]
        print(f"{nama} berhasil dihapus.")
    else:
        print("Barang tidak ditemukan!")


# --- MAIN PROGRAM ---
while True:
    print("\n=== WAREHOUSE SYSTEM ===")
    print("1. Dashboard")
    print("2. Tambah Barang")
    print("3. Transaksi")
    print("4. Hapus Barang")
    print("0. Keluar")

    menu = input("Pilih menu: ")

    if menu == "1":
        dashboard()
    elif menu == "2":
        tambah_barang()
    elif menu == "3":
        transaksi()
    elif menu == "4":
        hapus_barang()
    elif menu == "0":
        print("Keluar program...")
        break
    else:
        print("Menu tidak valid!")