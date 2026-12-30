# prompt for time (24 hr format)

def main():
    m_time = input("What time is it? ")
    # hours,  minutes = m_time.split(":")
    # hours , minutes = int(hours) , int(minutes)
    f = convert(m_time)

    if (7 <= f <=8):
        print("breakfast time")

    elif(12 <= f <= 13):
        print("lunch time")

    elif(18 <= f <= 19):
        print("dinner time")

    else:
        print("")


# meal time INCLUSIVE

# conversion into hours & give o/p



def convert(time):
    hours,  minutes = time.split(":")
    hours , minutes = int(hours) , int(minutes)

    return (int(hours) + int(minutes)/60)



if __name__ == "__main__":
    main()
