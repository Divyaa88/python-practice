# 28. Find Largest Digit
# - Create a function largestdigit(n).
# - Find the largest digit in a given number.

def largestdigit(n):
    largest = 0

    while n > 0:
        digit = n % 10

        if digit > largest:
            largest = digit

        n = n // 10

    print("Largest digit:", largest)


largestdigit(58329)
largestdigit(2468)
largestdigit(13579)