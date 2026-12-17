#Q4. Find the Greater Number
#Take two numbers as input and print which number is greater.
#If both are equal, print "Both are equal".
num1=int(input("Enter your first number: "))
num2=int(input("Enter your second number: "))
if num1>num2:
    print(num1, "is greater")
elif num2>num1:
    print(num2, "is greater")
else:
    print("Both are equal")   