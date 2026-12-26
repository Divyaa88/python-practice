# Q17. Find pairs where both numbers are divisible by 3

numbers = [3, 6, 8, 9, 12, 15]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] % 3 == 0 and numbers[j] % 3 == 0:
            print(numbers[i], numbers[j])