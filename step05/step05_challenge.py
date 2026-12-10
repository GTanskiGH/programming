# Name: Grant Tanski
# Date: 2026-12-10
# Program: Pizza Order
# Description: Returns he details for a pizza order based on input values

# Constants:
PIZZA_PRICE = 11.99
TAX_RATE = 0.0675

# Functions:
def get_pizza_count():
    """
    Purpose: Defines amount of pizzas ordered based on input
    Parameters: none
    Returns: amount of pizzas
    """
    amount = int(input("How many pizzas? (1-10): "))
    if amount < 1 or amount > 10:
        print("Please enter 1 to 10.")
        amount = int(input("How many pizzas? (1-10): "))
    return amount

def calc_subtotal(amount):
    """
    Purpose: Calculates the subtotal based on amount of pizzas and the constant price
    Parameters: how many pizzas
    Returns: subtotal
    """
    subtotal = amount * PIZZA_PRICE
    return subtotal

def calc_tax(subtotal):
    """
    Purpose: Calculates the tax based on subtotal and constant tax rate
    Parameters: subtotal (calculated from previous function)
    Returns: tax
    """
    tax = subtotal * TAX_RATE
    return tax

def print_receipt(name, amount, subtotal, tax):
    """
    Purpose: prints the receipt that will be displayed in the output
    Parameters: client name, amount of pizzas, subtotal, and tax
    Returns: nothing (it is final)
    """
    print(f"--- Order for {name} ---")
    print(f"Pizzas:    {amount}")
    print(f"Subtotal:  ${subtotal:.2f}")
    print(f"Tax:       ${tax:.2f}")
    print(f"Total:     ${(subtotal + tax):.2f}")

def main():
    """
        Purpose: run the program
        Parameters: none
        Returns: nothing
    """
    # Inputs:
    name = str(input("Name for the order: "))

    # Processing with functions:

    amount = get_pizza_count() # Defines variable amount to the input from the function
    subtotal = calc_subtotal(amount)
    tax = calc_tax(subtotal)

    # Output:

    print_receipt(name, amount, subtotal, tax)



# Start the program:
if __name__ == "__main__":
    main()