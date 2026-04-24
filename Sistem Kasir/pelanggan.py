import os
from data import data_menu, pesanan_pelanggan

def pelanggan_login():
    while True:
        os.system("cls")
        print(f"{'SELAMAT DATANG PELANGGAN':^40}")
        print("1. Pesan Menu")
        print("2. Cetak Nota")
        print("3. Kembali")

        try:
            pilihan = int(input("PILIHAN: "))
        except ValueError:
            print("Input tidak valid. Masukkan angka.")
            input("Tekan ENTER untuk lanjut...")
            continue

        if pilihan == 1:
            pesan()
        elif pilihan == 2:
            cetak()
        elif pilihan == 3:
            return
        else:
            print("PILIHAN TIDAK TERSEDIA")
            input("Tekan ENTER untuk lanjut...")

def pesan():
    if not data_menu:
        print("Belum ada menu tersedia.")
        input("Tekan ENTER untuk kembali...")
        return
    else:
        pelanggan = input("\nMasukkan nama anda: ")
        pesanan_saat_ini = []  

        while True:
            os.system("cls")
            print(f"{'DAFTAR MENU':^40}")
            print("-" * 40)
            print(f"{'Key':<5} {'Nama':<15} {'Rasa':<10} {'Harga'}")
            print("-" * 40)
            for key, item in data_menu.items():
                print(f"{key:<5} {item['nama']:<15} {item['rasa']:<10} Rp{item['harga']}")
            
            try:
                kode = int(input("Masukkan key menu yang ingin dipesan: "))
                if kode not in data_menu:
                    print("Key menu tidak ditemukan.")
                    input("Tekan ENTER untuk lanjut...")
                    continue
                jumlah = int(input("Jumlah pesanan: "))
            except ValueError:
                print("Input tidak valid.")
                input("Tekan ENTER untuk lanjut...")
                continue

            pesanan = {
                "pelanggan": pelanggan,
                "nama": data_menu[kode]["nama"],
                "rasa": data_menu[kode]["rasa"],
                "harga": data_menu[kode]["harga"],
                "jumlah": jumlah,
                "total": jumlah * data_menu[kode]["harga"]
            }

            pesanan_saat_ini.append(pesanan)
            pesanan_pelanggan.append(pesanan)  
            print("Pesanan berhasil ditambahkan.")

            lanjut = input("Pesan menu lain? (y/n): ")
            if lanjut.lower() != "y":
                break

        cetak(pesanan_saat_ini)  


def cetak(data_pesanan=None):
    os.system("cls")  
    
    if data_pesanan is None:
        data_pesanan = pesanan_pelanggan  

    if not data_pesanan:
        print("Belum ada pesanan.")
        input("Tekan ENTER untuk kembali...")
        return

    print(f"{'STRUK PEMESANAN':^40}")
    print("-" * 40)
    total_bayar = 0

    pelanggan = data_pesanan[0]["pelanggan"]  
    print(f"Atas Nama: {pelanggan}")
    print("-" * 40)
    
    for i, pesanan in enumerate(data_pesanan, start=1):
        print(f"{i}. {pesanan['nama']} ({pesanan['rasa']}) x {pesanan['jumlah']} = Rp{pesanan['total']}")
        total_bayar += pesanan['total']
    
    print("-" * 40)
    print(f"{'TOTAL':>30}: Rp{total_bayar}")
    print("-" * 40)
    input("Tekan ENTER untuk kembali...")