# 26. Count Even and Odd Digits
# - Create a function evenoddcount(n).
# - Count the even digits and odd digits separately.

def evenoddcount(n):
    even = 0
    odd = 0

    while n > 0:
        digit = n % 10

        if digit % 2 == 0:
            even = even + 1
        else:
            odd = odd + 1

        n = n // 10

    print("Even digits:", even)
    print("Odd digits:", odd)


evenoddcount(123456)
evenoddcount(2468)
evenoddcount(13579)