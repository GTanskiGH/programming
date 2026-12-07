# Name: Grant Tanski
# Date: 2026-12-04
# Program: Tip Calculator
# Description: Function calculate_tip(bill, percent) returns tip from input values, and then prints tip/total.

# Function:
def calculate_tip(bill, percent):
    """
    Purpose: Calculates the tip given input amounts
    Parameters: bill, percent tip
    Returns: bill times (percent over 100)
    """
    return bill * (percent / 100)

# Input:
money = float(input("Bill amount: "))
tip = int(input("Tip percent: "))

# Output:
print(f"Tip:   ${calculate_tip(money, tip):.2f}")
print(f"Total: ${(calculate_tip(money, tip) + money):.2f}")