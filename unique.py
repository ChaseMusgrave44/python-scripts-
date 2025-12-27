filename = input("Enter the name of the file: ")

try:
    with open(filename, 'r') as input_file:
        content = input_file.read()

    # Remove punctuation marks
    content = content.replace(",", " ")
    content = content.replace(".", " ")
    content = content.replace("!", " ")
    content = content.replace("?", " ")

    # Create list of words
    content = content.split()
    content.sort()

    words = []
    for word in content:
        word = word.lower()
        if word not in words and len(word) > 0:
            words.append(word)

    print("The list of words: ")
    for word in words:
        print(word)

except FileNotFoundError:
    print(f"Error: The file '{filename}' was not found. Please check the filename and try again.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")