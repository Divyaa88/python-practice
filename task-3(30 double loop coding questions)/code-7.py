# Q7. Print pairs whose difference is 5

numbers = [2, 5, 7, 10, 12, 15]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[j] - numbers[i] == 5:
            print(numbers[i], numbers[j])