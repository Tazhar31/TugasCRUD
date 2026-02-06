from tabulate import tabulate # Import library tabulate

data = []
id_counter = 1 

def tambah_data():
    global id_counter 
    nama = input("Nama: ")
    kelas = input("Kelas: ")
    cita = input("Cita-cita: ")
    data.append({"id": id_counter, "nama": nama, "kelas": kelas, "cita-cita": cita}) 
    id_counter += 1
    print("\n[Ok, data disimpan!]")

def tampil_data():
    if not data: 
        print("\n[Datanya kosong nih!, isi dulu ya.]")
    else:
        # Menampilkan data dalam bentuk tabel grid
        print("\n=== DAFTAR DATA ===")
        print(tabulate(data, headers="keys", tablefmt="grid"))

def cari_data():
    nama_cari = input("Masukkan nama yang ingin dicari: ")
    # Mencari data yang namanya mengandung kata kunci (case-insensitive)
    hasil_cari = [d for d in data if nama_cari.lower() in d["nama"].lower()]
    
    if hasil_cari:
        print(f"\nMenampilkan hasil pencarian untuk: '{nama_cari}'")
        print(tabulate(hasil_cari, headers="keys", tablefmt="fancy_grid"))
    else:
        print(f"\n[Nama '{nama_cari}' tidak ditemukan]")

def ubah_data():
    edit_id = int(input("ID yang diubah: "))
    for d in data:
        if d["id"] == edit_id:
            d["nama"] = input("Nama baru: ")
            d["kelas"] = input("Kelas baru: ")
            d["cita-cita"] = input("Cita-cita baru: ")
            print("[Data diubah]")
            return
    print("[ID tidak ditemukan]")

def hapus_data():
    id_hapus = int(input("ID yang dihapus: "))
    for d in data:
        if d["id"] == id_hapus:
            data.remove(d)
            print("[Data dihapus]")
            return
    print("[ID tidak ditemukan]")

while True:
    print("\n" + "="*15)
    print("   MENU UTAMA   ")  
    print("="*15)
    print("1. Tambah data")
    print("2. Tampilkan data")
    print("3. Cari nama")
    print("4. Ubah data")
    print("5. Hapus data")
    print("6. Keluar")

    p = input("Pilih menu: ")

    if p == "1":
        tambah_data()
    elif p == "2":
        tampil_data()
    elif p == "3":
        cari_data()
    elif p == "4":
        ubah_data()
    elif p == "5":
        hapus_data()
    elif p == "6":
        print("Keluar dari program. Sampai jumpa!")
        break
    else:
        print("[Menu salah! Silakan pilih 1-6]")