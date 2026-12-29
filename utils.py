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
    Returns a list with all the type of products for the user
    """
    product_category_list = []

    for value in table.all_products.values():
        if "type" in value and value["type"] not in product_category_list:
            product_category_list.append(value["type"])

    return product_category_list

def print_product_types(types: list):
    """
    Helper method, prints returned list from func(get_product_types)
    """
    print("\nOur Product categories: ")
    print("=" * 55)

    for prod_type in types:
        time.sleep(0.5)
        print(f"[{prod_type}]", end=" ", flush=True)
    
    print("")

def print_price_message():
    """
    Helper method, prints intructions for the user on how sorting products by price range works
    """
    time.sleep(0.8)
    print("\nSearch products by price range: ")
    print("=" * 55)
    print("To filter by price range user must type the max price range.")
    print("[!]NOTE: Price range cannot be a negative value or zero.")

def print_stock_message():
    """
    Helper method, prints instructions for the user on how sorting products by stock quantity works
    """
    time.sleep(0.8)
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
    Prompts user for input for a selectable option in a menu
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

def ask_type_filter() -> list[tuple[str, dict]]:
    """
    Manages that user input matches the product categories inside the dictionary. 
    """
    user_input = get_user_input("\nEnter what category of products you whish to look for", "Search for: ")
    is_valid = validate_type_input(user_input)

    if is_valid:
        selected_product_category_list = action.sort_by_type(user_input)
        return selected_product_category_list
    else:
        return not_valid_prompt_message("\n[!][INVALID] product input is not a category in the store.")
    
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

def validate_prod_id(pord_id_input: str) -> bool:
    """
    Validates that the user input for the product id matches with the id inside the dictionary.
    """
    for key in table.all_products:
        if key == pord_id_input:
            return True

    return False 

def validate_prod_stock(prod_id: str, prod_quantity_input: str) -> bool:
    """
    Validates that the user input for the quantity of the choosen product 
    does not exceed the selected product stock.
    """
    selected_quantity = int(prod_quantity_input)
    product_stock = table.all_products[prod_id]["stock"]

    if selected_quantity <= product_stock and selected_quantity > 0:
        return True
    else:
        return False


        

