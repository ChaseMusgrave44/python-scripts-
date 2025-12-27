def inputInt(prompt):

    while True:
        user_input = input(prompt)
        try:
            return int(user_input)
        except ValueError:
            print("Error: the input must consist only of digits.")

def inputFloat(prompt):

    while True:
        user_input = input(prompt)
        if user_input.count('.') > 1:
            print("Error: the input cannot have more than one '.'")
        elif not user_input.replace('.', '', 1).isdigit():
            print("Error: the input must consist only of digits")
        else:
            try:
                return float(user_input)
            except ValueError:
                print("Error: invalid floating-point number format.")

if __name__ == "__main__":
    # Test inputInt
    print("--- Testing inputInt ---")
    age = inputInt("Please enter your age (integer): ")
    print(f"You entered: {age}")

    print("\n--- Testing inputFloat ---")
    price = inputFloat("Please enter an integer or a float: ")
    print(price)

    price = inputFloat("Please enter an integer or a float: ")
    print(price)

    price = inputFloat("Please enter an integer or a float: ")
    print(price)

    price = inputFloat("Please enter an integer or a float: ")
    print(price)