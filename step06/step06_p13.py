# Name: Grant Tanski
# Date: 2026-12-15
# Program: Challenge: Daily Steps Tracker
# Description: Based on inputs of steps and days, it will print total steps, average, best day, goal reached, and sorted data.

# Constants / variables

GOAL = 10000

step_list = []

total = 0

passing = 0

# Input

day_count = int(input("How many days? (1-7): "))

while day_count < 1 or day_count > 7:
    print("Please enter 1 to 7")
    day_count = int(input("How many days? (1-7): "))

# Processing

# Form List
for i in range(day_count):
    step_day = int(input(f"Steps on day {i + 1}: "))
    step_list.append(step_day)

# Total Steps
for i in range(len(step_list)):
    total = total + step_list[i]

# Average Steps per day
avg = total / len(step_list)

# Determines highest day
highest = step_list[0]

for i in range(len(step_list)):
    if step_list[i] > highest:
        highest = step_list[i]
        index = i + 1
    else:
        pass

# Determines amount passing
for i in range(len(step_list)):
    if step_list[i] >= GOAL:
        passing = passing + 1

# Output
print("--- Step Report ---")
print(f"Total steps:   {total}")
print(f"Average:       {avg:.1f}")
print(f"Best day:      day {index} ({highest} steps)")
print(f"Goal reached:  {passing} of {len(step_list)} days")
print(f"Sorted:        {sorted(step_list)}")
