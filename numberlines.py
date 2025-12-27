def number_lines_in_file():
    while True:
        input_filename = input("Enter the input filename: ")
        output_filename = input("Enter the output filename: ")
        try:
            with open(input_filename, 'r') as infile, open(output_filename, 'w') as outfile:
                line_number = 1
                for line in infile:
                    outfile.write(f"{line_number:>4}> {line.strip()}\n")
                    line_number += 1
                print(f"Successfully copied lines from {input_filename} to {output_filename} with line numbers.")
                break  
        except FileNotFoundError:
            print(f"Error: The input file {input_filename} was not found.")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == '__main__':
    number_lines_in_file()