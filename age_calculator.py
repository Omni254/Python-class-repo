first_name = input("What is your first name? ")
last_name = input("What is your last name? ")

current_year = int(input("Enter current year: "))
birth_year = int(input("Enter birth year: "))

age = current_year - birth_year

print("Hello, " + first_name + " " + last_name + "!\nYou are " + str(age) + " years old this year.")

age += 1

print(f"Next year, in {current_year + 1}, you will be {age} years old.")

print("Completed by, David Hidalgo")



