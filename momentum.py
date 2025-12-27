"""
Project Name: momentum.py
Author: Chase Musgrave
Last date modified: 11/1/2025

The purpose of this program is to calculate the momentum of an object by multiplying
an objects mass by its velocity. HW6 question #5
"""

mass = int(input("Enter the mass of the object in kilograms: "))
velocity = int(input("Enter the velocity of the object in meters per second: "))

momentum = mass * velocity

print ("The momentum is: ", momentum, "kg.m/s")