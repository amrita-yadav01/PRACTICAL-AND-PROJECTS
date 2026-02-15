from cryptography.fernet import Fernet


def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)


def load_key():
    return open("key.key", "rb").read()


def add():
    name = input("Enter account name: ")
    pwd = input("Enter password: ")

    with open("passwords.txt", "a") as f:
        encrypted_pwd = fernet.encrypt(pwd.encode()).decode()
        f.write(name + "|" + encrypted_pwd + "\n")


def view():
    with open("passwords.txt", "r") as f:
        for line in f.readlines():
            data = line.rstrip()
            name, encrypted_pwd = data.split("|")
            print(f"Account: {name} | Password: {fernet.decrypt(encrypted_pwd.encode()).decode()}")


key = load_key()
fernet = Fernet(key)

while True:
    mode = input("Would you like to add a new password or view existing ones (view/add)? Press q to quit: ").lower()
    if mode == "q":
        break
    if mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Invalid mode.")