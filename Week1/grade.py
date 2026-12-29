score = int(input("give score:"))

if 90 <= score <= 100:             # CHAINED
    print("grade A")

elif 80 <= score < 90:
    print("grade B")

elif score >= 70 :                  # more DEDUCtion
    print("grade C")

elif score >= 60 :
    print("grade D")

else:
    print("grade F")
