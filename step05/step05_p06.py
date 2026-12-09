# Name: Grant Tanski
# Date: 2026-12-04
# Program: Letter Grade
# Description: Function letter_grade(score) returns letter grades for input scores.

# Function:
def letter_grade(score):
    """
    Purpose: returns A > 90, B > 80, C > 70, D > 60, and F < 60
    Parameters: input score
    Returns: letter value
    """
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

# Input: 
score = int(input("Score: "))

# Output:
print(f"Letter grade: {letter_grade(score)}")