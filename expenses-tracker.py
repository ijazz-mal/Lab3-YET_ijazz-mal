import os

if not os.path.exists("expenses/"):
    os.makedirs("expenses/")

def sum_expenses(file_path):
    total = 0
    with open(file_path, 'r') as f:
        for line in f:
            parts = line.strip().split(':')
            if len(parts) == 3:
                total += float(parts[2].strip())
    return total

if os.path.exists("balance.txt"):
    with open("balance.txt", "r") as f:
        txt = f.read().strip()
        balance = float(txt) if txt else 0.0
else:
    with open("balance.txt", "w") as f:
        f.write("0.0")
    balance = 0.0

rem_balance = balance

def main_menu():
    global rem_balance, balance

    print("*****************************************")
    print("  Welcome to Your Expense Tracker (YET)")
    print("*****************************************")
    print("\n Main Menu:")
    print("1. Check remaining balance")
    print("2. View expense")
    print("3. Add expense")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        print(f"\nYour initial balance: {balance}")

        expenses_folder = 'expenses/'
        tot_expense = 0.0
        for filename in os.listdir(expenses_folder):
            if filename.startswith('expenses_') and filename.endswith('.txt'):
                file_path = os.path.join(expenses_folder, filename)
                tot_expense += sum_expenses(file_path)

        rem_balance = balance - tot_expense
        print(f"Your total expenses: {tot_expense}")
        print(f"Your available balance: {rem_balance}")

        add_choice = input("\nDo you want to add more to your balance? (y/n): ")
        if add_choice.lower() == 'y':
            add_amount = float(input("Enter amount to add: "))
            if add_amount > 0:
                rem_balance += add_amount
                balance += add_amount
                with open("balance.txt", "w") as f:
                    f.write(str(balance))
                print(f"\n{add_amount} added. Your new available balance: {rem_balance}")
            else:
                print("Amount must be positive!")
        elif add_choice.lower() != 'n':
            print("Wrong choice. Try again.")

        main_menu()

    elif choice == '2':
        print("\nSub Menu:")
        print("1. Search by item name")
        print("2. Search by amount")
        print("3. Back to Main Menu")
        choice2 = input("Enter your choice (1-3): ")

        found = False
        if choice2 == '1':
            item_name = input("Enter item name to search: ")
            for filename in os.listdir('expenses/'):
                if filename.startswith('expenses_') and filename.endswith('.txt'):
                    file_path = os.path.join('expenses/', filename)
                    with open(file_path, 'r') as f:
                        for line in f:
                            parts = line.strip().split(':')
                            if len(parts) == 3 and parts[1] == item_name:
                                print(f"ID: {parts[0]}, Name: {parts[1]}, Amount: {parts[2]}")
                                found = True
            if not found:
                print(f"No expenses found with name {item_name}.")
        elif choice2 == '2':
            amt = input("Enter amount to search: ").strip()
            for filename in os.listdir('expenses/'):
                if filename.startswith('expenses_') and filename.endswith('.txt'):
                    file_path = os.path.join('expenses/', filename)
                    with open(file_path, 'r') as f:
                        for line in f:
                            parts = line.strip().split(':')
                            if len(parts) == 3 and parts[2] == amt:
                                print(f"ID: {parts[0]}, Name: {parts[1]}, Amount: {parts[2]}")
                                found = True
            if not found:
                print(f"No expenses found with amount {amt}.")
        elif choice2 != '3':
            print("Wrong choice. Try again.")

        main_menu()

    elif choice == '3':
        print(f"\nAvailable balance: {rem_balance}")
        expense_date = input("Enter expense date (YYYY-MM-DD): ")
        expense_name = input("Enter expense name: ")
        expense_amount = float(input("Enter expense amount: "))
        if expense_amount <= 0:
            print("Amount must be positive!")
            return main_menu()

        if expense_amount > rem_balance:
            print("Insufficient balance! Cannot save expense.")
            return main_menu()

        rem_balance -= expense_amount
        print(f"Expense '{expense_name}' of amount {expense_amount} added.")
        print(f"Available balance now: {rem_balance}")

        expense_file = f"expenses/expenses_{expense_date}.txt"
        if os.path.exists(expense_file):
            with open(expense_file, 'r') as f:
                lines = f.readlines()
            expense_id = len(lines) + 1
        else:
            expense_id = 1

        with open(expense_file, 'a') as f:
            f.write(f"{expense_id}:{expense_name}:{expense_amount}\n")

        main_menu()

    elif choice == '4':
        with open("balance.txt", "w") as f:
            f.write(str(balance))
        print("Exiting the program. Goodbye!")
        exit()

    else:
        print("Wrong choice. Try again.")
        main_menu()

main_menu()

