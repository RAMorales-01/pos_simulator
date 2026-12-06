import os
from enum import StrEnum
from enum import Enum

#This enum contains the (for now) only valid options for the sorting action.
class Sort_Type(StrEnum):
    TYPE = "1"
    PRICE = "2"
    STOCK = "3"

def clear_display():
    """Clears terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def user_input_validation(user_input: str, enum_menu: type[Enum]) -> bool:
    """Validates if user input is a 1 digit position of the enum with the valid options"""
    if not user_input.strip().isdigit():
        return False

    index = int(user_input.strip())

    if index < 1 or index > len(enum_menu):
        return False
    else:
        return True

def sort_by():
    """Let user select the sort type(type, price or stock)"""
    while True:
        print("Select the type of sorting for the available products")
        print(f"\n{Sort_Type.TYPE}- Product Type | {Sort_Type.PRICE}- Product Price(lowest to highest) | {Sort_Type.STOCK}- Product Stock")
        choice = input("Sort option: ")

        try:
            return Sort_Type(choice)
        except ValueError:
            print("\n[!] Selected choice not valid.")
            input("Press ENTER to try go back and try again.")
            clear_display()
