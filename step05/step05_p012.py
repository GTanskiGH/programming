# Name: Grant Tanski
# Date: 2026-12-09
# Program: Use Main()
# Description: Function calculate_total(price, quantity) returns cost of order. put input / output in main(), and start program by calling it with an if statement.

# Function
def calc_total(price, quantity):
    """
    Purpose: calculates teh total price of two inputs
    Parameters: price of item, quantity purchased
    Returns: total value 
    """
    return price * quantity

    # Input:
def main():
    """
    Purpose: run the program
    Parameters: none
    Returns: nothing
    """
    item = str(input("Item: "))
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))

    # Output:
    print(f"{quantity} {item} cost ${calc_total(price, quantity):.2f}")

# Start the program:
if __name__ == "__main__":
    main()