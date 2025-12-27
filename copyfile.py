def copy_file_contents():
    file_name_1 = input("Enter the name of the 1st file that will be input into the next file: ") # Added double quotes
    file_name_2 = input("Enter the name of the 2nd file that the first file will be copied into: ") # Added double quotes
    try:
        with open(file_name_1, 'r') as infile: # Added single quotes around 'r'
            content = infile.read()
        with open(file_name_2, 'w') as outfile: # Added single quotes around 'w'
            outfile.write(content)
        print(f"Contents of {file_name_1} successfully copied to {file_name_2}.") # Added double quotes
    except FileNotFoundError:
        print("Error: One of the files was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    copy_file_contents()