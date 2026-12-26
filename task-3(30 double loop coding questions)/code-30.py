# Q30. Find pairs whose sum equals a user-entered number

numbers = [2, 4, 6, 8, 10, 12]

target = int(input("Enter target number: "))

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print(numbers[i], numbers[j])