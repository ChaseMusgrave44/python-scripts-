purchase_price = float(input("Enter the purchase price of the product: "))
down_payment_rate = .10
annual_interest_rate = .12
monthly_payment_rate = .05

down_payment = purchase_price * down_payment_rate
current_balance = purchase_price - down_payment
monthly_interest_rate = annual_interest_rate / 12
monthly_payment = purchase_price * monthly_payment_rate

print(f"\nInitial Balance (after 10% down payment): ${current_balance:.2f}")
print(f"Fixed Monthly Payment: ${monthly_payment:.2f}")

print("\ncredit_plan:")
print("--------------------------------------------------------------------------------------------------")
print("Month | Total Balance | Monthly Interest | Monthly Principal | Monthly Payment | Remaining Balance")
print("--------------------------------------------------------------------------------------------------")

month = 1
while current_balance > 0:
    interest_owed = current_balance * monthly_interest_rate
    # If the remaining balance + interest is less than the fixed monthly payment, adjust payment to clear the balance
    if current_balance + interest_owed < monthly_payment:
        monthly_payment = current_balance + interest_owed
        principal_owed = current_balance
        remaining_balance = 0
    else:
        principal_owed = monthly_payment - interest_owed
        remaining_balance = current_balance - principal_owed

    print(f"{month:<5} | ${current_balance:<12.2f} | ${interest_owed:<15.2f} | ${principal_owed:<16.2f} | ${monthly_payment:<14.2f} | ${remaining_balance:.2f}")

    current_balance = remaining_balance
    month += 1

print("--------------------------------------------------------------------------------------------------")
print(f"Loan paid off in {month - 1} months.")

