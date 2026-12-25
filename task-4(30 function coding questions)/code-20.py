# 20. Sum of Odd Numbers
# - Create a function sumodd(n).
# - Find the sum of all odd numbers from 1 to N.

def sumodd(n):
    sum=0
    for i in range(1,n+1):
        if i%2!=0:
            sum = sum + i
    print(sum)

sumodd(5)
sumodd(3)
