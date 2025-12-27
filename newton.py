def estimate_square_root(number, iterations=10):
    if number < 0:
        raise ValueError("Cannot compute the square root of a negative number.")
    if number == 0:
        return 0.0

    estimate = number

    for _ in range(iterations):
        estimate = (estimate + number / estimate) / 2

    return estimate

def main():
    print("Enter a number to estimate its square root, or press Enter/Return to exit.")

    while True:
        user_input = input("Enter a number: ")

        if not user_input:
            print("Exiting program.")
            break

        try:
            num = float(user_input)

            result = estimate_square_root(num)

            print(f"The estimated square root of {num} is: {result:.10f}")

        except ValueError as e:
            print(f"Error: {e}. Please enter a valid non-negative number.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()