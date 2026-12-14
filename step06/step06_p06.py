# Name: Grant Tanski
# Date: 2026-12-14
# Program: Total and Average
# Description: Uses a list of prices and loops through them to find the total. Prints total and average.

total = 0

prices = [4.99, 12.50, 3.25, 8.00]

for i in range(len(prices)):
    total = total + prices[i]

avg = total / len(prices)

print(f"Total:   ${total:.2f}")
print(f"Average: ${avg:.2f}")