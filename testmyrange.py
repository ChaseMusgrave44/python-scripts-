def myRange(arg1, arg2=None, arg3=None):
    #I had the basics of Python’s standard range function but
    # I definetly need help to make it all work

    if arg2 is None and arg3 is None:
        start = 0
        stop = arg1
        step = 1
    elif arg3 is None:
        start = arg1
        stop = arg2
        step = 1
    else:
        start = arg1
        stop = arg2
        step = arg3

    if not all(isinstance(i, int) for i in [start, stop, step]):
        raise TypeError("myRange arguments must be integers")
    if step == 0:
        raise ValueError("myRange() step must not be zero")

    result_list = []
    current_value = start

    if step > 0:
        while current_value < stop:
            result_list.append(current_value)
            current_value += step
    else:
        while current_value > stop:
            result_list.append(current_value)
            current_value += step # step is already negative, so this subtracts

    return result_list


print("--- Testing myRange function ---")

print(f"myRange(7): {myRange(7)}")

print(f"myRange(3, 13): {myRange(3, 13)}")

print(f"myRange(0, 10, 2): {myRange(0, 10, 2)}")
