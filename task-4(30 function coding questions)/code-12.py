# 12. Print Even Numbers
# - Create a function evennumbers(n).
# - Print all even numbers from 1 to N.

def evennumbers(n):
    for i in range(1,n+1):
        if i%2==0:
            print(i)

evennumbers(10)
evennumbers(16)

