#27.Take 10 numbers and check whether each is greater than 100 or not.
for i in range(10):
    num=int(input("enter your numbers: "))
    if num>100:
        print(num, " is greater than 100")
    else: 
        print(num, " is not greater than 100")