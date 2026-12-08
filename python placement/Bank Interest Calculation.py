amount = float(input("Enter deposit amount: "))
if amount > 500000:
    rate = 8
elif amount >= 200000:
    rate = 6
elif amount >= 50000:
    rate = 4
else:
    rate = 2
interest = amount * rate / 100
maturity = amount + interest
print("Annual Interest:", interest)
print("Maturity Amount:", maturity)
