# Name: Grant Tanski
# Date: 2026-11-20
# Program: Grade Checker
# Description: Input asks for the student's name nd score, and outputs a letter grade and if they passed

# Input:
name = str(input("Student name: "))
score = int(input("Score (0-100): "))

# Process:
if score < 0 or score > 100:
    print("Error: score must be 0 to 100.")
else:
    if score >= 90:
        print(f"{name} got an A.")
    elif score >= 80:
        print(f"{name} got a B.")
    elif score >= 70:
        print(f"{name} got a C.")
    elif score >= 60:
        print(f"{name} got a D.")
    else:
        print(f"{name} got an F.")

if score == 100:
    print(f"{name} passed.")
    print("Perfet score!")
elif score >= 60:
    print(f"{name} passed.")
else:
    print(f"{name} did not pass.")
