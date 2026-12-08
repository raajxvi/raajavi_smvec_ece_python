a="1234"
pin=input("enter a 4 digit pin:")

if len(pin)==4:
    if pin==a:
        print("access granted")
    else:
         print("incorrect pin")
else:
    print("invalid pin")
        
