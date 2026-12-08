amt=int(input("enter amt:"))
premium=input("do u have membership(yes/no):")

if amt>=999 or premium=="yes":
    print("free delivery")
else:
    print("no free delivery")

