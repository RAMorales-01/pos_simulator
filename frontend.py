import os
import time
import user_actions as action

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
    
    print("\nStore Options\n") #For testing, remove after.
    action.display_products()
    