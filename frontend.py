import time
import pos_enums as selection
import utils
import user_actions as action

"""
This module contains all functions that display to the user information, menus for interaction 
and messages or prompts for the user to interact.
"""

def store_banner():
    """
    Prints the store banner over the main menu.
    """
    print("=" * 55)
    print("******************** ONLINE STORE ********************")
    print("=" * 55)

def welcome_display():
    """
    Only displays a welcome message at the begining of the program.
    """
    utils.clear_display()
    print("Welcome to our online store! Now loading", end="", flush=True)

    for _ in range(3):
        time.sleep(1)
        print(".", end="", flush=True)
    
    time.sleep(1)
    utils.clear_display()

def back_display():
    """
    Display to the user a small message for going back to previous window and simulates a small loading time.
    """
    print("\nPlease wait a moment, loading", end="", flush=True)
    
    for _ in range(3):
        time.sleep(1)
        print(".", end="", flush=True)

def store_front():
    """
    Displays initial window(store banner) after the welcome message.
    """
    while True:
        utils.clear_display()

        opening_menu_option = utils.render_current_view(selection.Store_Banner_Menu, store_banner)

        if opening_menu_option == selection.Store_Banner_Menu.EXIT:
            break
        elif opening_menu_option == selection.Store_Banner_Menu.ENTER:
            main_store_menu()
        else:
            utils.not_valid_prompt_message("\n[!][INVALID] What you selected is not among the presented options.")
    
    back_display()

def main_store_menu():
    """
    Displays store main menu after user selects 'enter store' option in store front.
    """
    while True:
        utils.clear_display()

        main_menu_options = utils.render_current_view(selection.Store_Main_Menu, utils.print_product_table)

        if main_menu_options == selection.Store_Main_Menu.BACK:
            break
        elif main_menu_options == selection.Store_Main_Menu.ADD:
            utils.ask_add_product_shopping_cart()
        elif main_menu_options == selection.Store_Main_Menu.FILTER:
            filter_submenu()
        elif main_menu_options == selection.Store_Main_Menu.DISPLAY:
            action.display_shopping_cart_contents() 
        elif main_menu_options == selection.Store_Main_Menu.ORDER:
            #For testing, remove after.
            print("\nUser choosed proceed with payment")
            input("Press ENTER to keep testing")
        else:
            utils.not_valid_prompt_message("\n[!][INVALID] What you selected is not among the presented options.")

    back_display()

def filter_submenu():
    """
    Displays filter/sort submenu for the store products table.
    """
    while True:
        utils.clear_display()

        filter_menu_options = utils.render_current_view(selection.Filter_Submenu, filter_banners)

        if filter_menu_options == selection.Filter_Submenu.BACK:
            break
        elif filter_menu_options == selection.Filter_Submenu.TYPE:
            valid_category = utils.ask_type_filter()
            
            if valid_category[0] == True:
                display_filtered_action(action.sort_by_type(valid_category[1]))
            else:
                print(valid_category[1])

        elif filter_menu_options == selection.Filter_Submenu.PRICE:
            valid_price_range = utils.ask_product_price_range()

            if valid_price_range[0] == True:
                display_filtered_action(action.sort_by_price(valid_price_range[1]))
            else:
                print(valid_price_range[1])
                
        elif filter_menu_options == selection.Filter_Submenu.STOCK:
            #For testing, remove after.
            print("\nUser choosed filter by stock")
            input("Press ENTER to keep testing")
        else:
            utils.not_valid_prompt_message("\n[!][INVALID] What you selected is not among the presented options.")
    
    back_display()

def filter_banners():
    """
    Displays to the user all banners and information for filtering the products
    """
    utils.print_product_types(utils.get_product_types())
    utils.print_price_message()
    utils.print_stock_message()

def display_filtered_action(filtered_products_table):
    """
    Displays to the user the filtered product table by choosen category(drink, candy, canned food and so on).
    """
    while True:
        utils.clear_display()

        user_action = utils.render_current_view(selection.Inside_Filtering_option, utils.print_product_table(filtered_products_table))

        if user_action == selection.Inside_Filtering_option.FILTERS:
            break
        elif user_action == selection.Inside_Filtering_option.ADD:
            utils.ask_add_product_shopping_cart()
        elif user_action == selection.Inside_Filtering_option.DISPLAY:
            action.display_shopping_cart_contents()
        else:
            utils.not_valid_prompt_message("\n[!][INVALID] What you selected is not among the presented options.")

    back_display()
            
    


        
            