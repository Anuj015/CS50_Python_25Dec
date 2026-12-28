

def convert(emo):
    return print(emo.replace(":)","🙂").replace(":(","🙁"))

def main():
    emo = input("type specific emoticon combo:")
    convert(emo)

main()
