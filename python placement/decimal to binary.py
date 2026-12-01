n=int(input("enter a num:"))
binary=""
while n > 0:
    r = n % 2
    binary = str(r) + binary
    n = n // 2
print("binary num:",binary)
