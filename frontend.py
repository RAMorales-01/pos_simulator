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
        time.sleep(2)
        print(".", end="", flush=True)

    time.sleep(1)
    clear_display()
    
    store_front()#For testing

def store_front():
    """Shows to the user the store banner and currently available options"""
    print("=" * 50)
    print("****************** ONLINE STORE ******************")
    print("=" * 50)

    print("\nWhat do you wish to do?\n")

    for num, option in enumerate(Front_Options, start= 1):
        print(f"{num}- {option}")
        time.sleep(1)

    choice = action.user_input_validation(input("\nSelect option: "), Front_Options)

    #For testing
    if choice == True:
        print("\nUser input exist")
    else:
        print("\nUser input doesn't exist")

    
    
    