#print("hello")

#a = 10
#b = 21
#if (a > b):
 #   print("a is bigger")
#else : 
 #   print ("b is bigger")   
 

'''age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")'''

'''a = 10
b = 20
print("1.Addition")
print("2.Subtraction")
print("3.division")
print("4.multiplication")

choose = int(input("Enter your choice: "))
if choose == 1:
    print("Addition:",a + b)
elif choose == 2:
    print("Subtraction:",a - b)
elif choose == 3:
    print("Division:",a / b)
elif choose == 4:
    print("Multiplication:",a * b)'''

'''Balance = 1000
print("Your balance is:", Balance)
print("1.Deposit")
print("2.Withdraw")
print("3.Check Balance")
choice = int(input("Enter your choice: "))  

set = 1
while set == 1:
    if choice == 1:
        amount = int(input("Enter the amount to deposit: "))
        Balance += amount
        print("Your new balance is:", Balance)
    elif choice == 2:
        amount = int(input("Enter the amount to withdraw: "))
        if amount > Balance:
            print("Insufficient balance.")
        else:
            Balance -= amount
            print("Your new balance is:", Balance)
    elif choice == 3:
        print("Your balance is:", Balance)
    else:
        print("Invalid choice.")
    
    set = int(input("Do you want to continue? (1 for Yes, 0 for No): "))'''

    # Function to show the current balance
def check_balance(balance):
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
    print(f"Final balance: {balance:.2f}")