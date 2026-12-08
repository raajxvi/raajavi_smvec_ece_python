n=int(input("enter a num:"))
total=0
for i in range(1,n):
    if n%i==0:
        total+=i
if(total==n):
    print("perfect num")
else:
    print("not a perfect num")
