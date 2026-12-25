# 1. Positive or Negative
# - Create a function positiveornegative(n).
# - Check whether the given number is positive, negative, or zero.

def positiveornegative(n):
    if n>0:
        print(n," is positive")
    elif n<0:
        print(n," is negative")
    else:
        print(n," is zero")
        
positiveornegative(-8)
positiveornegative(8)
positiveornegative(0)
