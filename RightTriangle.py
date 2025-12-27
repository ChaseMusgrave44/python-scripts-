side1 = int(input("Enter the length of side 1 of your triangle: "))
side2 = int(input("Enter the length of side 2 of your triangle: "))
side3 = int(input("Enter the length of side 3 of your triangle: "))

# Check for a right triangle using the Pythagorean theorem
if (side1**2 + side2**2 == side3**2) or \
   (side1**2 + side3**2 == side2**2) or \
   (side2**2 + side3**2 == side1**2):
    print("This is a right triangle.")
else:
    print("This is not a right triangle.")