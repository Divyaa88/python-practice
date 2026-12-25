# 21. Count Digits
# - Create a function countdigits(n).
# - Count the total number of digits in a given number.

def countdigits(n):
    count = 0

    while n > 0:
        n = n // 10
        count = count + 1

    print(count)


countdigits(12345)
countdigits(789)
countdigits(10)