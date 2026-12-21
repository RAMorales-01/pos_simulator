# Point of Sale Simulator (POS)

This project is a Python practice exercise based on the concepts learned in the book *Python Crash Course (3rd Edition)* (up to Chapter 8: Functions and Modules).

The objective is to simulate a Point of Sale interaction using only the terminal. The user will be able to browse and sort available products, manage a shopping cart, and complete a purchase using cash, credit card, or a bank transfer.

## Project Structure

* `main.py` - Main entry point and primary loop of the program (completed for now).
* `frontend.py` - Terminal user interface, menus, and formatted displays (work in process).
* `utils.py` - Functions handling user inputs, print information and message prompts (work in process).
* `pos_enums.py` - Contains all enum used as choices for the user across the program runtime (work in process) 
* `user_actions.py` - Functions handling user selected actions like filtering information (work in process).
* `operations.py` - Math calculations, taxes, change, and payment-based discounts (in standby).
* `products.py` - Simulated product inventory and stock management (completed for now).
* `shopping_cart.py` - Shopping cart logic to add, remove, or update selected items (completed for now).
* `receipts.py` - Handles the creation and formatting of `.txt` receipt files (in standby).
* `receipts_log/` - Directory where all generated `.txt` receipts will be stored (in standby).

## Receipt Format (`.txt`)

Each generated receipt will include:
* Store header and date/time of purchase.
* Itemized list of purchased products (name, quantity, unit price, and subtotal).
* Applied discounts and taxes.
* Selected payment method (plus cash tendered and change given, if applicable).
* Final total paid.