def isSorted(lyst): #the wording of this one was a little confusing to me so I hope I did this one right
    if len(lyst) <= 1:
        return True  # Empty or single-element lists are considered sorted

    for i in range(len(lyst) - 1):
        if lyst[i] > lyst[i + 1]:
            return False  # Found an unsorted pair, so the list is not sorted
    return True  # If the loop completes, no unsorted pairs were found


def main(): #I built in a couple of list to see it in action
    test_lists = [
        [],  # Empty list
        [1],  # Single-element list
        [1, 2, 3, 4, 5],  # Sorted list
        [1, 3, 2, 4, 5],  # Unsorted list
        [5, 4, 3, 2, 1],  # Descending list 
        [1, 1, 2, 3, 3]  # List with duplicates, still sorted
    ]

    for lyst in test_lists:
        print(f"Is {lyst} sorted? {isSorted(lyst)}")


if __name__ == "__main__":
    main()