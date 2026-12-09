import os
import time
from enum import StrEnum
import user_actions as action

class Main_Menu_Options(StrEnum):
    ALL = "Display store products"
    LOOK = "Look for type of products"
    EXIT = "Exit store"

class Submenu_Options(StrEnum):
    ADD = "Add products to shopping cart"
    SORT = "Sort products"
    BACK = "Go back to store front"

class Sorting_Actions(StrEnum):
    TYPE = "Sort by Type"
    PRICE = "Sort by Price"
    STOCK = "Sort by Stock"
    BACK = "Go back"

def clear_display():
    """Clears terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def welcome_display():
    """Landing display, welcomes the user"""
    clear_display()
    print("Welcome to your favorite online store! Now loading", end="", flush=True)
    
    for _ in range(3):
        time.sleep(1)
        print(".", end="", flush=True)

    time.sleep(1)
    clear_display()

def back_to():
    """Show the user a small loading time"""
    print("\nGoing back to previous window. Please wait a moment", end="", flush=True)
    
    for _ in range(3):
        time.sleep(1)
        print(".", end="", flush=True)
    
def store_front() -> Main_Menu_Options:
    """Show to the user the store banner and let choose actions(look, display all and exit)"""
    while True:
        clear_display()
        print("=" * 50)
        print("****************** ONLINE STORE ******************")
        print("=" * 50)

        print("\nPlease select an option.\n")

        for num, option in enumerate(Main_Menu_Options, start= 1):
            print(f"{num}- {option}")
            time.sleep(0.3)

        user_input = input("\nSelect option: ")

        if action.user_input_validation(user_input, Main_Menu_Options) == True:
            selected_index = int(user_input.strip()) - 1
            return list(Main_Menu_Options)[selected_index]#Temp list with the index of the selected enum
        else:
            input("\n[!] Selected option is not valid. Press ENTER to go back and try again.")

def main_menu_selections(user_action):
    """Show to the user All products or Sort products"""
    if user_action == Main_Menu_Options.ALL:
        display_store_submenu(action.display_all_products)
    else:
        print("TEST: User choosed look for")#For testing
        input("\nPress ENTER to continue test\n")#For testing

def display_store_submenu(current_action):
    """Displays to the user a submenu for: add, sort and back options"""
    while True:
        clear_display()
        current_action()

        for num, option in enumerate(Submenu_Options, start= 1):
            print(f"{num}- {option}")
            time.sleep(0.3)

        user_input = input("\nSelect option: ")

        if action.user_input_validation(user_input, Submenu_Options) == True:
            selected_index = int(user_input.strip()) - 1
            selected_option = (list(Submenu_Options)[selected_index])

            if selected_option == Submenu_Options.BACK:
                back_to()
                break
            else:
                submenu_selection(selected_option, current_action)
        else:
            input("\n[!] Selected option is not valid. Press ENTER to go back and try again.")

def submenu_selection(user_action, current_action):
    """Takes the user to one of the submenu options"""
    if user_action == Submenu_Options.ADD:
        print("\nTEST: User choosed add to shopping cart\n")#For testing
        input("Press ENTER to continue testing.")#For testing
    elif user_action == Submenu_Options.SORT:
        display_sort_menu(current_action)

def display_sort_menu(current_action):
    """Display to the user the sorting type actions"""
    while True:
        clear_display()
        current_action()

        for num, option in enumerate(Sorting_Actions, start= 1):
            print(f"{num}- {option}")
            time.sleep(0.3)  

        user_input = input("\nSelect option: ")

        if action.user_input_validation(user_input, Sorting_Actions) == True:
            selected_index = int(user_input.strip()) - 1
            selected_action = (list(Sorting_Actions)[selected_index])

            if selected_action == Sorting_Actions.BACK:
                back_to()
                break
            else:
                test = action.sort_by(user_input)
                print(f"\n{test}")#For testing
                input("Press ENTER to continue with the test")#For testing
                break
        else:
            input("\n[!] Selected option is not valid. Press ENTER to go back and try again.")
    
    
    