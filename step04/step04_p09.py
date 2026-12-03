# Name: Grant Tanski
# Date: 2026-12-02
# Program: Positive or negative
# Description: Keeps asking user for numbers, and determines if it is positive or negative. 0 stops the program.

# Input:

num = int(input("Enter a number (0 to stop): "))

# Processing / Output:

while num != 0:
    if num > 0:
        print("Positive")
    else:
        print("Negative")

    num = int(input("Enter a number (0 to stop): "))

print("All done.")

