# Name: Grant Tanski
# Date: 2026-11-20
# Program: Grade Checker
# Description: Input asks for the student's name nd score, and outputs a letter grade and if they passed

# Input:
name = str(input("Student name: "))
score = int(input("Score (0-100): "))

# Process (Letters):
if score < 0 or score > 100:
    print("Error: score must be 0 to 100.")
    raise SystemExit
else:
    if score >= 90:
        letter = "A"
    elif score >= 80:
        letter = "B"
    elif score >= 70:
        letter = "C"
    elif score >= 60:
        letter = "D"
    else:
        letter = "F"

if letter == "A" or letter == "F":
    article = "an"
else:
    article = "a"

# Output (Letters):
print(f"{name} got {article} {letter}.")

# Process / Output (State):

if score == 100:
    print(f"{name} passed.")
    print("Perfect score!")
elif score >= 60:
    print(f"{name} passed.")
else:
    print(f"{name} did not pass.")
