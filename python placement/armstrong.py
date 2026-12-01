num=int(input("enter a number:"))
original=num
digits=len(str(num))
total=0
while num>0:
    digit=num%10
    total+=digit**digits
    num//=10
if total==original:
    print("armstrong number")
else:
    print("not armstrong number")
    
