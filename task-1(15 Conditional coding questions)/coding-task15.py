#15.Login with OR
# - Correct username = "admin"
# - Correct username alternative = "user"
# - Take username as input.
# - Check whether either username is accepted using or.
username=input("Enter your username: ")
if username=="admin" or username=="user":
    print("username is accepted")
else:
    print("username is not accepted")
    