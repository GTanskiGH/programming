# Name: Grant Tanski
# Date: 2026-12-11
# Program: Numbered Menu
# Description: Makes a list of snacks. Prints them as a numbered menu, starting at one.

menu = ['Chips', 'Pretzels', 'Popcorn', 'Trail Mix']

for i in range(len(menu)):
    print(f"{i+1}. {menu[i]}")