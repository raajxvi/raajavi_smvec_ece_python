num=int(input("enter a num:"))
largest=0
smallest=9
while num>0:
    digit=num%10
    if digit>largest:
        largest=digit
    if digit<smallest:
        smallest=digit
    num//=10
print("largest digit:",largest)
print("smallest digit:",smallest)
