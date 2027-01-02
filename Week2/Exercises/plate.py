def main():
    plate = input("Plate: ")

    if is_valid(plate):
        print("Valid")

    else:
        print("Invalid")


def is_valid(s):
    if not(2 <= len(s) <= 6) :     # len() b/w 2 & 6
        return False

    if not(s[:2].isalpha()):       # 1st 2 letr being aplhaBets
        return False

    if not(s.isalnum()):            # all
        return False

    for i, char in enumerate(s):        #Walk through the plate. i is the position, and char is the character there.
        if char.isdigit():
            return char != "0" and s[i:].isdigit()      #Both conditions must pass

    return True                     # reached only if the plate has no digits


main()
