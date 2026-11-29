import json
from datetime import datetime


class Expense:
    def __init__(self, expense_id: int, title: str, amount: float, category: str):

        if amount <= 0:
            raise ValueError("Amount cannot be less than zero.")
        if not category or not title:
            raise ValueError("Category or Title cannot be empty")
        self.datetime = datetime.now()
        self.expense_id = expense_id
        self.title = title
        self.amount = amount
        self.category = category

    def to_dict(self):
        return {
            "expense_id": self.expense_id,
            "title": self.title,
            "amount": self.amount,
            "category": self.category,
            "datetime": self.datetime.strftime("%Y-%m-%d %H:%M:%S"),
        }


class ExpenseTracker:
    def __init__(self):
        self.expenses = {}

    def add_expense(self, expense):
        if expense.expense_id in self.expenses:
            raise ValueError("The expense with same id already exists.")
        self.expenses[expense.expense_id] = expense

    def remove_expense(self, expense_id):
        if not expense_id in self.expenses:
            raise ValueError("The expense doesnot exist.")
        self.expenses.pop(expense_id)

    def find_expense(self, expense_id):
        if not expense_id in self.expenses:
            raise ValueError("The expense doesnot exist.")
        return self.expenses[expense_id]

    def get_expenses_by_category(self, category):

        category_expenses = [
            category_exp
            for category_exp in self.expenses.values()
            if category_exp.category == category
        ]
        return category_expenses

    def calculate_total(self):
        total_expense = sum(expense.amount for expense in self.expenses.values())
        return total_expense

    def calculate_category_total(self, category):
        total_categroy_expense = sum(
            expense.amount
            for expense in self.expenses.values()
            if expense.category == category
        )
        return total_categroy_expense

    def get_highest_expense(self):
        highest_expense = max(
            self.expenses.values(), key=lambda expense: expense.amount
        )
        return highest_expense

    def export_report(self, filepath):
        report = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "expenses": [expense.to_dict() for expense in self.expenses.values()],
        }
        with open(filepath, "w") as f:
            json.dump(report, f, indent=4)
        print(f"Report exported to {filepath}")


tracker = ExpenseTracker()

expenses = [
    Expense(1, "Lunch", 250, "Food"),
    Expense(2, "Bus fare", 80, "Transport"),
    Expense(3, "Python course", 1500, "Education"),
    Expense(4, "Coffee", 520, "Food"),
    Expense(5, "Movie ticket", 400, "Entertainment"),
    Expense(6, "Groceries", 900, "Food"),
]

for expense in expenses:
    tracker.add_expense(expense)

print("All expenses:", tracker.expenses)
print("Find expense:", tracker.find_expense(3).to_dict())
print("Food expenses:", [e.to_dict() for e in tracker.get_expenses_by_category("Food")])
print("Total expenses:", tracker.calculate_total())
print("Food total:", tracker.calculate_category_total("Food"))
print("Highest expense:", tracker.get_highest_expense().to_dict())

tracker.remove_expense(2)
print("Expenses after removal:", len(tracker.expenses))

tracker.export_report("expense_report.json")
