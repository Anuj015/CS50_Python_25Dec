#greet the user

greet = input("Greeting: ")

#can strip() & lower() the response strings

greet = greet.strip().lower()

#if else/match for case-insensitive "hello"
# o/p = 0 $

# if greet == "hello":
#     print("$0")

if greet.startswith('hello'):
    print("$0")

elif greet.startswith('h'):
    print("$20")

else:
    print("$100")
# check for any response if it starts with H
# o/p = 20 $

#else o/p = 100 $
