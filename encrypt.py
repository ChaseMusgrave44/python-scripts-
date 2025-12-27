code = input("Enter the text to be encrypted: ")
distance = int(input("Enter the distance value for the cypher: "))
plainText = ""

for ch in code:
    if 'a' <= ch <= 'z':  # Only process lowercase letters
        orderval = ord(ch)
        cipherValue = orderval - distance

        if cipherValue < ord('a'):
            cipherValue = ord('z') - (ord('a') - cipherValue - 1)
        plainText += chr(cipherValue)
    else:
        plainText += ch  # Keep other characters unchanged

print(plainText)
