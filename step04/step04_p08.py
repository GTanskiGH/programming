# Name: Grant Tanski
# Date: 2026-12-02
# Program: Countdown
# Description: Asks user what number to count down from, and initiates a countdown afterwards.

# Input: 

start = int(input("Count down from: "))

# Processing / Output:

for num in range(start, 0, -1):
    print(num)

print("Liftoff!")