from enum import StrEnum
import products as inv

class Sorting_Actions(StrEnum):
    TYPE = "Sort by Type"
    PRICE = "Sort by Price"
    STOCK = "Sort by Stock"
    BACK = "Go Back"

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

def display_products_by_type() -> str:
    """Sorts all products by type(drink, snack or food)"""
    return("TEST: Sorted products by 'type'")#For testing

def display_products_by_price() -> str:
    """Sorts all products by price(from lowest to highest)"""
    return("TEST: Sorted products by 'price'")#For testing

def display_products_by_stock() -> str:
    """Sorts all products by stock(from highest to lowest)"""
    return("TEST: Sorted products by 'stock'")#For testing

sort_actions = {
    Sorting_Actions.TYPE: display_products_by_type,
    Sorting_Actions.PRICE: display_products_by_price,
    Sorting_Actions.STOCK: display_products_by_stock,
}

def sort_by(selected_sort_action: Sorting_Actions) -> str:
    """Takes the selected Enum action and directs it to the correct sort function"""
    action_func = sort_actions.get(selected_sort_action)
    if action_func:
        return action_func()
    else:
        return "\n[!] Sorting option not found."
