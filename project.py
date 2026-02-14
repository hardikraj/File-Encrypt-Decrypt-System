from cryptography.fernet import Fernet, InvalidToken
import os

def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as f:
        f.write(key)
    print("Key generated")

def load_key():
    if not os.path.exists("secret.key"):
        print("Key not found")
        return None
    return open("secret.key", "rb").read()

def encrypt_file(file, key):
    if not os.path.exists(file):
        print("File not found")
        return
    fernet = Fernet(key)
    data = open(file, "rb").read()
    encrypted = fernet.encrypt(data)
    open(file, "wb").write(encrypted)
    print("File encrypted")

def decrypt_file(file, key):
    if not os.path.exists(file):
        print("File not found")
        return
    fernet = Fernet(key)
    try:
        data = open(file, "rb").read()
        decrypted = fernet.decrypt(data)
        open(file, "wb").write(decrypted)
        print("File decrypted")
    except InvalidToken:
        print("Invalid key or file")

while True:
    print("\n1.Generate Key\n2.Encrypt File\n3.Decrypt File\n4.Exit")
    ch = input("Enter choice: ")

    if ch == "1":
        generate_key()

    elif ch == "2":
        k = load_key()
        if k:
            f = input("File name: ")
            encrypt_file(f, k)

    elif ch == "3":
        k = load_key()
        if k:
            f = input("File name: ")
            decrypt_file(f, k)

    elif ch == "4":
        break

    else:
        print("Invalid choice")
