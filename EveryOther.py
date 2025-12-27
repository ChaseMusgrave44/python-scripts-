def display_every_other_character():
    """
    Prompts the user for a text file and displays every other character.
    """
    while True:
        file_name = input("Enter the name of the text file: ")
        try:
            with open(file_name, 'r') as file:
                content = file.read()
                if not content:
                    print("The file is empty.")
                    return

                # Iterate through the content and print every other character
                result = ""
                for i in range(0, len(content), 2):
                    result += content[i]
                print("Every other character from the file:")
                print(result)
            return  # Exit the loop if file is successfully processed
        except FileNotFoundError:
            print(f"Error: The file '{file_name}' was not found. Please try again.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    display_every_other_character()