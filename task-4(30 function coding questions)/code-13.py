# 13. Print Odd Numbers
# - Create a function oddnumbers(n).
# - Print all odd numbers from 1 to N.

def oddnumbers(n):
    # for i in range(1,n+1,2):
    #     print(i)
    for i in range(1,n+1):
        if i%2!=0:
            print(i)

            
oddnumbers(10)
oddnumbers(15)
