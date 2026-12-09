# Name: Grant Tanski
# Date: 2026-12-09
# Program: Temperature Table
# Description:  Function to_fahrenheit(celsius) returns F temp (C * 9 / 5 + 32). For loop goes from 0 - 100, counting by 20, and prints a table.

def to_fahrenheit(celsius):
    """
    Purpose: Turns celsius into fahrenheit
    Parameters: Celsius value
    Returns: Fahrenheit value
    """
    return ((celsius * 9) / 5) + 32

print("Celsius  Fahrenheit")

for celsius in range(0, 101, 20):
    print(f"{celsius:<9} {to_fahrenheit(celsius)}")