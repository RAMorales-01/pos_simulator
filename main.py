import utils
import frontend as user_interaction

def main():
    """
    Begins the simulation for the POS.
    """
    user_interaction.welcome_display()
    user_interaction.store_front()
    
    utils.clear_display()
    print("=" * 50)
    print("******************LEAVING STORE******************")
    print("=" * 50)
    print("\nThank you for buying with us! Have a nice day :)\n")

if __name__ == "__main__":
    main()
