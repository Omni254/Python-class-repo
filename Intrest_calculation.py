investment = int(input("Enter your investment amount: "))

while investment <= 0 or investment >= 50000:
    print("Invalid investment amount. Please enter a value greater than 0 and less than 50,000.")
    investment = int(input("Enter your investment amount: "))

rate = int(input("Enter the interest rate: "))

while rate <= 0 or rate >= 15:
    print("Invalid rate. Please enter a value greater than 0 and less than 15.")
    rate = int(input("Enter the interest rate: "))

years = int(input("Enter the investment duration in years: "))

while years <= 0:
    print("Invalid duration. Please enter a value greater than 0.")
    years = int(input("Enter the investment duration in years: "))

months = years * 12
monthly_rate = rate / 12 / 100
total = 0

for month in range(1, months + 1):
    total = total + investment
    interest = round(total * monthly_rate, 2)
    total = total + interest

    if month % 12 == 0:
        year = month // 12
        print("Year", year, ":", total)

print("Years:", years)
print("Yearly interest rate:", rate, "%")
print("Monthly investment:", investment)
print("Total amount: $" + str(round(total, 2)))

print("Completed by, David Hidalgo")