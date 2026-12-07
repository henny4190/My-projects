import json
import os

file = "expense_data.json"
expenses = []

def save_file():
    with open(file, "w") as f:
        json.dump(expenses, f, indent=2)

def load_file():
    global expenses
    if os.path.exists(file):
        try:
            with open(file, "r") as f:
                expenses = json.load(f)
        except (json.JSONDecodeError, IOError):
            print("Warning reading file. Starting afresh")
            expenses = []

def add_expense(expenses):
    amount = float(input("Enter an amount: "))
    category = input("Enter a category: ")
    description = input("Enter a description: ")

    expense = {
        "amount": amount,
        "category": category,
        "description": description
    }

    expenses.append(expense)
    save_file()

def view_expense(expenses):
    if len(expenses) == 0:
      print("No expenses found")
      return

    for expense in expenses:
        print(expense)

def cal_tot_spending(expenses):
    total = 0
    
    for expense in expenses:
        total += expense["amount"]
    print(total)

def cal_spnd_by_category(expenses):
    category_total = {}

    for expense in expenses:
        category_total[expense["category"]] = category_total.get(expense['category'], 0) + expense['amount'] 
    
    print(category_total)

def del_expense(expenses):
    if not expenses:
        print("No transaction record to delete.")
        return
    
    for index, expense in enumerate(expenses, start=1):
        print(f'{index} {expense}')

    choice = input("Which expense do you want to delete?")
    expenses.pop(int(choice) - 1)
    save_file()


def main():
    load_file()
    while True:
        print("[1] Add Expense")
        print("[2] View Expense")
        print("[3] total spending")
        print("[4] Spending by category")
        print("[5] Delete Expense")
        print("[6] Exit")

        choice = input("Select an option: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expense(expenses)
        elif choice == "3":
            cal_tot_spending(expenses)
        elif choice == "4":
            cal_spnd_by_category(expenses)
        elif choice == "5":
            del_expense(expenses)
        elif choice == "6":
            print("Goodbye. Your expense is recorded.")
            break
main()