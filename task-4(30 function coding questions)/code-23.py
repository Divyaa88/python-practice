# 23. Reverse a Number
# - Create a function reversenumber(n).
# - Reverse the given number.

def reversenumber(n):
    reverse = 0

    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n = n // 10

    print(reverse)


reversenumber(1234)
reversenumber(5678)