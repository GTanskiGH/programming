rating = int(input("Rate your teacher (1-5): "))

while rating < 1 or rating > 5:
    print("Please enter 1 to 5")
    rating = int(input("Rate your teacher (1-5): "))

print(f"Thanks for the {rating}!")