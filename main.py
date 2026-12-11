import os
import utils
import frontend as front

def main():
    """Begins the simulation for the POS"""
    front.welcome_display()
    
    while True:
        user_action = front.store_front()

        if user_action == front.Main_Menu_Options.EXIT:
            break
        else:
            front.main_menu_selections(user_action)
    
    utils.clear_display()
    print("=" * 50)
    print("******************LEAVING STORE******************")
    print("=" * 50)
    print("\nThank you for buying with us! Have a nice day :)\n")

if __name__ == "__main__":
    main()
