# Q11. Compare every element with the first element

numbers = [10, 20, 30, 40, 50, 10]

for i in range(len(numbers)):
    for j in range(1):
        if numbers[i] == numbers[j]:
            print(numbers[i], "is equal to first element")
        else:
            print(numbers[i], "is not equal to first element")