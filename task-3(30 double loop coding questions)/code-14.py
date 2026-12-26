# Q14. Count how many times a particular number appears

numbers = [10, 20, 10, 30, 10, 40]
target = 10
count = 0

for i in range(len(numbers)):
    for j in range(1):
        if numbers[i] == target:
            count = count + 1

print("Count:", count)