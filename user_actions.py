import os
import time
from enum import StrEnum
from enum import Enum
import products as inv

#This enum contains the (for now) only valid options for the sorting action.
class Sort_Type(StrEnum):
    TYPE = "1"
    PRICE = "2"
    STOCK = "3"

def clear_display():
    """Clears terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def user_input_validation(user_input: str, enum_menu: type[Enum]) -> bool:
    """Validates if user input is a 1 digit position of the enum with the valid options"""
    if not user_input.strip().isdigit():
        return False

    index = int(user_input.strip())

    if index < 1 or index > len(enum_menu):
        return False
    else:
        return True
    
def display_all_products():
    """Displays to the user all available products in the shop"""
    print("=" * 55)
    print(f"{'ID':<6} | {'Product':<15} | {'Type':<8} | {'Price':<7} | {'Stock':<5}")
    print("-" * 55)

    for key, value in inv.products.items():

        name = value["name"].title()
        prod_type = value["type"].capitalize()
        price = f"{value["price"]:.2f}"
        stock = value["stock"]

        print(f"{key:<6} | {name:<15} | {prod_type:<8} | {price:<7} | {stock:<5}")

    print("=" * 55)

def sort_by(selected_sort_action):
    """Takes the previous user choosen sorting action and direct it to the correct sort function"""
    if selected_sort_action == Sort_Type.TYPE.value:
        return display_products_by_type()
    elif selected_sort_action == Sort_Type.PRICE.value:
        return display_products_by_price()
    else:
        return display_products_by_stock()

def display_products_by_type() -> str:
    """Sorts all products by type(drink, snack or food)"""
    return("TEST: Sorted products by 'type'")#For testing

def display_products_by_price():
    """Sorts all products by price(from lowest to highest)"""
    return("TEST: Sorted products by 'price'")#For testing

def display_products_by_stock():
    """Sorts all products by stock(from highest to lowest)"""
    return("TEST: Sorted products by 'stock'")#For testing

sort_actions = {
    "1": display_products_by_type,
    "2": display_products_by_price,
    "3": display_products_by_stock,
}
