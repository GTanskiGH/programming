# Name: Grant Tanski
# Date: 2026-12-03
# Program: Average of five test scores
# Description: Uses a for loop to ask for five test scores. Add them up, then print the average to 1 decimal place.

# Variables:

total = 0

# Input / Processing:

for i in range(5):
    score = int(input("Test score: "))
    total = total + score

avg = total / 5

# Output:

print(f"Average: {avg:.1f}")