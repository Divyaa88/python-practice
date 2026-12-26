# Q26. Find pairs whose sum is even

numbers = [2, 3, 4, 5, 6, 7]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if (numbers[i] + numbers[j]) % 2 == 0:
            print(numbers[i], numbers[j])