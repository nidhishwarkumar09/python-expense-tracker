# Personal Expense Tracker 💳

A terminal and web-based application built in Python to track expenses, categorize spendings, and display interactive charts and monthly summaries. This project demonstrates Python core concepts, File I/O (CSV), and integration with the Flask web framework.

---

## Features

### 💻 1. Command Line Interface (CLI)
- Interactive menu to add, view, and delete expenses.
- Calculates and lists category breakdowns and monthly summaries in the terminal.

### 🌐 2. Web Interface (Flask)
- A modern dashboard UI built with HTML/CSS and served via Flask.
- Dynamic category-wise color badges and spending progress bars.
- Live calculations of monthly breakdowns and category share.
- Persistent storage: Both the CLI and Web apps read/write to the same `expenses.csv` file.

---

## Getting Started

### Prerequisites
Make sure you have Python installed on your machine. Install Flask to run the web interface:
```bash
pip install Flask
```

### Run the Command Line App
To run the terminal menu version:
```bash
python main.py
```

### Run the Flask Web App
To run the web browser version:
```bash
python app.py
```
After running the command, open your browser and navigate to:
👉 **`http://localhost:5001`**

---

## Data Structure
All data is stored in `expenses.csv` with the following structure:
`date,category,amount,description`
