from enum import StrEnum

"""
This module contains all the enums the program will use during its runtime
as selectable options for the user to move acorss the different windows.
"""
#This enum contains the initial options for the user
class Store_Banner_Menu(StrEnum):
    ENTER = "Access store"
    EXIT = "Leave store"

class Store_Main_Menu(StrEnum):
    ADD = "Add products to shopping cart"
    FILTER = "Sort/Filter store products"
    ORDER = "Proceed to payment"
    BACK = "Back to store front"

class Filter_Submenu(StrEnum):
    TYPE = "Filter by category"
    PRICE = "Filter by price"
    STOCK = "Filter by stock"
    BACK = "Back to main menu"

class Inside_Filtering_option(StrEnum):
    ADD = "Add products to shopping cart"
    FILTERS = "Back to filtering options"