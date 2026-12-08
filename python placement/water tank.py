water=int(input("enter water level="))
if water==0:
    print("empty tank")
elif(1<=water<=25):
    print("low water")
elif(26<=water<=75):
    print("medium water")
elif(76<=water<=99):
    print("high water")
else:
    print("tank full")
