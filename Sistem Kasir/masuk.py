from admin import admin_login
from pelanggan import pelanggan_login
import os

def tampilan_login():
    while True:
        os.system("cls")
        print(f"{'SELAMAT DATANG':^20}")
        print(f"{'SILAKAN LOGIN':^20}")
        print("\nRole yang tersedia:")
        print("- Admin")
        print("- Pelanggan")

        login = input("\nLogin sebagai apa: ")

        if login.lower() == "admin":
            password = input("Masukkan password admin: ")
            if password == "admin123":  
                admin_login()
            else:
                print("Password salah!")
                input("Tekan Enter untuk kembali...")
        elif login.lower() == "pelanggan" or login.lower() == "user":
            pelanggan_login()
        else:
            print("Role tidak tersedia!")
            input("Tekan Enter untuk kembali...")
            break