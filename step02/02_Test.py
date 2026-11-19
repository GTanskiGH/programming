TICKET_PRICE = 8.50
TAX_RATE = 0.07

tickets = int(input("Number of tickets: "))
subtotal = tickets * TICKET_PRICE
tax = subtotal * TAX_RATE

print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax: ${tax:.2f}")
print(f"Total: ${subtotal + tax:.2f}")
