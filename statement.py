def show_statement(history):
    print("\n Transaction History:")

    if not history:
        print("No transactions yet.")
    else:
        for item in history:
            print(item)  