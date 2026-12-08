##exam mark analysis
##
##n=int(input("enter num of students:"))
##m=int(input("enter no of sub:"))
##for i in range(1,n+1):
##    total=0
##    for j in range(m):
##        total+=int(input("enter marks:"))
##        average=total/m
##    print("student:",i,"total=",total,"average=",average)
    
    
n=int(input("enter num of students:"))
m=int(input("enter no of sub:"))
for i in range(n):
    total=0
    print("student=",i+1)
    for j in range(m):
        marks=int(input("enter marks:"))
        total+=marks
    average=total/m

    print("total marks:",total)
    print("average:",average)
