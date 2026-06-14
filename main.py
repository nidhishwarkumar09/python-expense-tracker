import csv
import os
from datetime import datetime

# File name for storing expenses
EXPENSE_FILE = "expenses.csv"

# Category choices for consistent categories
CATEGORIES = ["Food", "Travel", "Education", "Entertainment", "Others"]

def initialize_file():
    """Create the CSV file with headers if it doesn't exist."""
    if not os.path.exists(EXPENSE_FILE):
        with open(EXPENSE_FILE, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["date", "category", "amount", "description"])

def display_menu():
    """Print the user options."""
    print("\n" + "="*40)
    print("      PERSONAL EXPENSE TRACKER")
    print("="*40)
    print("1. Add New Expense")
    print("2. View All Expenses")
    print("3. View Category Summary")
    print("4. Exit")
    print("="*40)

def add_expense():
    """Prompt user for details and save a new expense."""
    print("\n--- Add New Expense ---")
    
    # 1. Get Date
    date_input = input("Enter date (DD-MM-YYYY) or press Enter for today: ").strip()
    if not date_input:
        date_str = datetime.today().strftime("%d-%m-%Y")
    else:
        try:
            # Validate date format
            valid_date = datetime.strptime(date_input, "%d-%m-%Y")
            date_str = valid_date.strftime("%d-%m-%Y")
        except ValueError:
            print("❌ Invalid date format. Using today's date.")
            date_str = datetime.today().strftime("%d-%m-%Y")

    # 2. Get Category
    print("\nCategories:")
    for idx, category in enumerate(CATEGORIES, start=1):
        print(f"  {idx}. {category}")
    
    try:
        cat_choice = int(input("Select category number: "))
        if 1 <= cat_choice <= len(CATEGORIES):
            category_str = CATEGORIES[cat_choice - 1]
        else:
            category_str = "Others"
    except ValueError:
        category_str = "Others"

    # 3. Get Amount
    try:
        amount = float(input("Enter amount (in Rs./USD): "))
        if amount <= 0:
            print("❌ Amount must be greater than 0.")
            return
    except ValueError:
        print("❌ Invalid amount. Expense not added.")
        return

    # 4. Get Description
    description = input("Enter short description: ").strip()
    if not description:
        description = "No description"

    # Save to CSV file
    with open(EXPENSE_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date_str, category_str, amount, description])
        
    print(f"\n✅ Expense of {amount} added successfully under '{category_str}'!")

def view_expenses():
    """Read and display all expenses in a formatted table."""
    print("\n--- All Expenses ---")
    if not os.path.exists(EXPENSE_FILE):
        print("No expenses found yet!")
        return

    with open(EXPENSE_FILE, mode='r') as file:
        reader = csv.reader(file)
        header = next(reader, None) # Skip header row
        
        expenses = list(reader)
        if not expenses:
            print("No expenses recorded yet.")
            return

        # Format header
        print(f"{'Date':<12} | {'Category':<15} | {'Amount':<10} | {'Description'}")
        print("-" * 60)
        
        total = 0.0
        for row in expenses:
            if len(row) >= 4:
                date, category, amount_str, desc = row
                try:
                    amount = float(amount_str)
                    total += amount
                    print(f"{date:<12} | {category:<15} | {amount:<10.2f} | {desc}")
                except ValueError:
                    continue
        print("-" * 60)
        print(f"{'TOTAL EXPENSES':<30} | {total:<10.2f}")

def view_summary():
    """Display total spending grouped by category."""
    print("\n--- Spendings by Category ---")
    if not os.path.exists(EXPENSE_FILE):
        print("No expenses found yet!")
        return

    category_totals = {cat: 0.0 for cat in CATEGORIES}
    category_totals["Others"] = 0.0
    overall_total = 0.0

    with open(EXPENSE_FILE, mode='r') as file:
        reader = csv.reader(file)
        next(reader, None) # Skip header
        
        for row in reader:
            if len(row) >= 4:
                _, category, amount_str, _ = row
                try:
                    amount = float(amount_str)
                    overall_total += amount
                    if category in category_totals:
                        category_totals[category] += amount
                    else:
                        category_totals["Others"] += amount
                except ValueError:
                    continue

    if overall_total == 0:
        print("No expenses recorded yet.")
        return

    # Print Summary Table
    print(f"{'Category':<15} | {'Total spent':<12} | {'Percentage'}")
    print("-" * 45)
    for category, total in category_totals.items():
        if total > 0:
            percentage = (total / overall_total) * 100
            print(f"{category:<15} | {total:<12.2f} | {percentage:.1f}%")
    print("-" * 45)
    print(f"{'TOTAL':<15} | {overall_total:<12.2f}")

def main():
    initialize_file()
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ").strip()
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            view_summary()
        elif choice == '4':
            print("\nThank you for using Personal Expense Tracker! Goodbye.")
            break
        else:
            print("❌ Invalid choice. Please select between 1 and 4.")

if __name__ == "__main__":
    main()
