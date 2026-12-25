# 16. Count Odd Numbers
# - Create a function countodd(n).
# - Count how many odd numbers exist between 1 and N.

def countodd(n):
    count=0
    for i in range(1,n+1,2):
        count=count+1
    print(count)

countodd(10)
countodd(15)
