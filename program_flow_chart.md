#POS Simulator - Program Flow & Architecture

##Architecture Overview

ASCII
main.py (Main loop & entry point)
  └── frontend.py (Menus, navigation & view state)
        ├── utils.py (Terminal clearing & input validation)
        └── user_actions.py (Business logic, sorting & product tables)
              └── products.py (Nested product dictionary - Single source of truth)


##Current Status / Next Steps

• Generic menu engine (ask_menu_option)
• Sort by Type (user_actions.py + frontend.py)
• Complete Sort by Price & Sort by Stock
• Implement Main_Menu_Options.LOOK (filter by category)
• Implement Submenu_Options.ADD (shopping cart logic)

1. main.py

Imports: os, utils, frontend as front

main()

1. Calls front.welcome_display().
2. Enters while True loop:
	• Initializes user_action = front.store_front() (returns a Main_Menu_Options enum).
	• If user_action == Main_Menu_Options.EXIT: break -> clears display, prints goodbye message, and ends program.
	• Else (ALL or LOOK): calls front.main_menu_selections(user_action).

2. frontend.py

Imports: time, StrEnum (from enum), utils, user_actions as action

Core Menu Engine: ask_menu_option(menu_enum: type[StrEnum], header_func=None) -> StrEnum

1. Converts menu_enum into a list stored in options.
2. Enters while True loop:
	• Clears terminal via utils.clear_display().
	• If header_func is provided, executes header_func() (prints either the store banner or the current product table).
	• Loops through options with enumerate(options, start=1) to print numbered choices.
	• Prompts user_input = input("\nSelect option: ").
	• Validates via utils.validate_menu_choice(user_input, menu_enum):
		• Valid: Calculates selected_index = int(user_input.strip()) - 1 and returns options[selected_index].
		• Invalid: Displays an error prompt and repeats the loop.

Navigation & Routing

• store_front() -> Main_Menu_Options: Calls ask_menu_option(Main_Menu_Options, header_func=print_store_banner) and returns the selected option to main.py.
• main_menu_selections(user_action: Main_Menu_Options):
	• If Main_Menu_Options.ALL: calls display_store_submenu(action.display_products).
	• Else (Main_Menu_Options.LOOK): [WIP - Currently under testing].

Submenus

• display_store_submenu(current_view_func):
	• Enters while True loop and gets selected_option = ask_menu_option(Submenu_Options, header_func=current_view_func).
	• Submenu_Options.BACK: calls back_to() and break (returns to main menu).
	• Submenu_Options.ADD: [WIP - Currently under work].
	• Submenu_Options.SORT: calls display_sort_menu(current_view_func).
• display_sort_menu(current_view_func):
	• Enters while True loop and gets selected_action = ask_menu_option(action.Sorting_Actions, header_func=current_view_func).
	• Sorting_Actions.BACK: calls back_to() and break (returns to store submenu).
	• Else (any sorting criterion):
		1. Calls sorted_list = action.sort_by(selected_action).
		2. Updates the view state: current_view_func = lambda: action.display_products(sorted_list) so the next loop iteration renders the sorted table.

3. user_actions.py

Imports: StrEnum (from enum), products as inv
[WIP - To be documented once Price and Stock sorting functions are completed]