num=int(input("enter a 4 digit num:"))
last_digit=num%10
first_digit=num//1000
sum = last_digit+first_digit
if sum%2==0:
    print("even")
else:
    print("odd")
