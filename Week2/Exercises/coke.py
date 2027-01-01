
paid = 0


while paid < 50 :

    print("Amount Due: ", 50 - paid)

    coin = int(input("Insert Coin: "))

    match coin:
        case 5 | 10 | 25:
            paid += coin

print("Change Owed:", paid - 50)