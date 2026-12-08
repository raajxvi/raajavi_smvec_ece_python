balance=10000
withdraw=int(input("enter amt:"))
if balance>=withdraw and withdraw%500==0:
    print("successful")
else:
    print("not possible")
