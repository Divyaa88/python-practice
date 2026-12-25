# 2. Find the Largest of Two Numbers
# - Create a function largest(a, b).
# - Print the largest number.

def largest(a,b):
    if a>b:
        print(a, " is largest")
    elif b>a:
        print(b, " is largest")
    else:
        print("Both are equal")

largest(10,20)
largest(30,50)