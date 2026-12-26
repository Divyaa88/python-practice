# Q24. Find common elements divisible by 5

list1 = [5, 10, 15, 20]
list2 = [10, 15, 25, 30]

for i in range(len(list1)):
    for j in range(len(list2)):
        if list1[i] == list2[j] and list1[i] % 5 == 0:
            print(list1[i])