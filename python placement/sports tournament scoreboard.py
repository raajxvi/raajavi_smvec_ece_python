##sports tournament scoreboard


n = int(input("Enter number of teams: "))
m = int(input("Enter number of matches: "))

for i in range(n):
    total = 0
    for j in range(m):
        score = int(input("Enter score: "))
        total += score
    print("Team", i + 1, "Total score:", total)
