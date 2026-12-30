# WHILE

# i = 0

# while i < 3:
#     print("meow")
#     i += 1


# LISTS

# for _ in range(3):          # _ for formality as its necessary for this feature but NOt necessary for Humans

# print("meow\n" * 2, end="")


# break & continue

# while True : 
#     n = int(input("What's n? "))
    
#     # if n < 0 :   
#     #     continue
#     # else :
#     #     break    
    
#     if n > 0 :
#         break 
    
# for _ in range(3):
#     print("meow")
    
    
def main():
    number = get_num()
    meow(number)
    
def get_num():
    while True:
        n = int(input("give n: "))
        
        if n > 0:
            return n
    
    
def meow(n):
    for _ in range(n):
        print ("meow")
    
main()
 