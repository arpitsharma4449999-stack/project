import json 
from datetime import datetime
import matplotlib.pyplot as plt

FILE = "expenses.json"

def load_expenses():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    
def save_expenses():
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent = 4)

expenses = load_expenses()

def add_expense():
    amount= float(input("enter a amount"))
    category= float(input("enter a amount"))
    note= float(input("enter a amount"))
    today= datetime.now().strfttime("%y-%m-%d")

    expenses.append({
        "amount": amount,
        "category": category,
        "note": note,
        "date":today
    })

    save_expenses()
    print("expenses added successfully!")

    def view_expenses():
        if not expenses:
            print("\n no expenses found")
            return
        
        print("\n all exppenses")
        for i , e in enumerate(expenses, 1):
            print(f"{i}.₹{e['amount']} | {e['category']} | {e['note']} | {e['date']}" )

        def total_expenses():
            total = sum(e["amount"] for e in expenses)
            print(f"\n amount of money spent {total}" )

        
        def delete_expenses():
            view_expenses()
            if not expenses:
                return
            
            idx= int(input("\n enter a expense number to delete "))
            if 1<=idx <=len(expenses):
                removed = expenses.pop(idx-1)
                save_expenses()
                print(f"deleted:{removed['amount']} | {removed['category']}")
            else:
                print("invalid choice")

        def category_summary():
            if not expenses:
                print("no data")
                return

    