maths=int(input("enter maths mark:"))
phy=int(input("enter physics mark:"))
chem=int(input("enter chemistry mark:"))
total=maths+phy+chem
if maths>=60 and phy>=50 and chem>=50 and total>=180:
    print("eligible for admission")
else:
    print("not eligible")
