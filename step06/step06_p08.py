# Name: Grant Tanski
# Date: 2026-12-14
# Program: Highest Temperature
# Description: Uses a list and runs through a loop to find the highest number.

temps = [61, 58, 67, 72, 64, 59, 70]
highest = temps[0]

for i in range(len(temps)):
    if temps[i] > highest:
        highest = temps[i]
    else:
        highest = highest

print(f"Highest: {highest}")