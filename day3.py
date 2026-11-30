'''def check_balance(balance):
    print(f"Your balance is: {balance:.2f}")


# Function to deposit money; returns the updated balance
def deposit(balance):
    try:
        amount = float(input("Enter amount to deposit: "))
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")
        balance += amount
        print(f"New balance: {balance:.2f}")
    except ValueError as e:
        if "could not convert string to float" in str(e):
            print("Please enter a valid number")
        else:
            print("Invalid amount:", e)
    return balance


# Function to withdraw money; returns the updated balance
def withdraw(balance):
    try:
        amount = float(input("Enter amount to withdraw: "))
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")
        if amount > balance:
            raise ValueError("Insufficient balance")
        balance -= amount
        print(f"New balance: {balance:.2f}")
    except ValueError as e:
        if "could not convert string to float" in str(e):
            print("Please enter a valid number")
        else:
            print("Transaction failed:", e)
    return balance


# Starting account balance
balance = 1000.0

# Loop keeps running until the user chooses Quit
try:
    while True:
        print("\n====== MAIN MENU ======")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Quit")
        print("=======================")

        choice = input("Enter choice (1/2/3/4): ").strip()

        if choice == "4":
            print("Thank you for using the bank. Goodbye!")
            break

        if choice == "1":
            check_balance(balance)
        elif choice == "2":
            balance = deposit(balance)
        elif choice == "3":
            balance = withdraw(balance)
        else:
            print("Invalid choice, please try again")

except (KeyboardInterrupt, EOFError):
    print("\nProgram interrupted. Goodbye!")

finally:
    print(f"Final balance: {balance:.2f}")'''


