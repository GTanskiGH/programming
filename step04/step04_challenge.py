# Name: Grant Tanski
# Date: 2026-12-03
# Program: Class Score Summary
# Description: Asks for student # and scores of students. Prints student #, average, amount who passed, and a chart of passing students.

# Constants:

PASSING_SCORE = 70

# Variables:

bar = ""
passing = 0
total = 0

# Input:

amount = int(input("How many students? (1-30): "))

while amount < 1 or amount > 30:
    print("Please enter 1 to 30.")
    amount = int(input("How many students? (1-30): "))

for i in range(amount):
    score = int(input(f"Score for student {i + 1}: "))

# Check:

    while score < 0 or score > 100:
        print("Scores must be 0 to 100.")
        score = int(input(f"Score for student {i + 1}: "))

# Processing:

    total = total + score

    if score >= PASSING_SCORE:
        passing = passing + 1
    
if passing == 0:
    bar = "none"
else:
    for i in range(passing):
        bar = bar + "#"

avg = total / amount

# Output:

print("")
print("--- Class Summary ---")
print(f"Students:  {amount}")
print(f"Average:   {avg:.1f}")
print(f"Passing:   {passing}")
print(f"Chart:     {bar}")