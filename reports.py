import json
import os
import datetime
from config import FILE_PATH, CATEGORIES
from storage import load_transactions, rewrite_transactions
# Generate Monthly report
def generate_monthly_report():
    try:
        user_input_date = input("Enter Year and month in this formate [YYYY-MM]: ")
        if not user_input_date:
            raise ValueError("Should say no transactions found")
        datetime.datetime.strptime(user_input_date, '%Y-%m')
    except ValueError:
        print("Invalid date format. Please enter the date in YYYY-MM format.")
        return
    
    transaction_list = load_transactions()
    if not transaction_list:  # Checks both empty and None
        print("No transactions found! Please add a transaction.")
        return
    
    filtered_list = [filtered for filtered in transaction_list if filtered['date'].startswith(user_input_date)]
    if filtered_list == []:
        print("Not any transaction is present in this month! Please add a transaction.")
    else:
        income_by_category = {}
        expense_by_category = {}
        total_income = 0
        total_expense = 0
        print(f"Monthly Report of the Year-Month: {user_input_date}")
        for filtered_transaction in filtered_list:
            category = filtered_transaction['category']
            if filtered_transaction["type"] == 'income':
                if category not in income_by_category:
                    income_by_category[category] = 0
                income_by_category[category] += filtered_transaction.get("amount", 0)
                total_income += filtered_transaction.get("amount", 0)
            elif filtered_transaction["type"] == 'expense':
                if category not in expense_by_category:
                    expense_by_category[category] = 0
                expense_by_category[category] += filtered_transaction.get("amount", 0)
                total_expense += filtered_transaction.get("amount", 0)
        print(f"Found {len(filtered_list)} transactions in this month.")
        print(f"Total Income: {total_income}")
        print(f"Total Expense: {total_expense}")
        print(f"Net Balance: {total_income - total_expense}")
        print("Income by Category:")
        sorted_income = dict(sorted(income_by_category.items(), key=lambda item: item[1], reverse=True))
        for category, total in sorted_income.items():
            print(f"{category}: {total} ({(total/total_income)*100:.2f}% of income)")
        print("Expense by Category:")
        sorted_expense = dict(sorted(expense_by_category.items(), key=lambda item: item[1], reverse=True))
        for category, total in sorted_expense.items():
            print(f"{category}: {total} ({(total/total_expense)*100:.2f}% of expense)")

