# x = int(input("What's X? "))

# if x % 2 == 0 :
#     print("EVEN")

# else :
#     print("ODD")


# using Function
def main():
    x = int(input("What's X? "))
    if is_even(x):
        print("EVEN")
    else:
        print("ODD")


def is_even(n):
    
    # PYTHONIC Approcah
    # return True if n % 2 == 0  else False

    # even more tighter/succinct Approach
    return ( n % 2 == 0)


# CASUAL Approach
    # if n % 2 == 0:
    #     return True
    # else:
    #     return False


main()
