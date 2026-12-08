exp=int(input("enter experience year:"))
perf_rating=int(input("enter performance rating:"))
attendance=int(input("enter attendance percentage:"))
if exp>=5 and perf_rating>=8 and attendance>=90 :
    print("recieve bonus")
else:
    print("no bonus")
