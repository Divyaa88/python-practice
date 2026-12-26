# Q18. Print pairs where one number is even and the other is odd

numbers = [2, 3, 4, 5, 6, 7]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] % 2 == 0 and numbers[j] % 2 != 0:
            print(numbers[i], numbers[j])
        elif numbers[i] % 2 != 0 and numbers[j] % 2 == 0:
            print(numbers[i], numbers[j])