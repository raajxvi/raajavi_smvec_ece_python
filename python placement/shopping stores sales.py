##shopping stores sales

n=int(input("enter num of products:"))
m=int(input("enter days:"))

for i in range(n):
    total=0
    for j in range(m):
        sales=int(input("enter qnty sold:"))
        total+=sales
    print("total consumption:",total)
