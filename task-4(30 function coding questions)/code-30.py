# 30. Count Digits Divisible by 2
# - Create a function countdivisible(n).
# - Count how many digits in the given number are divisible by 2.

def countdivisible(n):
    count = 0

    while n > 0:
        digit = n % 10

        if digit % 2 == 0:
            count = count + 1

        n = n // 10

    print("Count of digits divisible by 2:", count)


countdivisible(123456)
countdivisible(2468)
countdivisible(13579)