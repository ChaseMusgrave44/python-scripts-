from breezypythongui import EasyFrame
import tkinter.font as tkFont
#Needed help with this one too but I finally got it.
class LoanModel:

    def get_schedule(self, purchase_price, annual_rate):

        down_payment = purchase_price * 0.10

        principal_owed = purchase_price - down_payment

        monthly_payment = purchase_price * 0.05

        monthly_rate = annual_rate / 12.0

        output = []
        month = 0
        current_balance = principal_owed

        header = ("Month  |   Balance Owed | Interest Owed | Principal Owed | Payment | Balance Remaining\n"
                  "-----------------------------------------------------------------------------------\n")
        output.append(header)

        while current_balance > 0:
            month += 1

            interest_owed = current_balance * monthly_rate

            principal_paid = monthly_payment - interest_owed

            if principal_paid >= current_balance:
                principal_paid = current_balance
                final_payment = interest_owed + principal_paid
                new_balance = 0.0
            else:
                final_payment = monthly_payment
                new_balance = current_balance - principal_paid

            row = (f"{month:<5d} | {current_balance:>12.2f} | {interest_owed:>12.2f} | "
                   f"{principal_paid:>13.2f} | {final_payment:>7.2f} | {new_balance:>16.2f}")
            output.append(row)

            current_balance = new_balance

        return "\n".join(output)


class LoanView(EasyFrame):

    def __init__(self):
        EasyFrame.__init__(self, title="TidBit Loan Calculator")

        font = tkFont.Font(family="Courier", size=10)

        self.model = LoanModel()

        self.addLabel(text="Annual Rate (e.g., 0.12)", row=0, column=0, sticky="E")
        self.annualRateField = self.addFloatField(value=0.0, row=0, column=1)
        self.addLabel(text="Purchase Price ($)", row=1, column=0, sticky="E")
        self.purchasePriceField = self.addFloatField(value=0.0, row=1, column=1)
        self.addButton(text="Compute Schedule", row=2, column=0, columnspan=2, command=self.compute_schedule)
        self.addLabel(text="Loan Payment Schedule:", row=3, column=0, columnspan=2, sticky="W")
        self.scheduleArea = self.addTextArea(text="", row=4, column=0, columnspan=2,
                                             width=80, height=15)

        self.scheduleArea.config(font=font)

        self.scheduleArea.config(state="disabled")

    def compute_schedule(self):

        try:
            purchase_price = self.purchasePriceField.getNumber()
            annual_rate = self.annualRateField.getNumber()

            if purchase_price <= 0 or annual_rate <= 0:
                self.messageBox(title="Input Error", message="Purchase price and rate must be positive.")
                return

            schedule_output = self.model.get_schedule(purchase_price, annual_rate)

            self.scheduleArea.config(state="normal")
            self.scheduleArea.setText(schedule_output)
            self.scheduleArea.config(state="disabled")

        except ValueError:
            self.messageBox(title="Input Error", message="Please enter valid numbers.")


def main():
    LoanView().mainloop()

if __name__ == "__main__":
    main()