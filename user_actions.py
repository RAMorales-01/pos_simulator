from enum import StrEnum
import products as inv

class Sorting_Actions(StrEnum):
    TYPE = "Sort by Type"
    PRICE = "Sort by Price"
    STOCK = "Sort by Stock"
    BACK = "Go Back"

def display_products(product_items=None):
    """Displays products table. Use all products if list not passed"""
    if product_items == None:
        product_items = inv.products.items()

    print("=" * 55)
    print(f"{'ID':<6} | {'Product':<15} | {'Type':<8} | {'Price':<7} | {'Stock':<5}")
    print("-" * 55)

    for key, value in product_items:

        name = value["name"].title()
        prod_type = value["type"].capitalize()
        price = f"{value['price']:.2f}"
        stock = value["stock"]

        print(f"{key:<6} | {name:<15} | {prod_type:<8} | {price:<7} | {stock:<5}")

    print("=" * 55)

def search_for_products(selected_type: str) -> list[tuple[str, dict]]:
    """Let the user search for a type(drink, snack or food) of product"""
    new_product_table: list[tuple[str, dict]] = []

    for key, value in inv.products.items():
        if value["type"] == selected_type:
            new_product_table.append((key, value))
    
    return new_product_table

def sort_products_by_type() -> list[tuple[str, dict]]:
    """Sorts all products by type(drink, snack or food)"""
    return sorted(inv.products.items(), key=lambda item: item[1]["type"])
    
def sort_products_by_price() -> list[tuple[str, dict]]:
    """Sorts all products by price(from lowest to highest)"""
    return sorted(inv.products.items(), key=lambda item: item[1]['price'])

def sort_products_by_stock() -> list[tuple[str, dict]]:
    """Sorts all products by stock(from highest to lowest)"""
    return sorted(inv.products.items(), key=lambda item: item[1]["stock"], reverse=True)

sort_actions = {
    Sorting_Actions.TYPE: sort_products_by_type,
    Sorting_Actions.PRICE: sort_products_by_price,
    Sorting_Actions.STOCK: sort_products_by_stock,
}

def sort_by(selected_sort_action: Sorting_Actions) -> str:
    """Takes the selected Enum action and directs it to the correct sort function"""
    action_func = sort_actions.get(selected_sort_action)
    if action_func:
        return action_func()
    else:
        return "\n[!] Sorting option not found."
