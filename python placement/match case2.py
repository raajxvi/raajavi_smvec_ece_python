plan=int(input("enter ur plan:"))
match plan:
    case 1:
        print(" ₹199 – 1 GB per day for 28 days.")
    case 2:
        print("₹299 – 2 GB per day for 28 days.")
    case 3:
        print("₹499 – 3 GB per day for 56 days.")
    case _:
        print("enter valid plan")
        
