def main():
    exp = input("Expression: ")
    x,y,z = exp.split(" ")
    x , z = int(x), int( z)
    # print(x,y,z)
    calc(x,y,z)

def calc(a,b,c):
    match b:
        case '+':
            res = (a + c)
            print(f"{res:.1f}")

        case '-':
            res = (a - c)
            print(f"{res:.1f}")
        case '/':
            if c == 0:
                print("INVALID !")
            else:
                res = (a / c)
                print(f"{res:.1f}")

        case '*':
            res = (a * c)
            print(f"{res:.1f}")

        case _:
            print("INVALID !")


# calculate & o/p the result as float upto 1 decimal point

main()

