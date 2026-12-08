# Name: Grant Tanski
# Date: 2026-12-08
# Program: Temperature Table
# Description:  Function to_fahrenheit(celsius) returns F temp (C * 9 / 5 + 32). For loop goes from 0 - 100, counting by 20, and prints a table.

def to_fahrenheit(celsius):

    for i in range(0, 101, 20):
        fahrenheit = celsius * 9 / 5 + 32
        print(f"{celsius:<9} {fahrenheit}")
