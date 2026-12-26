# Q12. Find the smallest number using two loops

numbers = [12, 89, 75, 68, 45, 10]
minimum = numbers[0]

for i in range(len(numbers)):
    for j in range(len(numbers)):
        if numbers[j] < minimum:
            minimum = numbers[j]

print("Smallest number:", minimum)