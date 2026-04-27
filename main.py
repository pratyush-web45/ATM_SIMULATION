import balance
import deposit
import withdraw
import statement
import datetime

def main():
    user_balance = 1000.0
    transaction_history = []

    pin = "9336"
    attempts = 3

    while attempts > 0:
        entered = input("Enter your ATM PIN: ")

        if entered == pin:
            print(" Login successful!")
            break
        else:
            attempts -= 1
            print(f" Incorrect PIN! Attempts left: {attempts}")

    if attempts == 0:
        print(" Card blocked!")
        return

    while True:
        now = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        print("\n" + "="*35)
        print("         ATM MACHINE")
        print("="*35)
        print(f" {now}")
        print("\n1. Display Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Statement")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            balance.show_balance(user_balance)
            input("\nPress Enter to continue...")

        elif choice == '2':
            user_balance = deposit.add_money(user_balance, transaction_history)
            input("\nPress Enter to continue...")

        elif choice == '3':
            user_balance = withdraw.take_money(user_balance, transaction_history)
            input("\nPress Enter to continue...")

        elif choice == '4':
            statement.show_statement(transaction_history)
            input("\nPress Enter to continue...")

        elif choice == '5':
            print(" Thank you for using ATM!")
            break

        else:
            print(" Invalid choice!")
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()