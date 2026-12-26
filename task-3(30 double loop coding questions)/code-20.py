# Q20. Print pairs whose sum is greater than 15

numbers = [5, 10, 8, 12, 15]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] > 15:
            print(numbers[i], numbers[j])