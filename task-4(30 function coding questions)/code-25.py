# 25. Find First and Last Digit
# - Create a function firstlast(n).
# - Print the first digit and last digit of a number.

def firstlast(n):
    last = n % 10

    while n >= 10:
        n = n // 10

    first = n

    print("First digit:", first)
    print("Last digit:", last)


firstlast(12345)
firstlast(9876)
firstlast(52)