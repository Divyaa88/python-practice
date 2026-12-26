# Q28. Count matching elements between two lists

list1 = [10, 20, 30, 40]
list2 = [20, 30, 50, 60]

count = 0

for i in range(len(list1)):
    for j in range(len(list2)):
        if list1[i] == list2[j]:
            count = count + 1

print("Matching elements:", count)