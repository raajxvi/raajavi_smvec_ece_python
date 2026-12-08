##bus management

n = int(input("Enter number of stops: "))
passengers = 0

for i in range(n):
    entering = int(input("Passengers entering: "))
    leaving = int(input("Passengers leaving: "))
    passengers = passengers + entering - leaving

print("Final passengers:", passengers)
