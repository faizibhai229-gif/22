import json

class ExpenseTracker:
    def __init__(self):
        self.expenses = []
        self.load_expenses()

    def load_expenses(self):
        try:
            with open('expenses.json', 'r') as file:
                self.expenses = json.load(file)
        except FileNotFoundError:
            self.expenses = []

    def save_expenses(self):
        with open('expenses.json', 'w') as file:
            json.dump(self.expenses, file)

    def add_expense(self, category, amount):
        self.expenses.append({'category': category, 'amount': amount})
        self.save_expenses()

    def get_total_spending(self):
        return sum(expense['amount'] for expense in self.expenses)

if __name__ == '__main__':
    tracker = ExpenseTracker()
    while True:
        print('1. Add Expense')
        print('2. Get Total Spending')
        print('3. Exit')
        choice = input('Enter your choice: ')
        if choice == '1':
            category = input('Enter category (Food, Rent, Travel): ')
            amount = float(input('Enter amount: '))
            tracker.add_expense(category, amount)
            print('Expense added successfully!')
        elif choice == '2':
            total = tracker.get_total_spending()
            print(f'Total Spending: {total}')
        elif choice == '3':
            break
        else:
            print('Invalid choice!')