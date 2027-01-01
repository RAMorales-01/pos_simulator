import products as table
import shopping_cart as add_to

""" 
This module contains all actions the user can do across the program, from filtering the product
table to add products to the shopping cart.
"""

def sort_by_type(selected_type: str) -> list[tuple[str, dict]]:
    """
    Filters product table by the 'type' value of the products(drink, snack, candy and so on).
    """
    filtered_table: list[tuple[str, dict]] = []

    for key, value in table.all_products.items():
        if value['type'] == selected_type:
            filtered_table.append((key, value))

    return filtered_table 

def sort_by_price(selected_price_range: int) -> list[tuple[str, dict]]:
    """
    Filters product table by the price range selected by the user.
    """
    filtered_table: list[tuple[str, dict]] = []

    for key, value in table.all_products.items():
        if value['price'] <= selected_price_range and selected_price_range > 0:
            filtered_table.append((key, value))
    
    return filtered_table

def add_to_cart(selected_prod_id: str, selected_quantity: int):
    """
    Adds products to the shopping cart by product id
    """
    add_to.cart[selected_prod_id] = {
                'name': table.all_products[selected_prod_id]['name'],
                'price': table.all_products[selected_prod_id]['price'],
                'qty': selected_quantity    
    }

def display_shopping_cart_contents():
    """
    Let the user see the current contents of his/her shopping cart
    during the runtime of the program.
    """
    print("\nSHOPPING CART:")

    if not add_to.cart:
        print("\n============================= EMPTY =============================")

    for product_id, info in add_to.cart.items():
        name = info['name'].capitalize()
        price = f"{info['price']:.2f}"
        qty = info['qty']
        print(f"ID: {product_id:<4} | Product: {name:<16} | ${price:<6}(P/U) | Qty: {qty:<6}")
        print("=" * 65)

    input("\nPress Enter to continue shopping.")

