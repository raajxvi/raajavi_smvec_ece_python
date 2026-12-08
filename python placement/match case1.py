patient=input("enter category:")
match patient:
    case "accident":
        print("critical")
    case "viral fever":
        print("high priority")
    case "fever":
        print("general")
    case _:
        print("enter correct category")
