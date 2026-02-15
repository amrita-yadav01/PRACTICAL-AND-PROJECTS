users = {}

def register():
    username = input("Enter username: ")
    password = input("Enter password: ")
    users[username] = password
    print("Registered successfully!")

def login():
    username = input("Username: ")
    password = input("Password: ")
    if username in users and users[username] == password:
        print(" Login successful!")
    else:
        print(" Invalid credentials.")

while True:
    print("\n1. Register  2. Login  3. Exit")
    ch = input("Choose: ")
    if ch == "1": register()
    elif ch == "2": login()
    elif ch == "3": break