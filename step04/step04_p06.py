# Name: Grant Tanski
# Date: 2026-12-02
# Program: Times Tables
# Description: Asks user for number, then prints its times table 1-10

num = int(input("Enter a number: "))

for i in range (1, 11):
    print(f"{num} x {i} = {num * i}")