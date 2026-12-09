# Name: Grant Tanski
# Date: 2026-12-08
# Program: A Line of Any Length
# Description: Function print_line(symbol, length) prints symbol repeated length times.

# Function:
def print_line(symbol, length):
    """
    Purpose: Prints a line made of x amount of symbols.
    Parameters: type of symbol / length of bar
    Returns: bar made of x amount of symbols
    """

# Variables:
    bar = ""

# Processing:
    for i in range(length):
        bar = bar + f"{symbol}"
    print(f"{bar}")

# Output:
print_line("*", 10)