
n=int(input("enter a year:"))
print(("leap year", "not a leap year")[(n%4==0 or n%400==0) and n%100!=0])
