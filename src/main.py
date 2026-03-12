from TRANSACTION_MANAGER import TransactionManager

manager = TransactionManager()

while True:

    print("\nPersonal Finance Manager")
    print("1 Add Transaction")
    print("2 View Transactions")
    print("3 Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        amount = float(input("Amount: "))
        category = input("Category: ")
        t_type = input("Type (income/expense): ")
        date = input("Date (YYYY-MM-DD): ")

        manager.add_transaction(amount,category,t_type,date)

    elif choice == "2":

        manager.view_transactions()

    elif choice == "3":

        break