from bank import Bank

bank = Bank()

while True:
    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Show Balance")
    print("6. Transaction History")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        acc_no = input("Enter account number: ")
        acc_type = input("Enter type (Savings/Current): ")
        balance = float(input("Enter initial balance: "))
        bank.create_account(acc_type, name, acc_no, balance)
        print("Account created successfully!")

    elif choice == "2":
        acc_no = input("Enter account number: ")
        amount = float(input("Enter amount: "))
        if bank.deposit(acc_no, amount):
            print("Deposit successful!")
        else:
            print("Deposit failed!")

    elif choice == "3":
        acc_no = input("Enter account number: ")
        amount = float(input("Enter amount: "))
        if bank.withdraw(acc_no, amount):
            print("Withdrawal successful!")
        else:
            print("Withdrawal failed!")

    elif choice == "4":
        from_acc = input("From account number: ")
        to_acc = input("To account number: ")
        amount = float(input("Enter amount: "))
        if bank.transfer(from_acc, to_acc, amount):
            print("Transfer successful!")
        else:
            print("Transfer failed!")

    elif choice == "5":
        acc_no = input("Enter account number: ")
        acc = bank.find_account(acc_no)
        if acc:
            print("Current Balance: ₹", acc.get_balance())
        else:
            print("Account not found!")

    elif choice == "6":
        acc_no = input("Enter account number: ")
        acc = bank.find_account(acc_no)
        if acc:
            print("\nTransaction History:")
            for t in acc.transactions:
                print(t)
        else:
            print("Account not found!")

    elif choice == "7":
        print("Thank you for using the Banking System!")
        break

    else:
        print("Invalid choice! Please try again.")