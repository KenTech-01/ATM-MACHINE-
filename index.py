# simple_atm.py

# Predefined accounts (card number -> PIN and balance)
accounts = {
    "1001": {"pin": "1234", "balance": 5000},
    "1002": {"pin": "4321", "balance": 3000},
}

def authenticate():
    card = input("Enter card number: ").strip()
    if card not in accounts:
        print("Card not found.")
        return None
    pin = input("Enter PIN: ").strip()
    if pin == accounts[card]["pin"]:
        print("Login successful!")
        return card
    else:
        print("Incorrect PIN.")
        return None

def show_menu():
    print("\n=== ATM Menu ===")
    print("1. Balance inquiry")
    print("2. Deposit")
    print("3. Withdraw")
    print("0. Exit")

def balance(card):
    print(f"Your balance is ₦{accounts[card]['balance']}")

def deposit(card):
    amt = float(input("Enter deposit amount: "))
    accounts[card]["balance"] += amt
    print(f"Deposited ₦{amt}. New balance: ₦{accounts[card]['balance']}")

def withdraw(card):
    amt = float(input("Enter withdrawal amount: "))
    if amt > accounts[card]["balance"]:
        print("Insufficient funds.")
    else:
        accounts[card]["balance"] -= amt
        print(f"Withdrew ₦{amt}. New balance: ₦{accounts[card]['balance']}")

def main():
    print("=== Welcome to the ATM ===")
    card = authenticate()
    if not card:
        return
    while True:
        show_menu()
        choice = input("Select option: ").strip()
        if choice == "1":
            balance(card)
        elif choice == "2":
            deposit(card)
        elif choice == "3":
            withdraw(card)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()