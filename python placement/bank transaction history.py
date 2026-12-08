##bank transaction history

balance = int(input("Enter initial balance: "))
n = int(input("Enter number of transactions: "))

for i in range(n):
    choice = input("Enter deposit or withdraw: ")
    amount = int(input("Enter amount: "))

    if choice == "deposit":
        balance += amount
    elif choice == "withdraw":
        balance -= amount

print("Final balance:", balance)
