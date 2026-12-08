##electricity consumption

n=int(input("enter no of houses:"))
m=int(input("enter months:"))

for i in range(n):
    total=0
    for j in range(m):
        units=int(input("enter units:"))
        total+=units
    print("total consumption:",total)
