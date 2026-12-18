#Q10. Login Validation
#Create two variables:
#- Correct username = "admin"
#- Correct password = "1234"
#Take username and password as input.
#Check whether both are correct using a logical operator.

username=input("Enter your username: ")
password=input("Enter your password: ")
if username=="admin" and password=="1234":
    print("valid credentials")
else:
    print("Invalid credentials")
