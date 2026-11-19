# Name: Grant Tanski
# Date: 2026-11-13
# Program: Road Trip Calculator
# Description: Based on input, the program will calculate gas, cost per person, and driving time.

# Constants
AVERAGE_SPEED = 55

# Input
destination = str(input("Destination: "))
trip_distance = float(input("Trip distance (miles): "))
miles_per_gallon = float(input("Car's miles per gallon: "))
gas_price = float(input("Gas price per gallon: "))
people = int(input("Number of people splitting the cost: "))

# Processing

gallons = trip_distance / miles_per_gallon
gas_cost = gallons * gas_price
cost_per_person = gas_cost / people
minutes = int(trip_distance / AVERAGE_SPEED * 60)
hours = minutes // 60
leftover_minutes = minutes % 60
round_trip_gas = gas_cost * 2

# Output

print(f"--- Trip to {destination} ---")
print(f"Gallons of gas:   {gallons:.1f}")
print(f"Gas Cost:         ${gas_cost:.2f}")
print(f"Cost per person:  ${cost_per_person:.2f}")
print(f"Driving time:     {hours} hr {leftover_minutes} min (at {AVERAGE_SPEED} mph)")
print(f"Round trip gas:   ${round_trip_gas:.2f}")
