import time
from enum import StrEnum
import utils
import user_actions as action

class Main_Menu_Options(StrEnum):
    ALL = "Display store products"
    LOOK = "Look for type of products"
    EXIT = "Exit store"

class Submenu_Options(StrEnum):
    ADD = "Add products to shopping cart"
    SORT = "Sort products"
    BACK = "Go back to store front"

def welcome_display():
    """Landing display, welcomes the user"""
    utils.clear_display()
    print("Welcome to your favorite online store! Now loading", end="", flush=True)
    for _ in range(3):
        time.sleep(1)
        print(".", end="", flush=True)
    time.sleep(1)
    utils.clear_display()

def back_to():
    """Show the user a small loading time"""
    print("\nGoing back to previous window. Please wait a moment", end="", flush=True)
    for _ in range(3):
        time.sleep(1)
        print(".", end="", flush=True)

def ask_menu_option(menu_enum: type[StrEnum], header_func=None) -> StrEnum:
    """Displays any Enum menu, validates user input, and returns the selected Enum item"""
    options = list(menu_enum)
    while True:
        utils.clear_display()
        if header_func:
            header_func()
        
        for num, option in enumerate(options, start=1):
            print(f"{num}- {option}")
            time.sleep(0.3)
        
        user_input = input("\nSelect option: ")
        if utils.validate_menu_choice(user_input, menu_enum):
            selected_index = int(user_input.strip()) - 1
            return options[selected_index]
        else:
             input("\n[!] Selected option is not valid. Press ENTER to go back and try again.")

def print_store_banner():
    """Prints the main store banner"""
    print("=" * 50)
    print("****************** ONLINE STORE ******************")
    print("=" * 50)
    print("\nPlease select an option.\n")
    
def store_front() -> Main_Menu_Options:
    """Show to the main menu and returns the selected Main_Menu_Options"""
    return ask_menu_option(Main_Menu_Options, header_func=print_store_banner)

def main_menu_selections(user_action: Main_Menu_Options):
    """Routes the user based on main menu selection"""
    if user_action == Main_Menu_Options.ALL:
        display_store_submenu(action.display_all_products)
    else:
        print("TEST: User choosed look for")#For testing
        input("\nPress ENTER to continue test\n")#For testing

def display_store_submenu(current_view_func):
    """Displays submenu for: add, sort and back options"""
    while True:
        selected_option = ask_menu_option(Submenu_Options, header_func=current_view_func)
        if selected_option == Submenu_Options.BACK:
            back_to()
            break
        elif selected_option == Submenu_Options.ADD:
            print("\nTEST: User chose add to shopping cart\n")
            input("Press ENTER to continue testing.")
        elif selected_option == Submenu_Options.SORT:
            display_sort_menu(current_view_func)

def display_sort_menu(current_view_func):
    """Display sorting options and passes the selected Enum directly to user_actions"""
    while True:
        selected_action = ask_menu_option(action.Sorting_Actions, header_func=current_view_func)
        if selected_action == action.Sorting_Actions.BACK:
            back_to()
            break
        else:
            result = action.sort_by(selected_action)
            print("\n{result}")
            input("Press ENTER to continue with the test")
            break