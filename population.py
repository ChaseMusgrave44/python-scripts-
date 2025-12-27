numOrganisms = int(input("Enter the number of organisms: "))
rateGrowth = int(input("Enter the rate of growth: "))
hours = int(input("Enter how many hours it takes to achieve this growth rate: "))
growHours = int(input("Enter how many hours you allow your organism to grow: "))
growthPerHour = rateGrowth / hours
prediction = growthPerHour * growHours * numOrganisms
print("The prediction for your total population is", prediction, "based on", growHours, "hours of growth.")