# 22. Sum of Digits
# - Create a function sumofdigits(n).
# - Calculate the sum of all digits.

def sumofdigits(n):
    total = 0

    while n > 0:
        digit = n % 10
        total = total + digit
        n = n // 10

    print(total)


sumofdigits(1234)  