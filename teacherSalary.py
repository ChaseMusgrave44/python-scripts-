startingSalary = float(input("Enter the teachers starting salary: "))
percentIncrease = float(input("Enter the percentage increase per year: "))
years = int(input("Enter the number of years: "))

annual_increase_factor = 1 + (percentIncrease / 100)

data = []
current_salary = startingSalary

for year_num in range(1, years + 1):
    data.append([year_num, round(current_salary, 2)])
    current_salary *= annual_increase_factor

print("\nSalary Schedule:")
print("----------------")
print("Years | Salary")
print("----------------")
for row in data:
    print(f"{row[0]:<4} | ${row[1]:.2f}")
print("----------------")
