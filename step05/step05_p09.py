# Name: Grant Tanski
# Date: 2026-12-04
# Program: 
# Description: Functions calculate_area(width, height) calculate_perimeter(width, height) calculate area and perimeter based on input

# Functions:
def calc_area(width, height):
    return width * height

def calc_perimeter(width, height):
    return (width * 2) + (height * 2)

# Input:
width = float(input("Width: "))
height = float(input("Height: "))

# Output:
print(f"Area:      {calc_area(width, height)}")
print(f"Perimeter: {calc_perimeter(width, height)}")