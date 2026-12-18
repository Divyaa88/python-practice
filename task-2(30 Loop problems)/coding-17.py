#17.Take 10 numbers and check whether each is divisible by 2, 3, and 5.
for i in range(10):
    num=int(input("Enter your numbers: "))
    if num%2==0 and num%3==0 and num%5==0:
        print(num, " is divisible by 2,3 and 5")
    else:
        print(num, " is not divisble by 2,3 and 5")