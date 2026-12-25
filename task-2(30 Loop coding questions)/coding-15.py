#15.Print numbers from 1 to 30. Identify numbers divisible by 2, 3, or both.
for i in range(1,31):
    if i%2==0:
        print(i, " is divisble by 2")
    elif i%3==0:
        print(i, " is divisble by 3")
    elif i%2==0 and i%3==0:
        print(i, " is divisible by 2 and 3")
    else:
        print(i, " is not divisible by 2 and 3 and either both")