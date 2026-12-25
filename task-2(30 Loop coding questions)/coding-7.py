#7.Print numbers from 1 to 30 that are divisible by both 2 and 3.

for i in range(1,31):
    if i%2==0 and i%3==0:
        print(i, " is divisible by both 2 and 3")
    # else:
    #     print(i, " is not divisble by both 2 and 3")    