#Q8. Divisible by Both 3 and 5
#Take a number and check:
#Divisible by both 3 and 5.
#Divisible only by 3.
#Divisible only by 5.
#Not divisible by either.

num = int(input("Enter your number: "))
if num%3==0 and num%5==0:
    print(num, "is divisible by both 3 and 5")
elif num%3==0:
    print(num, "is divisible only by 3")
elif num%5==0:
    print(num, "is divisible only by 5")
else:
    print(num, "is not divisible by either")