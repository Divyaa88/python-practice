#10.Take 10 numbers and check whether each is greater than, less than, or equal to 50.
for i in range(10):
    num=int(input("Enter your numbers: "))
    if num>50:
        print(num, " is greater than 50")
    elif num<50:
        print(num, " is lesser than 50")
    else:
        print(num, " is equal to 50")        