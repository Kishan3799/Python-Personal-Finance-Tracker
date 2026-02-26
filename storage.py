import json
from config import FILE_PATH
import os
# save transaction in a file
def save_transaction(transaction):
    with open(FILE_PATH, 'a') as file:
        file.write(json.dumps(transaction) + '\n')

# load transactions from a file
def load_transactions():
    """Load all transactions from file. Returns empty list if file doesn't exist."""
    if not os.path.exists(FILE_PATH):
        return []
    
    try:
        with open(FILE_PATH, 'r') as file:
            transaction_list = [json.loads(line) for line in file]
        return transaction_list
    except (json.JSONDecodeError, IOError) as e:
        print(f"Error reading file: {e}")
        return []


def rewrite_transactions(transaction_list):
    """Rewrite the entire file with the given transaction list."""
    with open(FILE_PATH, 'w') as file:
        for transaction in transaction_list:
            file.write(json.dumps(transaction) + '\n')

