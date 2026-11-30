# Name: Grant Tanski
# Date: 2026-11-23
# Program: Shipping Calculator
# Description: Program that figures out the shipping cost and delivery time for an online order.

# Constants

ZONE1_RATE = 0.50 # Per Pound
ZONE2_RATE = 0.75 # Per Pound
ZONE3_RATE = 1.25 # Per Pound
MINIMUM_SHIPPING = 4.00
FREE_SHIPPING_AMOUNT = 50.00
RUSH_FEE = 10.00

# Input

order_total = float(input("Order total: "))
pkg_weight = float(input("Package weight (lbs): "))
zone = int(input("Shipping zone (1-3): "))
rush = input("Rush delivery? (y/n): ")

# Processing: Format Checks

if order_total <= 0 or pkg_weight <= 0:
    print("Error: order total and weight must be more than 0.")
    raise SystemExit()
else:
    pass

if zone < 1 or zone > 3:
    print("Error: zone must be 1, 2, or 3.")
    raise SystemExit()
else:
    pass

# Processing: Calculations
    
# Zone Rate
if zone == 1:
    shipping = pkg_weight * ZONE1_RATE
    days = 2
elif zone == 2:
    shipping = pkg_weight * ZONE2_RATE
    days = 4
else:
    shipping = pkg_weight * ZONE3_RATE
    days = 6

# Minimum Fee
if shipping <= MINIMUM_SHIPPING:
    shipping = MINIMUM_SHIPPING
else:
    pass

# Free Shipping
if order_total >= FREE_SHIPPING_AMOUNT and rush.lower() == "n":
    shipping = 0
else:
    pass

# Rush
if rush.lower() == "y":
    ship_fee = shipping + RUSH_FEE
    if zone == 1 or zone == 2:
        days = 1
    else:
        days = 2
else:
    ship_fee = shipping

# Heavy Package
if pkg_weight > 50:
    days = days + 2
else:
    pass

# Final Cost

order_total_final = order_total + ship_fee

# Output
print("")
print("--- Shipping Summary ---")
print(f"Order total:  ${order_total:.2f}")
if shipping == 0:
    print("Shipping:     FREE")
else:
    print(f"Shipping:     ${ship_fee:.2f}")
print(f"Grand total:  ${order_total_final:.2f}")
print(f"Arrives in:   {days} days")
if pkg_weight > 50:
    print("Note: heavy package, 2 extra days added.")
else:
    pass







