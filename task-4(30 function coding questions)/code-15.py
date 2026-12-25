# 15. Count Even Numbers
# - Create a function counteven(n).
# - Count how many even numbers exist between 1 and N.

def counteven(n):
    count=0
    for i in range(1,n+1):
        if i%2==0:
            count=count+1
    print(count)

counteven(10)
counteven(15)