#5.Take 10 numbers and identify whether each is positive, negative, or zero.

for i in range(10):
    num=int(input("Enter your number: "))
    if num>0:
        print("number is positive")
    elif num<0:
        print("number is negative")
    else:
        print("number is zero")        