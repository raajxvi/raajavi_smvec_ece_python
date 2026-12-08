maths_marks=int(input("enter maths mark:"))
science_marks=int(input("enter science marks:"))
avg=(maths_marks + science_marks)/2
if maths_marks>=80 and science_marks>=80 and avg>=85:
    print("recieves scholarship")
else:
    print("not eligible")
