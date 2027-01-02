def main():
    students = [29, 30, 52, 18, 15, 10, 39, 4, 5]
    bel_30 = count(students)
    print(bel_30)


def count(c):
    bel_30 = 0
    for s in c:
        if s < 30:
            bel_30 += 1

    return bel_30


# for s in students:
#     if s < 30:
#         bel_30 += 1

# print(bel_30)

main()
