a=input("do u have hall ticket? (yes/no):")
b=input("do u have above 75% attendance? (yes/no):")
c=input("do u have id card? (yes/no):")
if a=="yes":
    if b=="yes":
        if c=="yes":
            print("entry allowed")
        else:
            print("bring id card")
    else:
        print("you are not allowed")
else:
    print("bring hall ticket")
 
        
