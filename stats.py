def mean(numbers):

    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def median(numbers):

    if not numbers:
        return 0

    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    mid = n // 2

    if n % 2 == 0:
        return (sorted_numbers[mid - 1] + sorted_numbers[mid]) / 2
    else:
        return sorted_numbers[mid]


def mode(numbers):

    if not numbers:
        return 0

    counts = {}
    for number in numbers:
        counts[number] = counts.get(number, 0) + 1

    if not counts:
        return 0

    max_count = max(counts.values())
    modes = [key for key, value in counts.items() if value == max_count]

    if len(modes) == 1:
        return modes[0]
    else:
        return sorted(modes)

def main():
    """
        The homework didn't say to prompt the user for a list, so I put in several to
        test the functions. 
    """
    test_list1 = [44, 51, 27, 1, 4, 10, 1]
    test_list2 = [1, 2, 3, 4, 5, 6]
    empty_list = []
    test_list3 = [5, 5, 5, 2, 2, 4, 4]

    print(f"--- Testing with list: {test_list1} ---")
    print(f"Mean: {mean(test_list1)}")
    print(f"Median: {median(test_list1)}")
    print(f"Mode: {mode(test_list1)}")

    print(f"\n--- Testing with list: {test_list2} (even length) ---")
    print(f"Mean: {mean(test_list2)}")
    print(f"Median: {median(test_list2)}")
    print(f"Mode: {mode(test_list2)}")

    print(f"\n--- Testing with empty list: {empty_list} ---")
    print(f"Mean: {mean(empty_list)}")
    print(f"Median: {median(empty_list)}")
    print(f"Mode: {mode(empty_list)}")

    print(f"\n--- Testing with list: {test_list3} (multiple modes) ---")
    print(f"Mean: {mean(test_list3)}")
    print(f"Median: {median(test_list3)}")
    print(f"Mode: {mode(test_list3)}")


if __name__ == "__main__":
    main()
