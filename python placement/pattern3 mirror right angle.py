##n=5
##for i in range(n):
##    for j in range(n):
##        if j>=i:
##            print("*",end=" ")
##        else:
##            print(" ", end=" ")
##    print()


## pyramid
##n=5
##for i in range(n):
##    for j in range(2*n-1):
##        if n-i-1 <= j <=n+i-1:
##            print("*",end=" ")
##        else:
##            print(" ",end=" ")
##    print()
            

##
##for i in range(1,6):
##    print(" " * (6-i), end=" ")
##    for j in range(2*i-1):
##        print("*",end=" ")
##    print()

n=5
for i in range(n):
    for j in range(n):
        if(i==0 or i==n-1 or j==0 or j==n-1 ):
            print("*", end=" ")
        else:
            print(" ",end=" ")
    print()


