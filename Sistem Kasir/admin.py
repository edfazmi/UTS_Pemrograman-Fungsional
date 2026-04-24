import os
from data import menu_template, data_menu

def admin_login():
    while True:
        os.system("cls")
        print(f"SELAMAT DATANG ADMIN")
        print("1. Tambah Menu")
        print("2. Hapus Menu")
        print("3. Edit Menu")
        print("4. Kembali")

        pilihan = int(input("PILIHAN: "))

        if pilihan == 1:
            tambah_menu()
        elif pilihan == 2:
            hapus_menu()
        elif pilihan == 3:
            edit_menu()
        elif pilihan == 4:
            return
        else: 
            print("PILIHAN TIDAK TERSEDIA")

def tambah_menu():
    global data_menu
    y = "y"
    i = 1
    while y == "y" or y == "Y":
        os.system("cls")
        print(f"{'Selamat Datang Admin':^50}")
        print(f"{'Silakan tambahkan menu':^50}")
        print(30*"=" + "\n")

        menu = dict.fromkeys(menu_template.keys())
        menu["nama"] = input("Masukkan nama menu: ")
        menu["rasa"] = input("Masukkan rasa menu: ")
        harga_input = input("Masukkan harga menu: ")
        menu["harga"] = int(harga_input.replace(".", ""))
        data_menu.update({i : menu})
        print(f"Menu yang ditambahkan: {data_menu.get(i)}\n")

        y = input("Apakah ingin menambahkan menu lagi ? (y/n): ")
        i += 1
    return data_menu

def hapus_menu():
    global data_menu
    os.system("cls")
    print(f"{'Selamat Datang Admin':^10}\n")

    print(f"{'Key':<2} {'Nama':<30} {'Rasa':<20} {'Harga'}")
    print(60*"-")
    for data in data_menu:
        KEY = data
        NAMA = data_menu[KEY]["nama"]
        RASA = data_menu[KEY]["rasa"]
        HARGA = data_menu[KEY]["harga"]
        print(f"{KEY:<2} {NAMA:<30} {RASA:<20} {'Rp' + f'{HARGA:,}'.replace(',', '.')}")

    y = input("\nyakin ingin menghapus menu? (y/n)")
    while y == "y" or y == "Y":
        os.system("cls")
        pilih = int(input("\nPilih menu (angka): "))
        del data_menu[pilih]

        y = input("\ningin menghapus menu lagi? (y/n)")

def edit_menu():
    global data_menu
    os.system("cls")
    print(f"{'Selamat Datang Admin':^10}\n")

    print(f"{'Key':<2} {'Nama':<30} {'Rasa':<20} {'Harga'}")
    print(60*"-")
    for data in data_menu:
        KEY = data
        NAMA = data_menu[KEY]["nama"]
        RASA = data_menu[KEY]["rasa"]
        HARGA = data_menu[KEY]["harga"]
        print(f"{KEY:<2} {NAMA:<30} {RASA:<20} {'Rp' + f'{HARGA:,}'.replace(',', '.')}")

    if not data_menu:
        print("Tidak ada menu untuk diedit.")
        input("Tekan Enter untuk kembali...")
        return

    pilih = int(input("\nPilih menu yang ingin diedit (angka): "))
    if pilih in data_menu:
        while True:
            os.system("cls")
            print(f"Menu saat ini: {data_menu[pilih]}")
            print("\nPilih yang ingin diedit:")
            print("1. Nama")
            print("2. Rasa")
            print("3. Harga")
            print("4. Selesai Edit")

            pilihan_edit = int(input("Pilihan: "))

            if pilihan_edit == 1:
                data_menu[pilih]["nama"] = input("Masukkan nama menu baru: ")
            elif pilihan_edit == 2:
                data_menu[pilih]["rasa"] = input("Masukkan rasa menu baru: ")
            elif pilihan_edit == 3:
                harga_input = input("Masukkan harga menu baru: ")
                data_menu[pilih]["harga"] = int(harga_input.replace(".", ""))
            elif pilihan_edit == 4:
                break
            else:
                print("Pilihan tidak valid.")
                input("Tekan Enter untuk melanjutkan...")
        print("Menu berhasil diedit!")
    else:
        print("Menu tidak ditemukan.")
    input("Tekan Enter untuk kembali...")



