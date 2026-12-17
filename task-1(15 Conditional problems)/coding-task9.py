#Q9. Largest of Three Numbers
#Take three numbers and identify the largest number.

num1=int(input("Enter your first number: "))
num2=int(input("Enter your second number: "))
num3=int(input("Enter your third number: "))
if num1>num2 and num1>num3:
    print(num1, " is the largest")
elif num2>num1 and num2>num3:
    print(num2, " is the largest")
else:
    print(num3, " is the largest")        
