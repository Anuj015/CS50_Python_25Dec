# prompt for a camilCase var
camel = input("camelCase: ")

snake=""                                # result string where useful letter will be copied to

# conversion to "snake" case (_)

for letter in camel:
    if letter.isupper():                # detect where the 1st Upper case letter found
        snake += "_" + letter.lower()
    else:
        snake += letter
        # break

print("snake_case: " , snake)
    





