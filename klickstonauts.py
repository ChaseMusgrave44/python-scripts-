"""
Project Name: klickstonauts.py
Author: Chase Musgrave
Last date modified: 11/2/2025

The purpose of this program is to convert the number of kilometers input by the user to nautical miles.
I was give this into to work with to figure out the convertion:
A kilometer represents 1/10,000 of the distance between the North Pole and the equator.
# Which is .0001
There are 90 degrees, containing 60 minutes of arc each, between the North Pole and the equator.
# Which is 5400
A nautical mile is 1 minute of an arc.
# Which 1 * 5400 is 5400
So .0001 * 5400 is .54, so 1 kilometer is eq to .54 nautical miles, I double-checked on the internet and
this is correct once you round. HW6 question #9
"""
CONVERTION_RATE = .54

kilometer = int(input("Enter the number of kilometers you want converted to nautical miles now : "))

nautical_miles = kilometer * CONVERTION_RATE

print ("The number of nautical miles is: ", nautical_miles)
