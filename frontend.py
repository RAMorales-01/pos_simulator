import os
import time
import products as inv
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
    
    display_products()#For testing.
    print("-" * 50)#For testing.
    input("Press Enter to continue to next test")#For testing
    test = action.sort_by()
    print(test)


def display_products():
    """Displays to the user all available products in the shop"""
    print("=" * 50)
    print(f"{'ID':<6} | {'Product':<15} | {'Type':<8} | {'Price':<7} | {'Stock':<5}")
    print("-" * 50)

    for key, value in inv.products.items():

        name = value["name"].title()
        prod_type = value["type"].capitalize()
        price = f"{value["price"]:.2f}"
        stock = value["stock"]

        print(f"{key:<6} | {name:<15} | {prod_type:<8} | {price:<7} | {stock:<5}")

    print("=" * 50)
    