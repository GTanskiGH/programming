# Name: Grant Tanski
# Date: 2026-11-23
# Program: Movie Ticket Price
# Description: A program that figures out the price of one movie ticket

# Constants

CHILD_PRICE = 7.00
ADULT_PRICE = 11.00
SENIOR_PRICE = 8.00
TUESDAY_DISCOUNT = 3.00
THREE_D_CHARGE = 2.50

# Input
name = input("Name: ")
age = int(input("Age: "))
weekday = input("Day of the week: ")
three_d = input("3D movie? (y/n): ")

# Processing

if age < 0 or age > 120:
    print("Error: age must be 0 to 120.")
    raise SystemExit
else:
    print(f"--- Ticket for {name} ---")
    if age < 13:
        tix_type = "Child"
        base_price = CHILD_PRICE
        total = CHILD_PRICE
    elif age >= 65:
        tix_type = "Senior"
        base_price = SENIOR_PRICE
        total = SENIOR_PRICE
    else:
        tix_type = "Adult"
        base_price = ADULT_PRICE
        total = ADULT_PRICE

print(f"Ticket type:   {tix_type}")
print(f"Base price:    ${base_price:.2f}")
        
if weekday.lower() == "tuesday":
    tue_discount = TUESDAY_DISCOUNT
    total = total - TUESDAY_DISCOUNT
    print(f"Tuesday deal: -${TUESDAY_DISCOUNT:.2f}")
else:
    total = total

if three_d.lower() == "y":
    threed_charge = THREE_D_CHARGE
    total = total + THREE_D_CHARGE
    print(f"3D charge:     ${THREE_D_CHARGE:.2f}")
else:
    total = total

print(f"Total:         ${total:.2f}")
    
