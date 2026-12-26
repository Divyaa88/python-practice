# Q13. Find the largest number using two loops

numbers = [12, 89, 75, 68, 45, 10]
maximum = numbers[0]

for i in range(len(numbers)):
    for j in range(len(numbers)):
        if numbers[j] > maximum:
            maximum = numbers[j]

print("Largest number:", maximum)