from wallet_app.services.wallet_service import WalletService

service = WalletService()

while True:
    print("\n=== WALLET APP ===")
    print("1. Create Wallet")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. View Transaction History")
    print("6. Exit")

    choice = input("Choose option: ")

    
    if choice == "1":
        owner = input("enter owner name ")
        balance = float(input("enter initial balance "))

        wallet = service.create_wallet(owner, balance)
        print(f"Wallet created for {wallet.owner} with balance {wallet.get_balance()}")

    
    elif choice == "2":
        owner = input("enter owner name ")
        amount = float(input("enter deposit amount "))

        result = service.deposit(owner, amount)
        print(result)

    
    elif choice == "3":
        owner = input("enter owner name ")
        amount = float(input("enter withdraw amount "))

        result = service.withdraw(owner, amount)
        print(result)

    
    elif choice == "4":
        owner = input("Enter wallet owner name: ")

        wallet = service.find_wallet(owner)

        if wallet:
            print(f"Balance: {wallet.get_balance()}")
        else:
            print("Wallet not found")

    
    elif choice == "5":
        owner = input("enter owner name ")

        history = service.get_history(owner)

        if isinstance(history, str):
            print(history)
        else:
            for h in history:
                print(h)

    
    elif choice == "6":
        print("exiting")
        break

    else:
        print("Invalid Choice")