#### employee work hours
##
##n=int(input("enter no of employees:"))
##
##for i in range(n):
##    total=0
##    print("employee",i+1)
##    
##    for j in range(5):
##        h=int(input("enter working hours:"))
##        print(h,end=" ")
##        total=total+h
##    print("total working hours:",total)


n=int(input("enter no of employees:"))
for i in range(1,n+1):
    total=0
    for j in range(5):
        total+=int(input("hours:"))
    print("employee:",i,"total=",total)
