for i in range(5):
    for j in range(5):
        if (i == 0 and j!=0) or (j==0 and i!=0 and i!=4)or(i==4 and j!=0):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
