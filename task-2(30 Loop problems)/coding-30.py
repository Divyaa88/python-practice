#30.Take 10 numbers and identify whether each is a single-digit, double-digit, or three-digit number.
for i in range(10):
    num=int(input("Enter your number: "))

    if num>=0 and num<=9:
        print(num, " is a single-digit number")
    elif num>=10 and num<=99:
        print(num, " is a double-digit number")
    elif num>=100 and num<=999:
        print(num, " is a three-digit number")
    else:
        print(num," is outside the range")   
