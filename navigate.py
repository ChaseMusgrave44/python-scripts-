def navigate_file_lines():

    filename = input("Enter the filename: ")

    try:
        with open(filename, 'r') as file:
            lines = file.readlines()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return

    while True:
        num_lines = len(lines)
        print(f"\nNumber of lines in the file: {num_lines}")

        try:
            line_number_input = input("Enter a line number (1 to "
                                      f"{num_lines}, 0 to quit): ")
            line_number = int(line_number_input)
        except ValueError:
            print("Invalid input. Please enter an integer.")
            continue

        if line_number == 0:
            print("Exiting program.")
            break
        elif 1 <= line_number <= num_lines:
            print(f"{line_number}: {lines[line_number - 1].strip()}")
        else:
            print(f"Invalid line number. Please enter a number between 1 and {num_lines}, or 0 to quit.")

if __name__ == "__main__":
    navigate_file_lines()