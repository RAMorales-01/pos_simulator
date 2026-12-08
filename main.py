import os
import frontend as front

def clear_display():
    """Clears terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    """Begins the simulation for the POS"""
    front.welcome_display()
    
    while True:
        user_action = front.store_front()

        if user_action == front.Front_Options.EXIT:
            break
        else:
            front.store_initial_selections(user_action)
    
    clear_display()
    print("=" * 50)
    print("******************LEAVING STORE******************")
    print("=" * 50)
    print("\nThank you for buying with us! Have a nice day :)\n")

if __name__ == "__main__":
    main()
