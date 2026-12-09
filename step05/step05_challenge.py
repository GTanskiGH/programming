# Name: Grant Tanski
# Date: 2026-12-09
# Program: Pizza Order
# Description: Returns he details for a pizza order based on input values

# Constants:
PIZZA_PRICE = 11.99
TAX_RATE = 0.0675

# Functions:
def get_pizza_count():
    amount = int(input("How many pizzas? (1-10): "))
    if amount < 1 or amount > 10:
        print("Please enter 1 to 10.")
        amount = int(input("How many pizzas? (1-10): "))
    return amount

def calc_subtotal(pizzas):
    subtotal = pizzas * PIZZA_PRICE
    return subtotal

def calc_tax(subtotal):
    tax = subtotal * TAX_RATE
