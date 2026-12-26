# Q8. Print pairs where the first number is greater than the second

numbers = [10, 20, 5, 30]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] > numbers[j]:
            print(numbers[i], numbers[j])