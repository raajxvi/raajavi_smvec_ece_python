##restaurant order bill

n=int(input("enter no of items:"))
total=0
for i in range(n):
    item=input("enter the item:")
    qnty=input("enter the qnty:")
    price=int(input("enter the price:"))
    total+=price*qnty
print("total bill=",total)

