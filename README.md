# Point of Sale Simulator (POS)

This project is a Python practice exercise based on the concepts learned in the book *Python Crash Course (3rd Edition)* (up to Chapter 8: Functions and Modules).

The objective is to simulate a Point of Sale interaction using only the terminal. The user will be able to browse and sort available products, manage a shopping cart, and complete a purchase using cash, credit card, or a bank transfer.

## Project Structure

* `main.py` - Main entry point and primary loop of the program (work in progress).
* `frontend.py` - Terminal user interface, menus, and formatted displays (work in progress).
* `user_actions.py` - Functions handling user inputs and interactive choices (work in progress).
* `operations.py` - Math calculations, taxes, change, and payment-based discounts (work in progress).
* `products.py` - Simulated product inventory and stock management (work in progress).
* `shopping_cart.py` - Shopping cart logic to add, remove, or update selected items (work in progress).
* `receipts.py` - Handles the creation and formatting of `.txt` receipt files (work in progress).
* `receipts_log/` - Directory where all generated `.txt` receipts will be stored (work in progress).

## Program Flow

* [ ] User is presented with the welcome/landing screen and main menu.
* [ ] User chooses to view all available products or sort/filter them (e.g., by price or category).
* [ ] User adds desired products to the shopping cart, with options to view, edit quantities, or remove items.
* [ ] User proceeds to checkout (only allowed if the cart is not empty).
* [ ] Payment options are presented: Cash, Credit Card, or Bank Transfer.
* [ ] Based on the selected payment method, applicable discounts and taxes are calculated and displayed.
* [ ] User completes the payment:
  * **Cash:** User enters the payment amount and the system calculates the change.
  * **Credit Card / Bank Transfer:** System simulates payment validation/confirmation.
* [ ] Inventory stock in `products.py` is updated to reflect the purchased items.
* [ ] A detailed `.txt` receipt is generated and saved inside the `receipts_log/` folder.
* [ ] User is asked if they want to start a new transaction or exit the program.

## Edge Cases & Validations to Handle

* **Invalid Inputs:** Handle non-numeric inputs or out-of-range menu options without crashing the program.
* **Stock Limits:** Prevent the user from adding more items to the cart than what is currently available in stock.
* **Empty Cart:** Block access to the checkout process if there are no items in the cart.
* **Insufficient Cash:** Ensure the cash amount entered by the user is greater than or equal to the final total.

## Receipt Format (`.txt`)

Each generated receipt will include:
* Store header and date/time of purchase.
* Itemized list of purchased products (name, quantity, unit price, and subtotal).
* Applied discounts and taxes.
* Selected payment method (plus cash tendered and change given, if applicable).
* Final total paid.