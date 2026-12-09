# Name: Grant Tanski
# Date: 2026-12-04
# Program: Average of three
# Description: Function average_of_three(a, b, c) returns avg. of three numbers. Acts based on input for test scores

# Function:

def average_of_three(a, b, c):
    """
    Purpose: Calculates the average of three numbers
    Parameters: num 1, num 2, num 3
    Return: Average of three numbers
    """
    return (a + b + c) / 3

# Input:
a = int(input("Score 1: "))
b = int(input("Score 2: "))
c = int(input("Score 3: "))

# Output:
print(f"Average: {average_of_three(a, b, c):.1f}")

