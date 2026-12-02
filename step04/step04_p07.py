# Name: Grant Tanski
# Date: 2026-12-02
# Program: Times Tables
# Description: Keeps asking user for numbers (with 0 as a stop command), and prints the sum.

total = 0

num = int(input("Enter a number (0 to stop): "))

while num != 0:
    total = total + num   # use num
    # Ask input again
    num = int(input("Enter a number (0 to stop): "))

print(f"The total is {total}")