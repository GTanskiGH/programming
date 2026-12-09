# Name: Grant Tanski
# Date: 2026-12-09
# Program: Bigger of two
# Description: Funnction bigger(a, b) returns bigger of two numbers with if statements. Prints larger one.

# Function
def bigger(a, b):
    """
    Purpose: Decide the larger of two numbers
    Parameters: numbers a and b
    Returns: the larger value
    """
    if a > b:
        return a
    else:
        return b

# Input
first = int(input("First number: "))
second = int(input("Second number: "))

# Output:
print(f"The bigger number is {bigger(first, second)}")