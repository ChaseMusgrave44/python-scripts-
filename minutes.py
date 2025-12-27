"""
Project Name: minutes.py
Author: Chase Musgrave
Last date modified: 11/2/2025

The purpose of this program is to calculate the number of minutes in a given set of year(s). HW6 question #7
"""

MINUTES = 525600

years = int(input("To find out how many minutes are in a certain amount of years enter years now : "))

totalMinutes = years * MINUTES

print ("The total minutes for year(s) you entered is: ", totalMinutes)