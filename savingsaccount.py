"""
File: savingsaccount.py
This module defines the SavingsAccount class.
Note: Assumes the necessary imports and a base Account class 
structure are defined elsewhere or implicitly handled.
"""


class SavingsAccount:
    """Represents a savings account with a name, pin, and balance."""

    # Assuming a constructor similar to:
    def __init__(self, name, pin, balance):
        self._name = name
        self._pin = pin
        self._balance = balance
        # Assuming an interest rate constant is available (e.g., RATE = 0.01)

    # Assuming existing methods like:
    def getName(self):
        return self._name

    def getPin(self):
        return self._pin

    def getBalance(self):
        return self._balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            return True
        return False

    def withdraw(self, amount):
        if amount > 0 and self._balance >= amount:
            self._balance -= amount
            return True
        return False

    def computeInterest(self):
        # Example computation logic
        # interest = self._balance * RATE
        # self._balance += interest
        # return interest
        pass  # placeholder

    def __str__(self):
        """Returns the string representation of the account."""
        return "Name: " + self.getName() + \
            "\nPin: " + self.getPin() + \
            "\nBalance: $" + str(self.getBalance())

    # --- New Methods for Sorting ---

    def __lt__(self, other):
        """
        Defines the 'less than' operator (<) for sorting.
        Compares two SavingsAccount objects based on their names.
        """
        return self.getName() < other.getName()

    def __eq__(self, other):
        """
        Defines the 'equal to' operator (==) for sorting robustness.
        Checks if two SavingsAccount objects have the same name.
        """
        if self is other: return True
        if type(self) != type(other): return False
        return self.getName() == other.getName()

# ... rest of the file ...