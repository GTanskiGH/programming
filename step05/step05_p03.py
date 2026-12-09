# Name: Grant Tanski
# Date: 2026-12-04
# Program: Square Numbers
# Description: Function square(number) returns number * itself. A for loop prints results 1-5

# Function:
def square(number):
    """
    Purpose: Takes a number and times it by itself
    Parameters: number selected
    Returns: number^2
    """
    return number * number

# Output:
for i in range(1,6):
    print(f"{i} squared is {square(i)}")
    i = i + 1