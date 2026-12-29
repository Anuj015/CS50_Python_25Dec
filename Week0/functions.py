

def main():
    
    name = input("your name Please:").capitalize()
    hello()
    hello(name)
    


def hello(to="world &"):
    print("hello,",to)

main()