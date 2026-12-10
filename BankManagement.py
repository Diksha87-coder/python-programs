
balance = 1000

while True:
    print("BANK MANAGEMENT SYSTEM")
    print("1. Create Account")
    print("2. Check Balance")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter your name: ")
        account = input("Enter account number: ")
        print("Account created successfully!")
        print("Name:", name)
        print("Account Number:", account)

    elif choice == 2:
        print("Current Balance:", balance)

    elif choice == 3:
        amount = float(input("Enter deposit amount: "))
        if amount > 0:
            balance = balance + amount
            print("Amount deposited successfully!")
            print("New Balance:", balance)
        else:
            print("Invalid amount!")

    elif choice == 4:
        amount = float(input("Enter withdrawal amount: "))
        if amount > 0 and amount <= balance:
            balance = balance - amount
            print("Amount withdrawn successfully!")
            print("Remaining Balance:", balance)
        else:
            print("Insufficient balance or invalid amount!")

    elif choice == 5:
        print("Thank you for using our bank!")
        break

    else:
        print("Invalid choice! Please try again.")
