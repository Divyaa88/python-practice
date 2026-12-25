#8.Take 10 numbers and identify whether each is divisible by 5
for i in range(10):
    number = int(input("Enter a number: "))
    if number % 5 == 0:
        print(number, "is divisible by 5")
    else:
        print(number, "is not divisible by 5")
