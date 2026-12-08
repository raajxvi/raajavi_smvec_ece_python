##hospital patient records

n = int(input("Enter number of patients: "))
limit = float(input("Enter temperature limit: "))

for i in range(n):
    count = 0

    for j in range(3):
        temp = float(input("Enter temperature: "))

        if temp > limit:
            count += 1

    if count > 0:
        print("Patient", i + 1, "has high temperature")
