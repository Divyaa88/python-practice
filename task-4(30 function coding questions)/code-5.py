# 5. Check Divisibility by 5
# - Create a function divisibleby5(n).
# - Check whether the number is divisible by 5.

def divisibleby5(n):
    if n%5==0:
        print(n, " is divisible by 5")
    else:
        print(n, " is not divisible by 5")

divisibleby5(15)
divisibleby5(6)
divisibleby5(0)