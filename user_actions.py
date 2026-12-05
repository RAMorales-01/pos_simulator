import os
from enum import StrEnum
import products as inv
import operations as op

class Sort_Type(StrEnum):
    TYPE = "1"
    PRICE = "2"
    STOCK = "3"

def clear_display():
    """Clears terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')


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
