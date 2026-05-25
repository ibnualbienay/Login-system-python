username = ''
password = ''


def display_menu():
    print("\n===== LOGIN SYSTEM =====")
    print("1. Register")
    print("2. Login")
    print("3. Keluar")


def register():
    print("\n===== REGISTER =====")

    username = input("Masukkan username : ")
    password = input("Masukkan password : ")

    print("Register berhasil!")

    return username, password


def login(username, password):
    print("\n===== LOGIN =====")

    if username == '' or password == '':
        print("Akun belum terdaftar!")
        return

    percobaan = 0

    while percobaan < 3:
        input_username = input("Masukkan username : ")
        input_password = input("Masukkan password : ")

        if input_username == username and input_password == password:
            print("Login berhasil!")

            return
        else:
            print("Username atau password salah!")
            print(f"Sisa percobaan : {3 - percobaan}")

        percobaan += 1
        
    print("Login gagal! Percobaan sudah 3x")


def main():
    username = ''
    password = ''

    while True:
        display_menu()

        choice = input("Pilih menu 1-3 : ")

        if choice == '1':
            username, password = register()

        elif choice == '2':
            login(username, password)

        elif choice == '3':
            print("Terima kasih program selesai")
            break

        else:
            print("Pilihan tidak valid!")


main()