# 19. Sum of Even Numbers
# - Create a function sumeven(n).
# - Find the sum of all even numbers from 1 to N.

def sumeven(n):
    sum=0
    for i in range(1,n+1):
        if i%2==0:
          sum=sum+i
    print(sum)

sumeven(5)  
sumeven(6)      