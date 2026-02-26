from config import CATEGORIES
def show_menu():
    print("Welcome to Your Expense tracker.")
    print("Add Transaction press 1.")
    print("View Transaction press 2.")
    print("Generate Monthly Report press 3.")
    print("Delete Transaction press 4. ")
    print("Edit Transaction press 5. ")
    print("Exit press 0.")

def get_user_choice():
    while True:
        try:
            choice = int(input("Enter what you want: "))
            if choice in [0, 1, 2, 3, 4, 5]:
                return choice
            else:
                print("Invalid choice. Please enter 0, 1, 2, 3, 4 or 5.")
        except ValueError:
            print("Invalid input. Please enter a number.")

# Show Categories function
def show_categories():
    print("Choose Categories ")
    for categorie_index, categorie_value in enumerate(CATEGORIES, start=1):
        print(f"{categorie_index}:-    {categorie_value}")