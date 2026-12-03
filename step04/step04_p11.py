# Name: Grant Tanski
# Date: 2026-12-03
# Program: Ask again until it is in range
# Description: Asks user to rate movie 1-10. If out of range, print error and ask again.

# Input:

rating = int(input("Rate the movie (1-10): "))

# Check:

while rating < 1 or rating > 10:
    print("Please enter 1 to 10")
    rating = int(input("Rate the movie (1-10): "))

# Output:

print(f"Your rating: {rating}")