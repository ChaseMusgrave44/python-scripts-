"""
Project Name: taxform.py
Author: Chase Musgrave
Last date modified: 11/1/2025

The purpose of this program is to add a round function to an already created program from
the book that is a tax calculator. HW6 question #1
"""

TAX_RATE = 0.20
STANDARD_DEDUCTION = 10000.0
DEPENDENT_DEDUCTION = 3000.0

grossIncome = float(input("Enter the gross income: "))
numDependents = int(input("Enter the number of dependents: "))

taxableIncome = grossIncome - STANDARD_DEDUCTION - DEPENDENT_DEDUCTION * numDependents
incomeTax = taxableIncome * TAX_RATE
roundIncomeTax = round(incomeTax, 2) # Here is where I added the round function

print("The income tax is $" + str(incomeTax))
