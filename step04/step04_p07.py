# Name: Grant Tanski
# Date: 2026-12-02
# Program: Times Tables
# Description: Keeps asking user for numbers (with 0 as a stop command), and prints the sum.

# Variables:

total = 0

# Input:

num = int(input("Enter a number (0 to stop): "))

# Check:

while num != 0:
    total = total + num   # use num
    # Ask input again
    num = int(input("Enter a number (0 to stop): "))

# Output:

print(f"The total is {total}")