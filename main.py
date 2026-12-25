# ATM Management System in Python
# BCA Student Project

balance = 10000
pin = 1234

print("Welcome to ATM")
entered_pin = int(input("Enter your PIN: "))

if entered_pin == pin:
    while True:
        print("\n1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        
        choice = int(input("Enter your choice: "))
        
        if choice == 1:
            print("Your balance is Rs.", balance)
        elif choice == 2:
            amount = int(input("Enter amount to deposit: "))
            balance = balance + amount
            print("Deposited successfully. New balance: Rs.", balance)
        elif choice == 3:
            amount = int(input("Enter amount to withdraw: "))
            if amount <= balance:
                balance = balance - amount
                print("Withdraw successful. New balance: Rs.", balance)
            else:
                print("Insufficient balance")
        elif choice == 4:
            print("Thank you for using ATM")
            break
        else:
            print("Invalid choice")
else:
    print("Wrong PIN")
