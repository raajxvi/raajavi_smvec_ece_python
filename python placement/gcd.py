a=int(input("enter a value:"))
b=int(input("enter b value:"))
gcd = 1
for i in range(1, min(a, b) + 1):
    if a % i == 0 and b % i == 0:
        gcd = i
lcm = (a * b) // gcd

print("GCD =", gcd)
print("LCM =", lcm)

#x=abs(a)
#y=abs(b)
#while y!=0:
# x,y=y,x%y
#gcd=x
#if a==0 or b==0:
# lcm=0
#else:
# lcm=abs(a*b)//gcd
#print("gcd=",gcd)
#print("lcm=",lcm)
