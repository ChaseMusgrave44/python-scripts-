def compare_files():

    file1_name = input("Enter the name of the first text file: ")
    file2_name = input("Enter the name of the second text file: ")

    try:
        with open(file1_name, 'r') as f1, open(file2_name, 'r') as f2:
            while True:
                line1 = f1.readline()
                line2 = f2.readline()

                if not line1 and not line2:
                    print("Yes")
                    return

                if not line1 or not line2:
                    print("No")
                    # Print the remaining line from the longer file
                    if line1:
                        print(f"File 1: {line1.strip()}")
                    else:
                        print(f"File 2: {line2.strip()}")
                    return

                if line1 != line2:
                    print("No")
                    print(f"File 1: {line1.strip()}")
                    print(f"File 2: {line2.strip()}")
                    return

    except FileNotFoundError:
        print("Error: One or both files not found. Please check the file names.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    compare_files()