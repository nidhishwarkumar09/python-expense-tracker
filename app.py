import csv
import os
from datetime import datetime
from flask import Flask, render_code_template, render_template, request, redirect, url_for

app = Flask(__name__)
EXPENSE_FILE = "expenses.csv"
CATEGORIES = ["Food", "Travel", "Education", "Entertainment", "Others"]

def initialize_file():
    if not os.path.exists(EXPENSE_FILE):
        with open(EXPENSE_FILE, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["date", "category", "amount", "description"])

def get_all_expenses():
    initialize_file()
    expenses = []
    with open(EXPENSE_FILE, mode='r') as file:
        reader = csv.reader(file)
        next(reader, None) # Skip header
        for idx, row in enumerate(reader):
            if len(row) >= 4:
                try:
                    amount = float(row[2])
                    expenses.append({
                        "id": idx,
                        "date": row[0],
                        "category": row[1],
                        "amount": amount,
                        "description": row[3]
                    })
                except ValueError:
                    continue
    return expenses

@app.route("/")
def index():
    expenses = get_all_expenses()
    total_amount = sum(e["amount"] for e in expenses)
    
    # Calculate category summary
    category_totals = {cat: 0.0 for cat in CATEGORIES}
    category_totals["Others"] = 0.0
    for e in expenses:
        cat = e["category"]
        if cat in category_totals:
            category_totals[cat] += e["amount"]
        else:
            category_totals["Others"] += e["amount"]
            
    # Calculate monthly summary
    monthly_totals = {}
    for e in expenses:
        try:
            date_obj = datetime.strptime(e["date"], "%d-%m-%Y")
            month_year = date_obj.strftime("%B %Y")
            monthly_totals[month_year] = monthly_totals.get(month_year, 0.0) + e["amount"]
        except ValueError:
            continue

    return render_template(
        "index.html", 
        expenses=expenses, 
        total=total_amount, 
        categories=CATEGORIES,
        category_totals=category_totals,
        monthly_totals=monthly_totals
    )

@app.route("/add", methods=["POST"])
def add():
    date_input = request.form.get("date")
    category = request.form.get("category")
    try:
        amount = float(request.form.get("amount", 0))
    except ValueError:
        amount = 0.0
    description = request.form.get("description", "").strip()

    if not date_input:
        date_str = datetime.today().strftime("%d-%m-%Y")
    else:
        try:
            # HTML input gives YYYY-MM-DD, convert to DD-MM-YYYY
            valid_date = datetime.strptime(date_input, "%Y-%m-%d")
            date_str = valid_date.strftime("%d-%m-%Y")
        except ValueError:
            date_str = datetime.today().strftime("%d-%m-%Y")

    if amount > 0:
        with open(EXPENSE_FILE, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([date_str, category, amount, description])

    return redirect(url_for("index"))

@app.route("/delete/<int:expense_id>")
def delete(expense_id):
    expenses = get_all_expenses()
    if 0 <= expense_id < len(expenses):
        expenses.pop(expense_id)
        # Rewrite the CSV
        with open(EXPENSE_FILE, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["date", "category", "amount", "description"])
            for e in expenses:
                writer.writerow([e["date"], e["category"], e["amount"], e["description"]])
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True, port=5001)
