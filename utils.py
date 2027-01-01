import os
import time
from enum import StrEnum
import products as table
import user_actions as action

"""
This module contains functions for several actions that repeat across the program run time
and some functions to validate information or user inputs
"""

def clear_display():
    """
    Clears terminal
    """
    os.system('cls' if os.name == 'nt' else 'clear')

def render_current_view(menu_options: type[StrEnum], header_func=None) -> StrEnum:
    """
    Renders passed enum options list for current window in frontend module and if header(store banner or product table) 
    is passed, else displays only the enum options for the user to select
    """
    if header_func:
        header_func()

    enumerate_enum_options(menu_options)
    user_choice = ask_menu_option(menu_options)

    if user_choice:
        return user_choice

def print_product_table(filtered_products=None):
    """
    Displays to the user the product table, if no list is passed diplays all products in the store
    """
    if filtered_products == None:
        filtered_products = table.all_products.items()
    
    print("=" * 55)
    print(f"{'ID':<4} | {'Name':<16} | {'Type':<12} | {'Price':<6} | {'Stock':<6}")
    print("-" * 55)

    for prod_id, value in filtered_products:
        product_name = value['name'].title()
        product_type = value['type'].capitalize()
        product_price = f"{value['price']:.2f}"
        product_stock = value['stock']
        print(f"{prod_id:<4} | {product_name:<16} | {product_type:<12} | {product_price:<6} | {product_stock:<6}")
    
    print("=" * 55)

def get_product_types() -> list:
    """
    Returns a list with all the type of products for the user.
    """
    product_category_list = []

    for value in table.all_products.values():
        if "type" in value and value["type"] not in product_category_list:
            product_category_list.append(value["type"])

    return product_category_list

def get_product_prices() -> list:
    """
    Returns a list with all the price of the products for the user.
    """
    product_prices_list = []

    for value in table.all_products.values():
        if "price" in value:
            product_prices_list.append(value["price"])
    
    return product_prices_list

def print_product_types(types: list):
    """
    Helper method, prints returned list from func(get_product_types)
    """
    print("\nOur Product categories: ")
    print("=" * 55)

    for prod_type in types:
        print(f"[{prod_type}]", end=" ", flush=True)
    
    print("")

def print_price_message():
    """
    Helper method, prints intructions for the user on how sorting products by price range works
    """
    print("\nSearch products by price range: ")
    print("=" * 55)
    print("To filter by price range user must type the max price range.")
    print("[!]NOTE: Price range cannot be a negative value or zero.")

def print_stock_message():
    """
    Helper method, prints instructions for the user on how sorting products by stock quantity works
    """
    print("\nSearch products by stock quantity: ")
    print("=" * 55)
    print("Sort from:")
    print("-Less to more stock")
    print("-more to less stock")

def enumerate_enum_options(menu_options: type[StrEnum]):
    """
    Func to enumerate and display the passed enum as selectable options for the user
    """
    current_options = list(menu_options)

    print("")

    for number, option in enumerate(current_options, start=1):
        print(f"{number}- {option}")
        time.sleep(0.5)
    
def not_valid_prompt_message(prompt_message: str):
    """
    Displays to the user a message for the selection of an invalid or non existing option
    """
    print(prompt_message)
    input("************ Press ENTER to go back and try again. ************")

def get_user_input(prompt: str, user_input: str) -> str:
    """
    Prompts user for input in a menu.
    """
    print(f"\n{prompt}")
    time.sleep(0.5)

    return input(user_input).strip().lower() 

def validate_menu_choice(user_input: str, menu_options: type[StrEnum]) -> bool:
    """
    Takes and validates the user input and confirms matches one of the passed enum options
    """
    if not user_input.isdigit():
        return False
    
    option_index = int(user_input)

    if option_index < 1 or option_index > len(menu_options):
        return False
    else:
        return True

def ask_menu_option(menu_options: type[StrEnum]) -> StrEnum:
    """
    Manages that user input matches the passed enum options.
    """
    current_options = list(menu_options)

    user_input = get_user_input("\nPlease select one option", ": ")

    if validate_menu_choice(user_input, menu_options):
        selected_option_index = int(user_input) - 1
        return current_options[selected_option_index]

def ask_type_filter() -> tuple[bool, str]:
    """
    Manages that user input matches the product categories inside the dictionary. 
    """
    user_input = get_user_input("\nEnter what category of products you whish to look for", "Search for: ")
    is_valid = validate_type_input(user_input)

    if is_valid:
        return True, user_input
    else:
        return False, not_valid_prompt_message("\n[!][INVALID] product input is not a category in the store.")
    
def validate_type_input(user_input: str) -> bool:
    """
    Using func get_product_types as helper method, this func validates that the user input for 
    'filter by type of product' 
    matches with the dictionary that contains all products sold by the store.
    """
    clean_input = user_input.strip().lower()

    product_categories_list = get_product_types()

    for prod_type in product_categories_list:
        if prod_type == clean_input:
            return True
    
    return False

def ask_add_product_shopping_cart():
    """
    Manages the procedure of adding a product o the shopping cart.
    """
    selected_prod_id = get_user_input("To add a product to the shopping cart enter product id", "Prod ID: ")
    id_is_valid = validate_prod_id(selected_prod_id)

    if id_is_valid:
        prod_input_quantity = get_user_input("Select how many of this product you whish to add to the shopping cart", "Add: ")
        selected_quantity = validate_integer_input(prod_input_quantity)
        qty_is_valid = validate_prod_stock(selected_prod_id, selected_quantity)

        if qty_is_valid:
            action.add_to_cart(selected_prod_id, selected_quantity)
        else:
            not_valid_prompt_message("\n[!][INVALID] quantity cannot exceed stock and cannot be '0'.")
    else:
        not_valid_prompt_message("\n[!][INVALID] product id does not match any id in the store.")

    
def validate_integer_input(user_input: str) -> int:
    """
    Validates that the user input is an integer number.
    """
    if not user_input.isdigit() and user_input.isdigit() <= 0:
        return not_valid_prompt_message("\n[!][INVALID] quantity must be a positive integer number and over zero.")
    else:
        valid_integer = int(user_input)
        return valid_integer  

def validate_prod_id(pord_id_input: str) -> bool:
    """
    Validates that the user input for the product id matches with the id inside the dictionary.
    """
    for key in table.all_products:
        if key == pord_id_input:
            return True

    return False 

def validate_prod_stock(prod_id: str, selected_quantity: int) -> bool:
    """
    Validates that the user input for the quantity of the choosen product 
    does not exceed the selected product stock.
    """
    product_stock = table.all_products[prod_id]["stock"]

    if selected_quantity <= product_stock and selected_quantity > 0:
        return True
    else:
        return False

def ask_product_price_range() -> tuple[bool, int]:
    """
    Using func get_product_prices as helper method, this func validates that the user input for 
    'filter by price of product' 
    matches with the dictionary that contains all products sold by the store.
    """
    price_range_input = validate_integer_input(get_user_input("Enter a price max limit for the products.", "Max price of:$ "))

    if isinstance(price_range_input, int):
        return True, price_range_input
    else:
        return False, 0


        

