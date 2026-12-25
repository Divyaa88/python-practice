#Q5.Count odd numbers

numbers = [10, 15, 20, 25, 30, 35]
count = 0

for i in range(len(numbers)):
    for j in range(len(numbers)):
        if numbers[i] % 2 != 0:
            count += 1
            break

print("Odd count:", count)