import os

FILE = "expenses.txt"

def add_expense():
    item = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    with open(FILE, "a") as f:
        f.write(f"{item}|{amount}\n")
    print(" Expense added!\n")

def view_expenses():
    if not os.path.exists(FILE):
        print(" No expenses recorded.\n")
        return

    total = 0
    with open(FILE, "r") as f:
        for line in f:
            item, amount = line.strip().split("|")
            print(f"{item}: ₹{amount}")
            total += float(amount)
    print(f"\n Total: ₹{total}\n")

while True:
    print("1 Add Expense\n2 View Expenses\n3 Quit")
    choice = input("Choose: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        break
    else:
        print(" Invalid choice\n")