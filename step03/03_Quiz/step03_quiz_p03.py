# Name: Grant Tanski
# Date: 2026-12-01
# Program: Roller Coaster
# Description: Ask rider's height (in.) and age. They can ride if 48" tall and >= 10 years old. If neither condition is met, they cannot ride.

# Input:

height = int(input("Height in inches: "))
age = int(input("Age: "))

# Processing / Output:

if height >= 48 and age >= 10:
    print("You can ride!")
else:
    print("Sorry, you cannot ride.")