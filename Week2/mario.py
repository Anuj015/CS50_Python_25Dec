# print("#")
# print("#")
# print("#")

def main():
    # print_column(3)
    # print_row(4)
    print_square(3)
# for _ in range(3):
#     print("#")
    
    
    
    # Printing a SqUARE
    
def print_square(size):
    # i = 0
    for i in range(size):       #OUTER Loop: for each ROW in square
        
        for j in range(size):   #INNER Loop: for each brick in row
            
            print("#")          # prints brick
        # while i < size:
        #     print("#")
        #     i += 1
    
    
    
    
    # HORIZONTAL Pattern
    
# def print_row(width):
#     print("?" * width)
    
    
    
    # VERTICAL Pattern
    
# def print_column(height):
#     # for _ in range(height):
#     #     print("#")
    
#     print("#\n" * height , end="")
        
main()