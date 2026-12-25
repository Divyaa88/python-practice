# 18. Find Factorial
# - Create a function factorial(n).
# - Calculate the factorial using a for loop.

def factorial(n):
    product = 1
    for i in range(1,n+1):
        product = product * i
    print("Factorial:", product)


factorial(5)
factorial(2)
factorial(10)