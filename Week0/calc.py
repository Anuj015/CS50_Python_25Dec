# x = input("Give x ")
# y = input("Give y ")
#  print(int(x) + int( y) )
# print(z)

# print("SUM =" , (int(input("Give x:"))+ int(input("give y:"))))

# x = float(input("first num:"))
# y = float(input("second number:"))

# z = round(x /y ,2 )

# print(f"{z:.2f}")


def main():
    x = int(input("tell a num:"))
    print("num squared is:" , square(x))
    
def square(x):
    return pow(x,2)


main()