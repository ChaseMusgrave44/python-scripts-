numbers = []

print("Enter a series of numbers (press Enter without typing a number to finish):")

while True:
    try:
        user_input = input()

        if user_input == "":
            break
        else:
            number = float(user_input)
            numbers.append(number)
    except ValueError:
        print("Invalid input. Please enter a valid number or press Enter to finish.")

if not numbers:
    print("No numbers were entered.")
else:
    total_sum = sum(numbers)
    average = total_sum / len(numbers)

    rounded_sum = round(total_sum, 2)
    rounded_average = round(average, 2)

    print(f"\nSum of the numbers: {rounded_sum}")
    print(f"Average of the numbers: {rounded_average}")


