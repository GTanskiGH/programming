# word = "Python"

# # Every letter in a string has an index, similar to a list (0 = P)

# print(word[0])
# print(word[-1])
# print(len(word))

# ----------------------------------------------------------------------

# code = "MCCC-2027-SE"

# # Slicing with ratios allows for certain sections to be used in a string.

# print(code[5:9]) # Prints 2027

# print(code[:4]) # Blanks tell python that you want to go up to, or go past, a certain amount

# ----------------------------------------------------------------------

# text = input("enter some text: ")

# count = 0

# for char in text:
#     if char == "j":
#         count = count + 1
# print(f"the letter j appears {count} times")

# ------------------------------------------------------------------------

# text = input("enter some text: ")

# letters = 0
# digits = 0

# for ch in text:
#     if ch.isalpha():
#         letters = letters + 1
#     elif ch.isdigit():
#         digits = digits + 1

# print(f"letter: {letters}")
# print(f"number: {digits}")

# ------------------------------------------------------------------------

# text = input("enter some text: ")

# hidden = ""
# for ch in text:
#     if ch.isdigit():
#         hidden = hidden + "#"
#     else:
#         hidden = hidden + ch

# print(hidden)

# ------------------------------------------------------------------------

# Methods are functions belonging to a string that bring back a new string.

# text.strip = removes spaces
# text.upper = all caps
# text.lower = all lowercase
# text.replace(x, y) = replaces y with x
# "x" in text = is it inside (returns bool)

# answer = input("Continue? ").strip().lower()

# if answer == "yes":
#     print("Continuing.")
# else:
#     print("Stopping.")

# ------------------------------------------------------------------------

# Split() breaks a string into a list. With (), it split in spaces. With (",") it splits at commas.

# sentence = "the quick brown fox"
# words = sentence.split()
# print(words)
# print(f"{len(words)} words")

# record = "Avery,88,92"
# parts = record.split(",")
# print(parts[0])