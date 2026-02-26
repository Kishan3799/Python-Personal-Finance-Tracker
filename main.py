from utils import show_menu, get_user_choice
from transaction import add_transaction, view_transaction, edit_transaction, delete_transaction
from reports import generate_monthly_report
from storage import save_transaction

# Main function 
while True:  # Infinite loop
    show_menu()
    user_choice = get_user_choice()
    
    if user_choice == 1:
        # add transaction
        transaction = add_transaction()
        if transaction is not None:
            save_transaction(transaction)
    elif user_choice == 2:
        # view transaction
        view_transaction() 
    elif user_choice == 3:
        # monthly report
        generate_monthly_report()
    elif user_choice == 4:
        # delete transaction
        delete_transaction()
    elif user_choice == 5:
        # edit transaction
        edit_transaction()
    elif user_choice == 0:
        print("Exiting the program.")
        break  # Exit the loop
