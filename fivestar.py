"""
Project Name:
Author: Chase Musgrave
Last date modified: 11/1/2025

The purpose of this program is to calculate the total amount to charge for video rental at
Five Star Retro Video. New videos are $3.00 and oldies are $2.00. HW6 question #3
"""

NEW_VIDEO = 3.00
OLDIES = 2.00

newRentals = int(input("How many new rentals: "))
oldRentals = int(input("How many old rentals: "))

totalCost = newRentals * NEW_VIDEO + oldRentals * OLDIES

print("Your total cost is $" + str(totalCost))