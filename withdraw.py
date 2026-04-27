import datetime

def take_money(balance, history):

    try:
        amount = float(input("Enter withdrawal amount: ₹"))

        if amount <= 0:
            print("Invalid amount!")
            return balance

        elif amount > 10000:
            print(" Limit exceeded! Max ₹10000 allowed")
            return balance

        elif amount > balance:
            print(" Insufficient balance!")
            return balance

        pin = "9336"
        entered = input("Enter PIN to confirm: ")

        if entered != pin:
            print(" Incorrect PIN!")
            return balance

        time = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        balance -= amount
        history.append(f"{time} - Withdrew ₹{amount:.2f}")

        print(" Withdrawal successful!")
        print(f"{time} - Withdrew ₹{amount:.2f}")

    except ValueError:
        print("Invalid input!")

    return balance