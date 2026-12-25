# 14. Sum of N Numbers
# - Create a function sumofnumbers(n).
# - Find the sum of numbers from 1 to N.

def sumofnumbers(n):
    total = 0
    for i in range(1,n+1):
        total = total+i
    print(total)

sumofnumbers(12)
sumofnumbers(2)