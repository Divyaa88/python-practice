#24.Take 10 numbers and check whether each is divisible by 10.
for i in range(10):
    num=int(input("Enter your numbers: "))
    if num%10==0:
        print(num, " is divisble by 10")