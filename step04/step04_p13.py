# Name: Grant Tanski
# Date: 2026-12-03
# Program: Count and add until zero
# Description: Asks user for numbers to add (0 stops program). Tracks sum and amount of numbers.

# Input / Variables:

num = int(input("Enter a number: "))
counter = 0
total = 0

# Processing:

while num != 0:
    counter = counter + 1
    total = total + num
    num = int(input("Enter a number: "))

# Output:

print(f"You entered {counter} numbers.")
print(f"The total is {total}.")
