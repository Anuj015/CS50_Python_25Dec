# print("Hi, ur Name pls :")

# #ASk for name
# name = input("ur name pls:")

# # Greet
# print("Hi " + name) #takes only 1 argument, so we need to concatenate the string with the variable name using the + operator.
# print("Hi", name) #takes multiple arguments, so we can pass the variable name as a separate argument to the print function.

# inp
name = input("what's your name ?").title().strip()

# remove Whitespaces
# name=name.strip()
#  Capitalize the 1st word
# name=name.capitalize()

# capitalize like a book title
# name=name.title().strip()

# # greet
# print("Hi" , name , end="" , sep=" ;) ")
# print(", very nyc to meet u \"friend\"...")

# SPLITTING the strings
first, second, last = name.split(" ")

print(f"hi , {second}")
