import pos_enums  as selection
import products as table

""" 
This module contains all actions the user can do across the program, from filtering the product
table to add products to the shopping cart.
"""

def filter_product_table():
    pass

def sort_by_type(selected_type: str) -> list[tuple[str, dict]]:
    """
    Filters product table by the 'type' value of the products(drink, snack, candy and so on).
    """
    filtered_table: list[tuple[str, dict]] = []

    for key, value in table.all_products.items():
        if value['type'] == selected_type:
            filtered_table.append((key, value))

    return filtered_table 

def add_to_cart(selected_prod_id: str, selected_quantity: int):
    """
    Adds products to the shopping cart by product id
    """
    #TODO: Implement code to add to the shopping cart.