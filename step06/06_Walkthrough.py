# # lists - a data structure in Python

# # use lists:
# snacks = ["chips", "pretzels", "popcorn"]
# scores = [70, 92, 75, 100]
# # To compact similar variables:
# snack1 = "chips"
# snack2 = "pretzels"
# # ...

# # Print by using the list variable:
# print(snacks)
# print(scores)

# # Print certain index values by using brackets in the parentheses:
# print(snacks[0]) # Chips
# print(snacks[2]) # Popcorn
# print(snacks[-1]) # Popcorn (goes backwards if negative)

# -------------------------------------------------------------------

# names = []

# # Add items to lists with .append()
# names.append("Carson")
# names.append("Delvin")
# names.append("Hailey")
# names.append("Grant")

# print(names)

# # Len represents the length of the list (how many items are inside)
# print(f"There are {len(names)} names.")

# ---------------------------------------------------------------------

# prices = [2.50, 1.25, 3.00]

# for price in prices:
#     print(f"${prices:.2f}")

# ----------------------------------------------------------------------

# snacks = ["chips", "pretzels", "popcorn"]

# for i in range(len(snacks)):
#     print(f"{i + 1}. {snacks[i]}")

# ----------------------------------------------------------------------

# scores = []

# how_many = int(input("How many scores? "))

# for count in range(how_many):
#     score = int(input("Score:"))
#     scores.append(score)

# print(scores)

# ----------------------------------------------------------------------

# scores = [90, 85, 77, 62, 100]

# total = 0
# passing = 0

# for score in scores:
#     total = total + score
#     if score >= 70:
#         passing = passing + 1

# average = total / len(scores)
# print(f"Total: {total}")
# print(f"Average: {average:.1f}")
# print(f"Passing: {passing}")

# ----------------------------------------------------------------------

# scores = [90, 85, 77, 62, 100]

# highest = scores[0]
# for score in scores:
#     if score > highest:
#         highest = score

# print(highest)

# ----------------------------------------------------------------------

scores = [90, 85, 77, 62, 100]

# Sorted arranges the numbers in ascending value order
print(sorted(scores))

# Reverse flips it backwards, making it go in descending value order
print(sorted(scores, reverse=True))