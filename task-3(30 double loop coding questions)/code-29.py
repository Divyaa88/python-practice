# Q29. Find pairs where the first number is smaller than the second

numbers = [10, 5, 20, 15, 30]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] < numbers[j]:
            print(numbers[i], numbers[j])