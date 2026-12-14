# Name: Grant Tanski
# Date: 2026-12-14
# Program: Lowest and which day
# Description: Uses a list and finds the lowest day / which day it was on.

temps = [61, 58, 67, 72, 64, 59, 70]
lowest = temps[0]
index = 0

for i in range(len(temps)):
    if temps[i] < lowest:
        lowest = temps[i]
        index = i + 1
    else:
        pass

print(f"Lowest: {lowest} on day {index}")