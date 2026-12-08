username=input("enter username:")
password=input("enter the password:")
if(username=="student"):
    if(password=="student@123"):
        print("login successful")
    else:
        print("enter correct password")
else:
    print("enter correct username")
