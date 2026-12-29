# prompt for ques of Life
lyf = input("What is the Answer to the Great question of Life, the Universe, and Everything? ")

#if/else or match for output

lyf = lyf.strip().lower()


match lyf :
    case '42' | 'forty-two' | 'forty two' :
        print("Yes")

    case _ :
        print("No")

