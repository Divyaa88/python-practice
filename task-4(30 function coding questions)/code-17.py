# 17. Multiplication Table
# - Create a function table(n).
# - Print the multiplication table of the given number up to 10.

def table(n):
    for i in range(1,11):
        product=i*n
        print(product)

table(10) 
table(5)       