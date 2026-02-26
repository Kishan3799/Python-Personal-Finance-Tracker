# Add transaction function
from config import FILE_PATH, CATEGORIES
from storage import load_transactions, rewrite_transactions
from utils import show_categories
import os
import datetime
import json


def add_transaction():
    transaction = {}
    # input validation for description, amount, type and date
    try:
        transaction_description = input("Enter transaction description: ")
        if not transaction_description:
            raise ValueError("Description cannot be empty.")
        
        transaction_amount = int(input("Enter the amount: "))
        if transaction_amount <= 0:
            raise ValueError("Amount must be a positive integer.")
        
        transaction_type = input("Enter the type of transaction (income/expense): ")
        if transaction_type not in ['income', 'expense']:
            raise ValueError("Transaction type must be either 'income' or 'expense'.")
        
        transaction_date = input("Enter the date of transaction (YYYY-MM-DD): ")
        if not transaction_date or not datetime.datetime.strptime(transaction_date, '%Y-%m-%d'):
            raise ValueError("Date cannot be empty.")
        
        show_categories()
        while True:
            try:
                transaction_category = int(input("Enter category number: "))
                if transaction_category < 1 or transaction_category > len(CATEGORIES):
                    print("Invalide category. Please choose a valid number")
                    continue
                break
            except ValueError:
                print("Please enter  a number.")
    except ValueError as e:
        print(e)
        return None
 
    transaction["date"] = transaction_date
    transaction["type"] = transaction_type
    transaction["amount"] = transaction_amount
    transaction["description"] = transaction_description
    transaction['category'] = CATEGORIES[transaction_category-1]
    return transaction

# viwe transaction function
def view_transaction():
    transaction_list = load_transactions()
    if not transaction_list:  # Checks both empty and None
        print("No transactions found! Please add a transaction.")
        return
    for transaction in transaction_list:
        print(f"Transaction #{transaction_list.index(transaction)+1}")
        print(f"{'#'* 50}")
        for key,value in transaction.items():
            print(f"{'-' * 20}")
            print(f"{key} : {value}")
        print(f"{'#'* 50}")

# Delete Transaction 
def delete_transaction():
    transaction_list = load_transactions()
    if not transaction_list:  # Checks both empty and None
        print("No transactions found! Please add a transaction.")
        return
    
    # Displaying transaction with index number
    for transaction in transaction_list:
        print(f"Transaction #{transaction_list.index(transaction)+1}")
        print(f"{'#'* 50}")
        for key,value in transaction.items():
            print(f"{'-' * 20}")
            print(f"{key} : {value}")
        print(f"{'#'* 50}")

    # Ask user which number to delete
    try:
        user_ask = int(input("Enter transaction number to delete: "))
        if user_ask <= 0 or user_ask > len(transaction_list):
            print("Invalid transaction number.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    
    # Remove the transaction from the list 
    del transaction_list[user_ask-1]

    # Rewrite the entire file with remaining transactions
    rewrite_transactions(transaction_list)
    
    # Inform the user that the transaction has been deleted
    print(f"Transaction #{user_ask} has been deleted successfully.")


# Edit Transaction
def edit_transaction():
    transaction_list = load_transactions()
    if not transaction_list:  # Checks both empty and None
        print("No transactions found! Please add a transaction.")
        return
    
    # Displaying transaction with index number
    for transaction in transaction_list:
        print(f"Transaction #{transaction_list.index(transaction)+1}")
        print(f"{'#'* 50}")
        for key,value in transaction.items():
            print(f"{'-' * 20}")
            print(f"{key} : {value}")
        print(f"{'#'* 50}")

    # Ask user which number to delete
    try:
        user_ask = int(input("Enter transaction number to be edit: "))
        if user_ask <= 0 or user_ask > len(transaction_list):
            print("Invalid transaction number.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return
    
    # Showing current values 
    current_transaction = transaction_list[user_ask-1]
    print("Current values:")
    for key, value in current_transaction.items():
        print(f"{key}: {value}")
    
    # Ask user for new values
    print("Enter new values (leave blank to keep current value):")
    new_description = input("New description: ")    
    new_amount = input("New amount: ")
    new_type = input("New type (income/expense): ") 
    new_date = input("New date (YYYY-MM-DD): ")
    show_categories()

    while True:
        try:
            new_category_input = input("New category number (or press Enter to keep current): ")
            if not new_category_input:  # User pressed Enter
                new_category = None
                break
            new_category = int(new_category_input)
            if new_category < 1 or new_category > len(CATEGORIES):
                print("Invalid category. Please choose a valid number.")
                continue
            break
        except ValueError:
            print("Please enter a number.")
    
    # Update the transaction with new values
    if new_description:
        current_transaction['description'] = new_description
    if new_amount:
        try:
            new_amount = int(new_amount)
            if new_amount <= 0:
                print("Amount must be a positive integer. Keeping current value.")
            else:
                current_transaction['amount'] = new_amount
        except ValueError:
            print("Invalid amount. Keeping current value.")

    if new_type:
        if new_type.lower() in ['income', 'expense']:
            current_transaction['type'] = new_type.lower()
        else:
            print("Invalid type. Must be 'income' or 'expense'. Keeping current value.")

    if new_date:
        try:
            datetime.datetime.strptime(new_date, '%Y-%m-%d')
            current_transaction['date'] = new_date
        except ValueError:
            print("Invalid date format. Must be YYYY-MM-DD. Keeping current date.")

    if new_category is not None:
        current_transaction['category'] = CATEGORIES[new_category - 1]

    # Rewrite the entire file with updated transactions
    rewrite_transactions(transaction_list)

    print(f"Transaction #{user_ask} has been updated successfully.")
