n=int(input("enter a num:"))
num=2
count=0
while count<n:
    prime=True
    for i in range(2,num):
        if num %i==0:
            prime=False
            break
    if prime:
        count+=1
    if count==n and prime:
        print(num)
        break
    num+=1
