# Name: Grant Tanski
# Date: 2026-12-04
# Program: Even or odd
# Description: Function is_even(number) returns true if even and false if odd. Ask for num input and print sentence.

# Function:
def is_even(number):
    """
    Purpose: Determines if an input number is even or odd.
    Parameters: input number
    Returns: true or false
    """
    return number % 2 == 0

# Input:
num = int(input("Number: "))

# Output:
if is_even(num) == True:
    print(f"{num} is even.")
else:
    print(f"{num} is odd.")