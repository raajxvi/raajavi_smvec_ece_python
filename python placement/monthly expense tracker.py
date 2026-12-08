##monthly expense tracker

n = int(input("Enter number of categories: "))

for i in range(n):
    total = 0
    for j in range(12):
        expense = int(input("Enter expense: "))
        total += expense
    print("Category", i + 1, "Total:", total)
