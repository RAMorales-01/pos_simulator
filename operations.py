import products as inv

def display_all_products():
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

def display_product_type():
    pass

def display_product_price():
    pass

def display_product_stock():
    pass

sort_by = {
    "1": display_product_type,
    "2": display_product_price,
    "3": display_product_stock,
}