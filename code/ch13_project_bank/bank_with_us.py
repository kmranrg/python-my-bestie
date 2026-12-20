print("***** BankWithUs *****")

bank = {}

while True:
    print("\n----- Main Menu -----")
    print("1. New customer")
    print("2. Existing customer")
    print("3. Exit")
    choice = input("Enter choice: ")

    match choice:
        case "1":
            account_no = input("Choose an account number: ")
            if account_no in bank:
                print("Sorry, that account number is taken.")
                continue

            name = input("Name: ")
            city = input("City: ")
            age = int(input("Age: "))
            account_type = input("Account type (savings/current): ")
            deposit = int(input("Opening deposit (₹): "))

            bank[account_no] = {
                "name": name,
                "city": city,
                "age": age,
                "type": account_type,
                "balance": deposit,
            }
            print(f"Account {account_no} created for {name}.")

        case "2":
            account_no = input("Enter your account number: ")
            if account_no not in bank:
                print("Account not found.")
                continue

            customer = bank[account_no]
            print(f"Welcome back, {customer['name']}!")

            while True:
                print("\n----- Account Menu -----")
                print("1. Check balance")
                print("2. Withdraw")
                print("3. Deposit")
                print("4. Back to main menu")
                option = input("Enter choice: ")

                match option:
                    case "1":
                        print(f"Balance: ₹{customer['balance']}")
                    case "2":
                        amount = int(input("Amount to withdraw (₹): "))
                        if amount <= 0:
                            print("Please enter a positive amount.")
                        elif amount > customer["balance"]:
                            print("Sorry, not enough money.")
                        else:
                            customer["balance"] -= amount
                            print(f"Done. New balance: "
                                  f"₹{customer['balance']}")
                    case "3":
                        amount = int(input("Amount to deposit (₹): "))
                        if amount <= 0:
                            print("Please enter a positive amount.")
                        else:
                            customer["balance"] += amount
                            print(f"Done. New balance: "
                                  f"₹{customer['balance']}")
                    case "4":
                        break
                    case _:
                        print("Invalid choice.")

        case "3":
            break

        case _:
            print("Invalid choice.")

print("\n***** Thank you for banking with us *****")
