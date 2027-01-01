og = input("Input: ")
fin = ""
# vow = ""

for i in og:
    if i.lower() not in 'aeiou':
        fin += i

print("Output:" , fin)


