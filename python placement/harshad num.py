n=int(input("enter num:"))
sum=0
temp=n
while temp>0:
    sum+=temp%10
    
    temp//=10
if(n%sum==0):
    print("harshad num")
else:
    print("not")
