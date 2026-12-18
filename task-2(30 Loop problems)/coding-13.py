#13.Take 10 numbers and identify whether each is positive and even, positive and odd, negative, or zero.
for i in range(10):
    num=int(input("Enter your numbers: "))
    if num>0:
        if num%2==0:
            print(num, " is positive even")
        else:
            print(num, " is positive odd")
    elif num<0:
        if num%2==0:
            print(num, " is negative even")
        else:
            print(num, " is positive odd")
    else:
        print(num, " : Number is zero")                