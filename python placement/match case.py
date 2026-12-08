insta=input("enter a page:")
match insta:
    case "home":
        print("navigate to home page")
    case "dm":
        print("nagivate to dm page")
    case "fyp":
        print("navigate to fyp")
    case "settings":
        print("navigate to settings page")
    case _:
        print("screen not found")
