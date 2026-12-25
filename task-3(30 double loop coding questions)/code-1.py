# Q1. Find Minimum Number
# - Create a list of 10 numbers.
# - Find the minimum number using two for loops.

numbers=[19,89,75,68,45,76,84,17,81,1]
n=len(numbers)
min=numbers[0]

for i in range(n):
    for j in range(n):
        if numbers[j] < min:
            min = numbers[j]

print(min)