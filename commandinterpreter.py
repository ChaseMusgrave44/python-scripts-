def printMenu(menu_options): #Need some help here too with so many moving parts to try not to miss anything
    print("\nMenu:")
    for i, option in enumerate(menu_options, 1):
        print(f"  {i}. {option}")


def acceptCommand(menu_length):
    while True:
        try:
            command_str = input(f"Enter a number between 1 and {menu_length}: ").strip()
            command = int(command_str)
            if 1 <= command <= menu_length:
                return command
            else:
                print(f"Error: Input must be between 1 and {menu_length}.")
        except ValueError:
            print("Error: Invalid input. Please enter a number.")


def performCommand(command_number, menu_options):
    # Adjust for 0-based indexing (command_number is 1-based)
    selected_option = menu_options[command_number - 1]
    print(f"\nPerforming command: '{selected_option}'")


def run_command_interpreter(menu_options):
    if not menu_options or menu_options[-1] != "Quit":
        print("Error: The last item in the menu must be 'Quit'.")
        return

    print(f"--- Running interpreter for menu: {menu_options} ---")

    while True:
        printMenu(menu_options)
        command = acceptCommand(len(menu_options))
        performCommand(command, menu_options)

        # If the selected command is "Quit", exit the loop
        if menu_options[command - 1] == "Quit":
            print("Exiting program.")
            break

        print("-" * 30)

menu1 = ["Open", "Save", "Compile", "Run", "Quit"]
run_command_interpreter(menu1)

print("\n" + "=" * 40 + "\n")

menu2 = ["View Status", "Update Settings", "Logout", "Quit"]
run_command_interpreter(menu2)