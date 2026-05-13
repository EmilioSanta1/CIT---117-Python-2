# Name: Emilio Santa
# Assignment: Password Validator

# Reflection:
# I really enjoyed going over previously learned materials, and using them again as it has been a while.
# The hardest part of this assign by far setting up the duplicator check as I do not have much experience with dictionaries.
# I tried my best to make this code less redundant by attempting to limit the amount of variables, but I have a feeling this could be much more efficient.
# The first thing I learned and am now more comfortable with is, the manipulation strings.
# The second thing I learned is, the utility of dictionaries.


# Variables
sNameES = input("Enter your first and last name: ")
lInitialsES = sNameES.split()
sInitialsES = lInitialsES[0][0] + lInitialsES[1][0]
sSPECIALCHARACTERES = "!@#$%^"


def main():
    while True:
        sPasswordES = input("Enter your password: ")
        sPasswordLowerES = sPasswordES.lower()

        # Length check
        if len(sPasswordES) < 8 or len(sPasswordES) > 16:
            print("Password must be between 8 and 16 characters.")
            continue

        # Start with Pass check
        if sPasswordES.startswith("Pass") or sPasswordES.startswith("pass"):
            print("Password can't start with Pass.")
            continue

        # Uppercase check
        for sCase in sPasswordES:
            if sCase.isupper():
                break
        else:
            print("Password must contain at least one uppercase letter.")
            continue

        # Lowercase check
        for sCase in sPasswordES:
            if sCase.islower():
                break
        else:
            print("Password must contain at least one lowercase letter.")
            continue

        # Number check
        for sDigit in sPasswordES:
            if sDigit.isdigit():
                break
        else:
            print("Password must contain at least one number.")
            continue

        # Special character check
        for sCharacter in sPasswordES:
            if sCharacter in sSPECIALCHARACTERES:
                break
        else:
            print(f"Password must contain at least one of these special characters: {sSPECIALCHARACTERES}")
            continue

        # Initials check
        if sInitialsES.lower() in sPasswordLowerES:
            print("Password must not contain user initials.")
            continue

        # Duplicate character check
        dCounterES = {}
        for sChar in sPasswordLowerES:
            if sChar in dCounterES:
                dCounterES[sChar] += 1
            else:
                dCounterES[sChar] = 1

        lDuplicatesES = []
        for sChar in dCounterES:
            iCount = dCounterES[sChar]
            if iCount > 1:
                lDuplicatesES.append((sChar, iCount))

        if lDuplicatesES:
            print("These characters appear more than once:")
            for sChar, iCount in lDuplicatesES:
                print(f"{sChar}: {iCount} times")
            continue

        # If we reach here, password is valid
        print("Password is valid and OK to use")
        break

main()