# Name: Grant Tanski
# Date: 2026-12-02
# Program: Password Checker
# Description: Keeps asking for the password until the user types "python123".

# Constants:

PASSWORD = "python123"

# Input:

password = str(input("Enter the password: "))

# Check:

while password != PASSWORD:
    print("Try again!")
    password = str(input("Enter the password: "))

# Output: 

print("Access granted!")
