##username="student"
##password="student@123"
##
##login_username=input("enter a username:")
##login_password=input("enter a password;")
##correct_username = username==login_username
##correct_password = password==login_password
##login_success= correct_username and correct_password
##print("correct username:",correct_username)
##print("correct password:",correct_password)
##print("login successful") 


student_mark=int(input("enter ur mark:"))
sports_input=input("do you have any medal(yes/no):")
sports_medal = sports_input.lower()=="yes"
high_mark= student_mark >= 90
eligible = sports_medal or high_mark
print("eligible for mark:",high_mark)
print("eligible for sports quota:",sports_medal)
print("scholorship:",eligible)
