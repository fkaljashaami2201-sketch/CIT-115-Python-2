while True:
    sName = input ("Enter first and last name: ")
    nameParts = sName.split()
    sInitials = nameParts[0][0] + nameParts[1][0]
    sPass = input('enter password: ')

    valid = True

    # Bc BC bc bC
    if sPass.lower().startswith("pass"):
        print("Password can't start with Pass.")
        valid = False

    # Check for upper/lower
    for sChar in sPass:
        print("is lower:", sChar.islower())
        print("is upper:", sChar.isupper())

    # Check for digit
    hasDigit = False
    for sChar in sPass:
        if sChar.isdigit():
            hasDigit = True

    if not hasDigit:
        print("Password must contain at least 1 number.")
        valid = False

    # Check for length
    if len(sPass) < 8 or len(sPass) > 12:
        print("Password must be between 8 and 12 characters.")
        valid = False

    # Check for special character
    hasSpecial = False
    for sChar in sPass:
        if sChar in "!@#$%^":
            hasSpecial = True

    if not hasSpecial:
        print("Password must contain at least 1 of those special characters: !@#$%^")
        valid = False

    # Check for spaces
    for sChar in sPass:
        if sChar.isspace():
            print("Password must not contain spaces.")
            valid = False

    # Final result
    if valid:
        print("Password is valid and OK to use.")
        break

#Name:Fahad Aljashaami
#Assignment:Password Validator

 # Reflection 
# I liked learning how to create a password validator using Python.
# The most difficult part for me was making sure all the conditions worked together correctly.
# I reduced redundancy by using loops instead of repeating the same code multiple times.
# Two things I learned from this assignment:
# 1. How to extract initials from user input and use them in validation.
# 2. How to use string methods such as isdigit(), isupper(), islower(), and len() to check password rules
