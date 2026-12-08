##parking lot management 

r = int(input("Enter rows: "))
c = int(input("Enter columns: "))

for i in range(r):
    for j in range(c):
        slot = input("Enter A for available, O for occupied: ")
        print(slot, end=" ")
    print()
