user = {
    77111: {"pin": 145, "balance": 2500000},
    11676: {"pin": 876, "balance": 100000},
    26785: {"pin": 672, "balance": 5000000},
    70025: {"pin": 789, "balance": 20000},
    90025: {"pin": 709, "balance": 900000},
    54300: {"pin": 112, "balance": 5000},
    74300: {"pin": 116, "balance": 2345000}
}


def login():
    account_number = int(input("Enter your account number: "))
    pin = int(input("Enter your pin: "))

    if account_number in user:
        if pin == user[account_number]["pin"]:
            print("Login successful")
            return account_number

        else:
            print("Incorrect pin")
            return None
    else:
        print("Invalid account number")
        return None


attempts = 0
account_number = None
while attempts < 3:
    account_number = login()

    if account_number is not None:
        logged_in = True
        print("Welcome to SparkleBank")
        break
    else:
        attempts += 1
        print(f"Try again... You have {3 - attempts} attempts left.")

if account_number is None:
    print("Card Blocked")
    exit()



while True:
    print("\n ---- MENU ----")
    print("1. Check Balance")
    print("2. Withdraw")
    print("3. Transfer")
    print("4. Exit")
    try:
        user_choice = int(input("Choose an option: "))
    except ValueError:
        print("Invalid input! Enter a number 1-4")

    if user_choice == 1:
        balance = user[account_number]["balance"]
        print(f"Your current balance is: {balance}")
    elif user_choice == 2:
        try:
            amount = float(input("Enter withdrawal amount: "))
            if amount <= 0:
                print("Withdrawal must be greater than 0")
                continue
            if amount > user[account_number]["balance"]:
                print("Insufficient funds!")
                continue
            user[account_number]["balance"] -= amount
            print(f"Withdrawal successful! New balance: {user[account_number]['balance']}")
        except ValueError:
            print("Invalid amount!")
    elif user_choice == 3:
        try:
            amount = float(input("Enter transfer amount: "))

            if amount <= 200:
                print("Transfer must be greater than 200")
                continue

            if amount > user[account_number]["balance"]:
                print("Insufficient funds!")
                continue

            user[account_number]["balance"] -= amount
            print(f"Transfer successful! New balance: {user[account_number]['balance']}")

        except ValueError:
            print("Unsuccessful Transaction! Invalid amount.")
    elif user_choice == 4:
        print("Thank you for using SparkleBank. Goodbye!")
        break

    else:
        print("Invalid selection. Choose 1-4.")





# Python Banking Program

# def show_balance(balance):
#     print("*********************")
#     print(f"Your balance is ${balance:.2f}")
#     print("*********************")
#
# def deposit():
#     print("*********************")
#     amount = float(input("Enter an amount to be deposited: "))
#     print("*********************")
#     if amount < 0:
#         print("*********************")
#         print("That's not a valid amount")
#         print("*********************")
#         return 0
#     else:
#         return amount
#
# def withdraw(balance):
#     print("*********************")
#     amount = float(input("Enter amount to be withdrawn: "))
#     print("*********************")
#
#     if amount > balance:
#         print("*********************")
#         print("Insufficient funds")
#         print("*********************")
#         return 0
#     elif amount < 0:
#         print("*********************")
#         print("Amount must be greater than 0")
#         print("*********************")
#         return 0
#     else:
#         return amount
#
# def main():
#     balance = 0
#     is_running = True
#
#     while is_running:
#         print("*********************")
#         print("   Banking Program   ")
#         print("*********************")
#         print("1.Show Balance")
#         print("2.Deposit")
#         print("3.Withdraw")
#         print("4.Exit")
#         print("*********************")
#         choice = input("Enter your choice (1-4): ")
#
#         if choice == '1':
#             show_balance(balance)
#         elif choice == '2':
#             balance += deposit()
#         elif choice == '3':
#             balance -= withdraw(balance)
#         elif choice == '4':
#             is_running = False
#         else:
#             print("*********************")
#             print("That is not a valid choice")
#             print("*********************")
#
#     print("*********************")
#     print("Thank you! Have a nice day!")
#     print("*********************")
#
# if __name__ == '__main__':
#     main()
#
