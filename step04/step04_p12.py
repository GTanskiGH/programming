# Name: Grant Tanski
# Date: 2026-12-03
# Program: Star bar
# Description: Asks user name and points. Uses a for loop to build a bar with one * per point.

# Variables:

bar = ""

# Input:

name = str(input("Player name: "))
score = int(input("Points scored: "))

# Processing:

for i in range(score):
    bar = bar + "*"

# Output:

print(f"{name}: {bar}")