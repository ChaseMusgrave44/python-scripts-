from breezypythongui import EasyFrame
import tkinter as tk
import tkinter.font as tkFont
#this one was a bear, after I got it started Gemini and I went back and forth for several hours
#making changes until it finally worked. I defintley had help.

class TaxCalculator(EasyFrame):

    def __init__(self):
        EasyFrame.__init__(self, title="Tax Calculator")
        font = tkFont.Font(family="Arial", size=12)

        self.addLabel(text="Gross income", row=0, column=0, font=font, sticky="W")
        self.grossIncomeField = self.addFloatField(value=0.0, row=0, column=1)

        self.addLabel(text="Dependents", row=1, column=0, font=font, sticky="W")
        self.dependentsField = self.addIntegerField(value=0, row=1, column=1)

        self.addLabel(text="Filing Status", row=0, column=2, font=font, sticky="W")

        self.filingStatus = tk.StringVar(value="Single")

        options = [
            ("Single (20%)", "Single", 1),
            ("Married (15%)", "Married", 2),
            ("Divorced (10%)", "Divorced", 3)
        ]

        for (text, value, row_index) in options:
            rb = tk.Radiobutton(
                self,
                text=text,
                variable=self.filingStatus,
                value=value,
                anchor=tk.W
            )
            rb.grid(row=row_index, column=2, sticky=tk.W)

        self.addButton(text="Compute", row=4, column=0, columnspan=2, command=self.calculateTax)

        self.addLabel(text="Total tax", row=5, column=0, font=font, sticky="W")
        self.taxOwedField = self.addFloatField(value=0.0, row=5, column=1, precision=2, state="readonly")

    def calculateTax(self):
        try:
            gross_income = self.grossIncomeField.getNumber()
            dependents = self.dependentsField.getNumber()

            status = self.filingStatus.get()

            if status == "Single":
                tax_rate = 0.20  # 20%
            elif status == "Married":
                tax_rate = 0.15  # 15%
            elif status == "Divorced":
                tax_rate = 0.10  # 10%
            else:
                tax_rate = 0.20

            standard_deduction = 9000
            dependent_deduction_per_dependent = 2000

            taxable_income = gross_income - standard_deduction - (dependents * dependent_deduction_per_dependent)

            if taxable_income < 0:
                taxable_income = 0

            tax_owed = taxable_income * tax_rate

            self.taxOwedField.setNumber(tax_owed)

        except ValueError:
            self.messageBox(title="Input Error", message="Please enter valid numbers for gross income and dependents.")


def main():
    TaxCalculator().mainloop()


if __name__ == "__main__":
    main()