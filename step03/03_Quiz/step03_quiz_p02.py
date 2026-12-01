# Name: Grant Tanski
# Date: 2026-12-01
# Program: Ticket Price
# Description: Asks for the person's age. Bonuses given for being under or over the adult age range.

# Input:

age = int(input("Age: "))

# Processing:

if age < 12:
    price = 5
elif age >= 65:
    price = 6
else:
    price = 10

# Output:

print(f"Ticket price: ${price}")