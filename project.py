data_user = {}

def menu():
    print("\n===== menu =====")
    print("1. Register")
    print("2. Login")
    print("3. Keluar")

def register():
    username = input("Buat username : ")
    password = input("Buat password : ")

    if username in data_user:
        print("Username sudah dipakai")
    else:
        data_user[username] = password
        print("Register berhasil")

def login():
    kesempatan = 3

    while kesempatan > 0:
        username = input("Username : ")
        password = input("Password : ")

        if username in data_user and data_user[username] == password:
            print("Login berhasil")
            return
        else:
            kesempatan -= 1
            print("Username atau password salah")
            print("Sisa percobaan :", kesempatan)

    print("Login gagal")

while True:
    menu()

    pilihan = input("pilih menu yang tersedia: ")

    if pilihan == "1":
        register()

    elif pilihan == "2":
        login()

    elif pilihan == "3":
        print("anda sudah keluar")
        break

    else:
        print("pilihan tidak tersedia")