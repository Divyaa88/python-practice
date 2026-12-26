# Q19. Find pairs whose product is 20

numbers = [2, 4, 5, 10, 3, 6]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] * numbers[j] == 20:
            print(numbers[i], numbers[j])