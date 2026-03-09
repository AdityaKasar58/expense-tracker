import sqlite3
import pandas as pd
from datetime import datetime

def create_db():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            date     TEXT,
            category TEXT,
            amount   REAL,
            note     TEXT
        )
    """)
    conn.commit()
    conn.close()

def add_expense():
    category = input("Category (Food/Travel/Shopping/Other): ")
    amount   = float(input("Amount (Rs): "))
    note     = input("Note (optional): ")
    date     = datetime.today().strftime("%Y-%m-%d")
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO expenses (date, category, amount, note) VALUES (?, ?, ?, ?)",
        (date, category, amount, note)
    )
    conn.commit()
    conn.close()
    print("✅ Expense added!")

def view_expenses():
    conn = sqlite3.connect("expenses.db")
    df = pd.read_sql_query("SELECT * FROM expenses", conn)
    conn.close()
    if df.empty:
        print("No expenses found.")
    else:
        print(df.to_string(index=False))

def monthly_report():
    conn = sqlite3.connect("expenses.db")
    df = pd.read_sql_query("SELECT * FROM expenses", conn)
    conn.close()
    if df.empty:
        print("No data.")
        return
    df["date"] = pd.to_datetime(df["date"])
    df["month"] = df["date"].dt.to_period("M")
    report = df.groupby(["month", "category"])["amount"].sum().reset_index()
    print("\n📊 Monthly Report:")
    print(report.to_string(index=False))
    report.to_csv("report.csv", index=False)
    print("✅ Report saved to report.csv")

def delete_expense():
    view_expenses()
    exp_id = int(input("\nEnter ID to delete: "))
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = ?", (exp_id,))
    conn.commit()
    conn.close()
    print("🗑️ Deleted!")

def main():
    create_db()
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Monthly Report + Export CSV")
        print("4. Delete Expense")
        print("5. Exit")
        choice = input("Choose: ")
        if   choice == "1": add_expense()
        elif choice == "2": view_expenses()
        elif choice == "3": monthly_report()
        elif choice == "4": delete_expense()
        elif choice == "5": break
        else: print("Invalid choice!")

if __name__ == "__main__":
    main()