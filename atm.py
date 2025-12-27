"""
File: atm.py
This module defines the ATM class, which provides a window
for bank customers to perform deposits, withdrawals, and check
balances.
It includes security logic to disable the login button and notify
the user after three successive login failures.
"""
from breezypythongui import EasyFrame

# --- Placeholder/Mock Classes for Bank and Account ---
# These are included here to make the script runnable without a separate bank.py file.
# In a real application, you would remove this section and keep 'from bank import Bank, createBank'

class Account:
    """Represents a bank account."""
    def __init__(self, name, pin, balance):
        self._name = name
        self._pin = pin
        self._balance = balance

    def getBalance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            return "Amount must be > 0."
        self._balance += amount
        return None

    def withdraw(self, amount):
        if amount <= 0:
            return "Amount must be > 0."
        if amount > self._balance:
            return "Insufficient funds."
        self._balance -= amount
        return None

class Bank:
    """Represents a collection of accounts."""
    def __init__(self):
        # Initialize with one test account
        self._accounts = {"test": Account("Test", "1234", 1000.00)}

    def get(self, name, pin):
        """Returns the account if name and pin match, otherwise None."""
        account = self._accounts.get(name)
        if account and account._pin == pin:
            return account
        return None

def createBank(num_accounts):
    """Creates a Bank instance. Accepts num_accounts to resolve the TypeError."""
    return Bank()

# --- End of Placeholder/Mock Classes ---

class ATM(EasyFrame):
    """Represents an ATM window."""
    def __init__(self, bank):
        """Initialize the frame and establish the data model."""
        EasyFrame.__init__(self, title = "ATM")

        # Create refernces to the data model.
        self.bank = bank
        self.account = None

        # **NEW: Tracker for successive failed login attempts**
        self.failureCount = 0

        # Create and add the widgets to the window.
        self.nameLabel = self.addLabel(row = 0, column = 0,
                                       text = "Name")
        self.pinLabel = self.addLabel(row = 1, column = 0,
                                      text = "PIN")
        self.amountLabel = self.addLabel(row = 2, column = 0,
                                        text = "Amount")
        self.statusLabel = self.addLabel(row = 3, column = 0,
                                        text = "Status")

        self.nameField = self.addTextField(row = 0, column = 1,
                                          text = "")
        self.pinField = self.addTextField(row = 1, column = 1,
                                         text = "")
        self.amountField = self.addFloatField(row = 2, column = 1,
                                             value = 0.0)
        self.statusField = self.addTextField(row = 3, column = 1,
                                            text = "Welcome to the Bank!",
                                            state = "readonly")

        self.balanceButton = self.addButton(row = 0, column = 2,
                                            text = "Balance",
                                            command = self.getBalance,
                                            state = "disabled")
        self.depositButton = self.addButton(row = 1, column = 2,
                                            text = "Deposit",
                                            command = self.deposit,
                                            state = "disabled")
        self.withdrawButton = self.addButton(row = 2, column = 2,
                                             text = "Withdraw",
                                             command = self.withdraw,
                                             state = "disabled")
        self.loginButton = self.addButton(row = 3, column = 2,
                                         text = "Login",
                                         command = self.login)

    def login(self):
        """Attempts to login the customer. If successful,
        enables the buttons, including logout. Handles failure count."""
        name = self.nameField.getText()
        pin = self.pinField.getText()

        # Check if the login button is disabled (locked out)
        if self.loginButton["state"] == "disabled":
            self.statusField.setText("ATM locked. Police have been notified.")
            return

        self.account = self.bank.get(name, pin)

        if self.account:
            # Login successful: Reset failure count and enable features
            self.failureCount = 0
            self.statusField.setText("Hello, " + name + "!")
            self.balanceButton["state"] = "normal"
            self.depositButton["state"] = "normal"
            self.withdrawButton["state"] = "normal"
            self.loginButton["text"] = "Logout"
            self.loginButton["command"] = self.logout
        else:
            # Login failed: Increment failure count and check for lockout
            self.failureCount += 1
            self.statusField.setText(f"Name and pin not found! Failed attempts: {self.failureCount}")

            if self.failureCount >= 3:
                # REQUIRED: Display popup and disable login button
                self.messageBox(title = "SECURITY ALERT! 🚨",
                                message = "Three successive failures. The police will be called.")
                self.loginButton["state"] = "disabled"
                self.statusField.setText("ATM locked. Police have been notified.")
                # self.failureCount is kept at 3 or more until logout or app restart

    def logout(self):
        """Logs the cusomer out, clears the fields, disables the
        buttons, and enables login."""
        self.account = None
        self.nameField.setText("")
        self.pinField.setText("")
        self.amountField.setNumber(0.0)
        self.statusField.setText("Welcome to the Bank!")
        self.balanceButton["state"] = "disabled"
        self.depositButton["state"] = "disabled"
        self.withdrawButton["state"] = "disabled"
        self.loginButton["text"] = "Login"
        self.loginButton["command"] = self.login

        # NEW: Ensure login button is enabled upon logout if it was previously disabled
        if self.loginButton["state"] == "disabled":
            self.loginButton["state"] = "normal"

        # NEW: Reset failure count on logout
        self.failureCount = 0

    def getBalance(self):
        """Displays the current balance in the status field."""
        text = "Balance = $" + str(self.account.getBalance())
        self.statusField.setText(text)

    def deposit(self):
        """Attempts a deposit."""
        amount = self.amountField.getNumber()
        message = self.account.deposit(amount)
        if not message:
            self.statusField.setText("Deposit successful")
        else:
            self.statusField.setText(message)

    def withdraw(self):
        """Attempts a withdrawal."""
        amount = self.amountField.getNumber()
        message = self.account.withdraw(amount)
        if not message:
            self.statusField.setText("Withdrawal successful")
        else:
            self.statusField.setText(message)

def main(fileName = None):
    """Creates the bank with the optional file name,
    wraps the window around it, and opens the window."""
    if not fileName:
        # FIX: createBank(5) now works with the updated function signature above.
        bank = createBank(5)
    else:
        bank = Bank(fileName)

    atm = ATM(bank)
    atm.mainloop()

if __name__ == "__main__":
    main()