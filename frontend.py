import os
import time
from enum import StrEnum
import user_actions as action

class Front_Options(StrEnum):
    ALL = "See all products"
    SORT = "Sort products"
    EXIT = "Exit store"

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
    
def store_front() -> Front_Options:
    """Show to the user the store banner and let choose actions(sort, display all and exit)"""
    while True:
        clear_display()
        print("=" * 50)
        print("****************** ONLINE STORE ******************")
        print("=" * 50)

        print("\nPlease select an option.\n")

        for num, option in enumerate(Front_Options, start= 1):
            print(f"{num}- {option}")
            time.sleep(0.3)

        user_input = input("\nSelect option: ")

        #For testing
        if action.user_input_validation(user_input, Front_Options) == True:
            selected_index = int(user_input.strip()) - 1
            return list(Front_Options)[selected_index]#Temp list with the index of the selected enum
        else:
            input("\n[!] Selected option is not valid. Press ENTER to go back and try again.")

def store_initial_selections(user_action):
    """Aside from the option 'Exit store', initialize the store front options after validation"""
    if user_action == Front_Options.ALL:
        clear_display()
        action.display_all_products()
        input("\nPress ENTER to continue test\n")
    else:
        clear_display()
        print("TEST: User choosed sort")#For testing
        input("\nPress ENTER to continue test\n")#For testing

    
    
    