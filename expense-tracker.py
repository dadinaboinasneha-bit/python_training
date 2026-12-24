import json
import os
expenses = []
budget = 0
        #load existing expenses
def load_expenses():
    global expenses
    if os.path.exists("expenses.txt"):
        with open ("expenses.txt","r") as file:
            expenses = json.load(file)
            #save expenses
def save_expenses():
    with open("expenses.txt","w") as file:
        json.dump(expenses,file,indent=4)

            #add expenses
def add_expenses():
    print("\n--------- Add Expenses ---------")

    date = input("Enter date(DD-MM-YYYY):")
    category = input("Enter Category:")
    description = input("Enter description:")
    try:
        amount = float(input("Enter amount:"))
        if amount <= 0:
            print("Amount must be greater than zero.")
    except ValueError:
        print("Please enter valid amount.")
        return
    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }
    expenses.append(expense)
    save_expenses()
    print("Expenses added successfully.")
    # view all expenses
def view_expenses():
    print("\n--------- All Expenses ---------")
    if len(expenses) == 0:
        print("No Expenses Found!..")
        return
    for index,expense in enumerate(expenses, start=1):
        print("\nExpenses ID:", index)
        print("Date:", expense["date"])
        print("Category:", expense["category"])
        print("Desription:", expense["description"])
        print("Amount: Rs.", expense["amount"])
    # calculate total expenses
def total_expenses():
    total = 0
    for expense in expenses:
        total = total + expense["amount"]
    print("\n Total Expenses: Rs.", total)
    # calculate category wise summary
def category_summary():
    summary={}
    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]
        if category in summary:
            summary[category] += amount

        else:
            summary[category] = amount
    print("\n -------- Category Summary ------------")
    for category, amount in summary.items():
        print(category, ": Rs.", amount)
    # Search the expenses
def search_expenses():
    category = input("Enter Category to search:")
    found = False
    for expense in expenses:
        if expense["category"].lower() == category.lower():
            print(expense)
            found = True
    if not found:
        print("No matching expense found!")
    # Delete expenses
def delete_expenses():
    view_expenses()
    if len(expenses) == 0:
        return
    try:
        expense_id = int(input("Enter expense id to delete:"))
        if 1 <= expense_id <= len(expenses):
            expenses.pop(expense_id - 1)
            save_expenses()
            print("Expense deleted successfully.")
        else:
            print("Invalid expense ID.")
    except ValueError:
        print("Please enter a valid number!..")
# set and check budget
def set_budget():
    global budget
    try:
        budget = float(input("Enter monthly budget:"))
        if budget <= 0:
            print("Budget must be greater than zero!..")
            return
        total = sum(expense["amount"] for expense in expenses)
        print("Total Spent: Rs.", total)
        print("Remaining Budget: Rs.", budget - total)
        if total > budget:
            print("Warning! You exceeded your budget.")
    except ValueError:
        print("Invalid Budget amount!..")
    # Main application
def main():
    load_expenses()
    while True:
        print("\n ----------- Personal Expense Tracker -----------")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Category Summary")
        print("5. Search Expense")
        print("6. Delete Expense")
        print("7. Set Budget")
        print("8. Exit")

        choice = input("Enter Your Choice:")
        if choice == "1":
            add_expenses()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            search_expenses()
        elif choice == "6":
            delete_expenses()
        elif choice == "7":
            set_budget()
        elif choice == "8":
            print("Thank You for using Expense Tracker!..")
            break
        else:
            print("Invalid choice!.. Try again")
main()
