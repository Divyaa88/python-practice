# 29. Find Smallest Digit
# - Create a function smallestdigit(n).
# - Find the smallest digit in a given number.

def smallestdigit(n):
    smallest = 9

    while n > 0:
        digit = n % 10

        if digit < smallest:
            smallest = digit
            
        n = n // 10

    print("Smallest digit:", smallest)


smallestdigit(58329)
smallestdigit(2468)
smallestdigit(13579)