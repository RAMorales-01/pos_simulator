import os
from enum import Enum

def clear_display():
    """Clears terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def validate_menu_choice(user_input: str, enum_menu: type[Enum]) -> bool:
    """Validates user input to be 1-based index for the given Enum"""
    clean_input = user_input.strip()
    if not clean_input.isdigit():
        return False

    index = int(clean_input)

    if index < 1 or index > len(enum_menu):
        return False
    else:
        return True

    