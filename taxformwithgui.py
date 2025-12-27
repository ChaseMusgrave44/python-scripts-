from breezypythongui import EasyFrame
import tkinter.font as tkFont

class TaxCalculator(EasyFrame):

    def __init__(self):
        EasyFrame.__init__(self, title="Tax Calculator")
        font = tkFont.Font(family="Arial", size=12)

        self.addLabel(text="Gross income", row=0, column=0, font=font, sticky="W")
        self.grossIncomeField = self.addFloatField(value=0.0, row=0, column=1)

        self.addLabel(text="Dependents", row=1, column=0, font=font, sticky="W")
        self.dependentsField = self.addIntegerField(value=0, row=1, column=1)

        self.addButton(text="Compute", row=2, column=0, columnspan=2, command=self.calculateTax)

        self.addLabel(text="Total tax", row=3, column=0, font=font, sticky="W")
        self.taxOwedField = self.addFloatField(value=0.0, row=3, column=1, precision=2, state="readonly")

    def calculateTax(self):
        try:
            gross_income = self.grossIncomeField.getNumber()
            dependents = self.dependentsField.getNumber()

            standard_deduction = 9000
            dependent_deduction_per_dependent = 2000

            taxable_income = gross_income - standard_deduction - (dependents * dependent_deduction_per_dependent)

            if taxable_income < 0:
                taxable_income = 0

            tax_rate = 0.15
            tax_owed = taxable_income * tax_rate

            self.taxOwedField.setNumber(tax_owed)

        except ValueError:
            self.messageBox(title="Input Error", message="Please enter valid numbers for gross income and dependents.")

def main():
    TaxCalculator().mainloop()

if __name__ == "__main__":
    main()