# 24. Check Palindrome Number
# - Create a function palindrome(n).
# - Check whether the number reads the same forward and backward.

def palindrome(n):
    original = n
    reverse = 0

    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n = n // 10

    if original == reverse:
        print("Palindrome number")
    else:
        print("Not a palindrome number")


palindrome(121)
palindrome(123)
palindrome(1331)