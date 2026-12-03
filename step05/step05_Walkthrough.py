def calc_total(price, quantity):
    """
    put docstring here
    """
    return price * quantity

def main():
    """
    Purpose: run the program
    Parameters: none
    Returns: none
    """
    # Input
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))

    # Processing
    total = calc_total(price, quantity)

    # Output
    print(f"Total: ${total:.2f}")

# Start the program
if __name__ == "__main__":
    main()

