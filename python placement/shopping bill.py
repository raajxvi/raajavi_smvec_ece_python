amt=int(input("enter amount;"))
if amt>2000:
    discount=amt*5/100
elif amt>5000:
    discount=amt*10/100
elif amt>10000:
    discount=amt*20/100
else:
    print("no discount")
final_amt=amt-discount
print("discount amt:",discount)
print("final amount:",final_amt)
