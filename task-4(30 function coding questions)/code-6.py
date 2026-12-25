# 6. Check Divisibility by 5 and 11
# - Create a function divisible(n).
# - Check whether the number is divisible by both 5 and 11.

def divisible(n):
    if n%5==0 and n%11==0:
        print(n, " is divisible by both 5 and 11")
    else:
        print(n," is not divisble by both 5 and 11")

divisible(10)
divisible(22)
divisible(55)
divisible(0)