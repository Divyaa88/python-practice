# 3. Find the Largest of Three Numbers
# - Create a function largest(a, b, c).
# - Print the largest among three numbers.

def largest(a,b,c):
    if a>=b and a>=c:
        print(a,"is largest")
    elif b>=a and b>=c:
        print(b,"is largest")
    else:
        print(c,"is largest")

largest(10,20,30)
largest(90,80,70)
largest(50,100,50)
largest(50,50,50)        
