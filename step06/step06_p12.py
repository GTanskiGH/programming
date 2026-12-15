# Name: Grant Tanski
# Date: 2026-12-15
# Program: Average with a Function
# Description: function avg(numbers) takes list and returns average with a loop. Use on two different called lists.

def avg(numbers):
    total = 0
    for i in range(len(numbers)):
        total = total + numbers[i]
    average = total / len(numbers)
    return average

list_set_1 = [10, 20, 30, 40]
list_set_2 = [30, 40, 95, 10]

print(f"Quiz average: {avg(list_set_1)}")
print(f"Test average: {avg(list_set_2)}")