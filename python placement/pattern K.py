for i in range(5):
    for j in range(6):
        if (i == 0 and j == 0) or (i == 0 and j == 5) or (i == 1 and j == 0) or (i == 1 and j == 3) or (i == 2 and j == 0) or (i == 2 and j == 2) or (i == 3 and j == 0) or (i == 3 and j == 3) or (i == 4 and j == 0) or (i == 4 and j == 5):
            print("*", end="")
        else:
            print(" ", end="")
    print()


