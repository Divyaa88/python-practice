#4.Take 10 numbers from the user and identify whether each is even or odd.

for i in range(10):
    num=int(input("enter 10 numbers: "))
    if num%2==0:
        print(num, " is even")
    else:
        print(num, " is odd")    