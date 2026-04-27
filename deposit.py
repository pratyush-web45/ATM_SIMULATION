import datetime

def add_money(balance, history):
    try:
        amount = float(input("Enter deposit amount: ₹"))

        if amount <= 0:
            print("Invalid amount!")
            return balance

        balance += amount

        
        time = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        history.append(f"{time} - Deposited ₹{amount:.2f}")

        print("Deposit successful!")

    except ValueError:
        print("Invalid input!")

    return balance