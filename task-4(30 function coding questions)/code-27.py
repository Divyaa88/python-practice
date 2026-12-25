# 27. Find Sum of First and Last Digit
# - Create a function sumfirstlast(n).
# - Calculate the sum of the first and last digits.

def sumfirstlast(n):
    last = n % 10

    while n >= 10:
        n = n // 10

    first = n

    total = first + last

    print("First digit:", first)
    print("Last digit:", last)
    print("Sum:", total)


sumfirstlast(12345)
sumfirstlast(9876)
sumfirstlast(52)